"""Narração em português + tempo de cada palavra + conferência fala x imagem.

Rode de dentro da pasta do town-story-engine:

    python <skill>/scripts/voz_pt.py voz <nome> [--voz pf_dora] [--motor auto|edge|kokoro] [--segundos 45]
    python <skill>/scripts/voz_pt.py conferir <nome>

Substitui `make_video.py voice`, que narra e alinha só em inglês. Lê o texto de cada beat do plan.json, então o
plan.json precisa existir antes da voz. Grava audio/vo.wav, timings.json e script.txt; depois disso, `check`,
`preview` e `final` do make_video.py funcionam normalmente.
"""
import argparse
import asyncio
import difflib
import json
import os
import re
import subprocess
import sys
import unicodedata
import wave

import numpy as np

RAIZ = os.getcwd()
if not os.path.exists(os.path.join(RAIZ, "make_video.py")):
    sys.exit("Rode este comando de dentro da pasta do town-story-engine (a que tem make_video.py).")
sys.path[:0] = [os.path.join(RAIZ, "audio_tools"), os.path.join(RAIZ, "bounce", "tools")]
SR = 48000
PAUSA = 0.14           # silêncio entre frases (s)
# direção de cada frase: (ritmo %, tom Hz) somados ao ritmo do episódio
TONS = {"normal": (0, 0), "gancho": (8, 14), "susto": (12, 26), "empolgada": (6, 12), "fofoca": (0, -8),
        "suspense": (-14, -4), "virada": (-2, 8)}
APELIDOS = {"francisca": "pt-BR-FranciscaNeural", "antonio": "pt-BR-AntonioNeural"}
VOZ = {"edge": "pt-BR-FranciscaNeural", "kokoro": "pf_dora"}


def peso(tok):
    """Peso da palavra pelas sílabas do português (o cálculo do motor segue regras do inglês)."""
    t = "".join(c for c in unicodedata.normalize("NFD", tok.lower()) if not unicodedata.combining(c))
    return len(re.findall(r"[aeiou]+", t)) + 0.12 * len(re.sub(r"[^a-z]", "", t)) + 0.3


def pasta(nome):
    d = os.path.join(RAIZ, "bounce", "clips", nome)
    if not os.path.exists(os.path.join(d, "plan.json")):
        sys.exit("Falta %s. Escreva o plan.json antes da voz." % os.path.join(d, "plan.json"))
    return d


def plano(d):
    return json.load(open(os.path.join(d, "plan.json"), encoding="utf8"))


def norma(p):
    p = unicodedata.normalize("NFD", p.lower())
    return re.sub(r"[^a-z0-9]", "", "".join(c for c in p if not unicodedata.combining(c)))


def ler(caminho, filtro=None):
    cmd = ["ffmpeg", "-v", "error", "-i", caminho] + (["-filter:a", filtro] if filtro else [])
    r = subprocess.run(cmd + ["-ar", str(SR), "-ac", "1", "-f", "f32le", "-"], check=True, capture_output=True)
    return np.frombuffer(r.stdout, np.float32).copy()


def gravar(caminho, a):
    with wave.open(caminho, "w") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(a, -1, 1) * 32767).astype(np.int16).tobytes())


def falar_edge(textos, voz, vel, tmp, beats):
    """Voz da Microsoft: devolve o tempo exato de cada palavra."""
    import edge_tts
    import narrate as N

    async def um(texto, destino, quem, ritmo, tom):
        marcas = []
        c = edge_tts.Communicate(texto, quem, rate="%+d%%" % ritmo, pitch="%+dHz" % tom, boundary="WordBoundary",
                                 proxy=os.environ.get("HTTPS_PROXY"))
        with open(destino, "wb") as f:
            async for x in c.stream():
                if x["type"] == "audio":
                    f.write(x["data"])
                elif x["type"] == "WordBoundary":
                    t = x["offset"] / 1e7
                    marcas.append((x["text"], t, t + x["duration"] / 1e7))
        return marcas

    saida = []
    for i, texto in enumerate(textos):
        arq = os.path.join(tmp, "_f%d.mp3" % i)
        b = beats[i]
        if b.get("tom", "normal") not in TONS:
            sys.exit("beat %d: tom %r não existe. Use: %s" % (i, b["tom"], ", ".join(TONS)))
        dr, dt = TONS[b.get("tom", "normal")]
        quem = APELIDOS.get(b.get("quem", ""), b.get("quem") or voz)
        marcas = asyncio.run(um(texto, arq, quem, round((vel - 1) * 100) + dr, dt))
        a = ler(arq)
        os.remove(arq)
        if not marcas or len(a) < SR // 10:
            raise RuntimeError("a voz da Microsoft voltou vazia")
        ini = max(0.0, marcas[0][1] - 0.02)
        fim = min(len(a) / SR, marcas[-1][2] + 0.08)
        a = a[int(ini * SR):int(fim * SR)]
        toks = texto.split()
        T = [None] * len(toks)
        sm = difflib.SequenceMatcher(None, [norma(t) for t in toks], [norma(m[0]) for m in marcas], autojunk=False)
        for p, q, n in sm.get_matching_blocks():
            for k in range(n):
                T[p + k] = [marcas[q + k][1] - ini, marcas[q + k][2] - ini]
        saida.append((a, N.fill(T, toks, len(a) / SR)))
    return saida


def falar_kokoro(textos, voz, vel, tmp, beats):
    """Voz offline: uma frase por vez, para o erro da legenda nunca passar de uma frase para outra."""
    from kokoro_onnx import Kokoro
    import make_voice as MV
    import narrate as N
    MV.kokoro_download()
    tts = Kokoro(os.path.join(MV.KOKORO_DIR, "kokoro-v1.0.onnx"), os.path.join(MV.KOKORO_DIR, "voices-v1.0.bin"))
    saida = []
    for texto in textos:
        a, T = [], []
        t = 0.0
        # cada trecho até a pontuação é medido separado
        for trecho in re.findall(r"[^.!?,;:]+[.!?,;:]*[\"”')]*", texto):
            toks = trecho.split()
            if not toks:
                continue
            x, sr = tts.create(trecho.strip(), voice=voz, speed=vel, lang="pt-br")
            x = np.asarray(x, dtype=np.float32)
            n = int(len(x) * SR / sr)
            x = np.interp(np.arange(n) * sr / SR, np.arange(len(x)), x).astype(np.float32)
            x = N.tidy(x, SR, 0.15)
            T += [[t + s, t + e] for s, e in N.fill([None] * len(toks), toks, len(x) / SR)]
            a += [x, np.zeros(int(0.07 * SR), np.float32)]
            t += len(x) / SR + 0.07
        a = np.concatenate(a[:-1])
        if len(T) != len(texto.split()):   # pontuação colada no meio de um token (ex.: 1.000): divide por peso
            T = N.fill([None] * len(texto.split()), texto.split(), len(a) / SR)
        saida.append((a, T))
    return saida


def cmd_voz(o):
    import narrate as N
    N.weight = peso
    d = pasta(o.nome)
    beats = plano(d)["beats"]
    textos = [b["text"].strip() for b in beats]
    A = os.path.join(d, "audio")
    os.makedirs(A, exist_ok=True)
    motores = ["edge", "kokoro"] if o.motor == "auto" else [o.motor]
    if o.voz:                                  # a voz escolhida já diz qual é o motor
        motores = ["edge"] if "Neural" in APELIDOS.get(o.voz, o.voz) else ["kokoro"]
    partes = None
    for m in motores:
        voz = APELIDOS.get(o.voz, o.voz) or VOZ[m]
        try:
            partes = (falar_edge if m == "edge" else falar_kokoro)(textos, voz, o.velocidade, A, beats)
            break
        except Exception as e:  # noqa: BLE001  (tenta o próximo motor)
            print("a voz %s não funcionou: %s" % (m, str(e)[:160]))
    if partes is None:
        sys.exit("Nenhuma voz funcionou. Confira a internet ou use --motor kokoro.")
    audio, tempos, t = [], [], 0.0
    for a, T in partes:
        tempos += [[t + s, t + e] for s, e in T]
        audio += [a, np.zeros(int(PAUSA * SR), np.float32)]
        t += len(a) / SR + PAUSA
    audio = np.concatenate(audio[:-1])
    dur = len(audio) / SR
    saida = os.path.join(A, "vo.wav")
    fator = min(1.25, max(1.0, dur / o.segundos)) if o.segundos else 1.0
    gravar(saida, audio)
    if fator > 1.001:
        audio = ler(saida, "atempo=%.4f" % fator)
        gravar(saida, audio)
        novo = len(audio) / SR
        tempos = [[s * novo / dur, e * novo / dur] for s, e in tempos]
        dur = novo
    palavras = " ".join(textos).split()
    assert len(palavras) == len(tempos), "palavras e tempos não batem"
    open(os.path.join(d, "script.txt"), "w", encoding="utf8").write(" ".join(textos))
    json.dump(dict(words=palavras, times=[[round(s, 3), round(e, 3)] for s, e in tempos], duration=round(dur, 3)),
              open(os.path.join(d, "timings.json"), "w", encoding="utf8"), ensure_ascii=False, indent=0)
    print("voz %s (%s): %.1f s, %d palavras, %.1f palavras/s" % (m, voz, dur, len(palavras), len(palavras) / dur))
    if o.segundos and dur > o.segundos * 1.05:
        print("AVISO: passou dos %d s pedidos mesmo acelerando. Corte texto." % o.segundos)


def cmd_conferir(o):
    """O vocabulário do motor é inglês: confere cada beat pelo campo "en" (tradução fiel da frase)."""
    import picture_check as PC
    ruins = 0
    for i, b in enumerate(plano(pasta(o.nome))["beats"]):
        if not b.get("en"):
            ruins += 1
            print('beat %2d: falta o campo "en" (tradução fiel de: %s)' % (i, b["text"]))
            continue
        faltam, liberados, avisos = PC.check_beat(dict(b, text=b["en"]))
        for palavra, precisa in faltam:
            ruins += 1
            print("beat %2d IMAGEM: a fala cita %r e a cena não mostra: %s" % (i, palavra, precisa))
        for palavra, motivo in liberados:
            print("beat %2d liberado %r: %s" % (i, palavra, motivo))
        for x in avisos:
            print("beat %2d aviso: %s" % (i, x))
    print("%d problema(s) de imagem" % ruins)
    sys.exit(1 if ruins else 0)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["voz", "conferir"])
    ap.add_argument("nome")
    ap.add_argument("--voz")
    ap.add_argument("--motor", choices=["auto", "edge", "kokoro"], default="auto")
    ap.add_argument("--velocidade", type=float, default=1.1)
    ap.add_argument("--segundos", type=float, default=0, help="duração máxima; acelera até 1,25x")
    o = ap.parse_args()
    (cmd_voz if o.cmd == "voz" else cmd_conferir)(o)
