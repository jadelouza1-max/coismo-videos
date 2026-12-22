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
sys.path[:0] = [RAIZ, os.path.join(RAIZ, "audio_tools"), os.path.join(RAIZ, "bounce", "tools")]
SR = 48000
PAUSA = 0.14           # silêncio entre frases (s)
# direção de cada frase: (ritmo %, tom Hz) somados ao ritmo do episódio
TONS = {"normal": (0, 0), "gancho": (8, 14), "susto": (12, 26), "empolgada": (6, 12), "fofoca": (0, -8),
        "suspense": (-14, -4), "virada": (-2, 8), "triste": (-8, -10)}
APELIDOS = {"francisca": "pt-BR-FranciscaNeural", "antonio": "pt-BR-AntonioNeural"}
GOOGLE = {"kore": "Kore", "aoede": "Aoede", "puck": "Puck", "charon": "Charon"}      # vozes do Google AI Studio aprovadas pela Jade
ESTILO = {"normal": "natural, próxima, como quem conta uma história para uma amiga",
          "gancho": "chocada e empolgada, abertura de vídeo viral, ritmo rápido",
          "susto": "susto, reação rápida e intensa", "empolgada": "muito empolgada e persuasiva, ritmo rápido",
          "fofoca": "contando fofoca, quase rindo", "suspense": "baixando a voz, suspense, pausa antes do final",
          "virada": "revelação, séria e envolvente", "triste": "doce, magoada, disfarçando a tristeza"}
VOZ = {"edge": "pt-BR-FranciscaNeural", "kokoro": "pf_dora", "google": "kore"}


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


def falar_google(textos, voz, vel, tmp, beats):
    """Vozes do Google AI Studio (Gemini TTS). Uma tomada por voz com todas as falas dela, cortada depois:
    a conta gratuita permite só 10 gravações por dia por modelo. Tudo fica em cache."""
    import base64
    import hashlib
    from concurrent.futures import ThreadPoolExecutor
    import narrate as N
    import settings
    from google import genai
    # sem chave local, vai um valor falso: na nuvem, o proxy põe a chave salva em Network secrets
    chave = settings.key("GEMINI_API_KEY") or "chave-no-proxy"
    cli = genai.Client(api_key=chave, http_options={"api_version": "v1beta", "timeout": 170000,
                                                    "retry_options": {"attempts": 1}})
    cache = os.path.join(tmp, "google")
    os.makedirs(cache, exist_ok=True)
    grupos = {}
    for i, b in enumerate(beats):
        if b.get("tom", "normal") not in ESTILO:
            sys.exit("beat %d: tom %r não existe. Use: %s" % (i, b["tom"], ", ".join(ESTILO)))
        grupos.setdefault(GOOGLE.get(b.get("quem", ""), GOOGLE.get(voz, voz)), []).append(i)

    def tomada(quem):
        partes = [(textos[i], "português do Brasil, sotaque brasileiro natural; " +
                   beats[i].get("estilo", ESTILO[beats[i].get("tom", "normal")])) for i in grupos[quem]]
        arq = os.path.join(cache, quem + "_" + hashlib.sha1(json.dumps(partes).encode()).hexdigest()[:12] + ".wav")
        if os.path.exists(arq):
            return arq
        erro = ""
        for modelo in ("gemini-3.8-flash-tts", "gemini-3.8-flash-lite-tts"):
            try:
                x = cli.interactions.create(
                    model=modelo, response_format={"type": "audio"},
                    input=[{"type": "text", "text": t + " <short pause> ",
                            "annotations": [{"type": "speech_metadata", "style": e}]} for t, e in partes],
                    generation_config={"speech_config": [{"voice": quem}]})
                print("%s: %d falas em uma tomada (%s)" % (quem, len(partes), modelo))
                break
            except Exception as e:  # noqa: BLE001
                erro = str(e).replace(chave, "***")[:300]
                print("RECUSA %s %s: %s" % (quem, modelo, erro))
        else:
            raise RuntimeError(erro)
        d = base64.b64decode(x.output_audio.data)
        fmt = [] if d[:4] == b"RIFF" else ["-f", "s16le", "-ar", "24000", "-ac", "1"]
        subprocess.run(["ffmpeg", "-v", "error", "-y"] + fmt + ["-i", "-", arq], input=d, check=True)
        return arq

    with ThreadPoolExecutor(3) as ex:
        arqs = dict(zip(grupos, ex.map(tomada, grupos)))
    os.environ.setdefault("HF_HUB_DISABLE_XET", "1")
    from faster_whisper import WhisperModel
    ouvido = WhisperModel("small", device="cpu", compute_type="int8")
    saida, erradas = [None] * len(textos), []
    for quem, idx in grupos.items():
        a = ler(arqs[quem], "atempo=%.3f" % vel)
        dur = len(a) / SR
        toks = [(i, t) for i in idx for t in textos[i].split()]
        pcm = np.interp(np.arange(0, len(a), 3), np.arange(len(a)), a).astype(np.float32)      # 48k -> 16k
        segs, _ = ouvido.transcribe(pcm, language="pt", word_timestamps=True)
        marcas = [(w.word, w.start, w.end) for s in segs for w in s.words]
        T = [None] * len(toks)
        sm = difflib.SequenceMatcher(None, [norma(t) for _, t in toks], [norma(m[0]) for m in marcas], autojunk=False)
        for p, q, n in sm.get_matching_blocks():
            for k in range(n):
                T[p + k] = [marcas[q + k][1], marcas[q + k][2]]
        achou = {i: [t is not None for (j, _), t in zip(toks, T) if j == i] for i in idx}
        for i in idx:
            if sum(achou[i]) < 0.6 * len(achou[i]):
                erradas.append('CONFERIR beat %d "%s": só reconheci %d de %d palavras'
                               % (i, textos[i], sum(achou[i]), len(achou[i])))
        T = N.fill(T, [t for _, t in toks], dur)
        # corta no ponto mais silencioso entre a última palavra de uma fala e a primeira da seguinte
        h = SR // 100
        rms = np.array([np.sqrt(np.mean(a[k:k + h] ** 2)) for k in range(0, len(a) - h, h)])
        rms = np.convolve(rms, np.ones(9) / 9, "same")
        lim = {i: [min(k for k, (j, _) in enumerate(toks) if j == i), max(k for k, (j, _) in enumerate(toks) if j == i)]
               for i in idx}
        cortes = [0]
        for x1, x2 in zip(idx, idx[1:]):
            k0 = int(max(0, T[lim[x1][1]][0] + 0.1) * 100)
            k1 = int(min(dur, T[lim[x2][0]][1] - 0.05) * 100)
            k1 = max(k0 + 1, min(k1, len(rms)))
            cortes.append((k0 + int(np.argmin(rms[k0:k1]))) * h)
        cortes.append(len(a))
        for n, i in enumerate(idx):
            c0, bruto = cortes[n], a[cortes[n]:cortes[n + 1]]
            pico = np.abs(bruto) > 0.012
            ini = max(0, int(np.argmax(pico)) - int(0.03 * SR)) if pico.any() else 0
            fim = len(bruto) - (max(0, int(np.argmax(pico[::-1])) - int(0.06 * SR)) if pico.any() else 0)
            v, off = bruto[ini:fim], (c0 + ini) / SR
            d = len(v) / SR
            Ti = [[min(max(0.0, t[0] - off), d), min(max(0.02, t[1] - off), d)] for t in T[lim[i][0]:lim[i][1] + 1]]
            saida[i] = (v, Ti)
    print("\n".join(erradas) or "todas as falas conferidas pela transcrição")
    return saida


FALAR = {"edge": falar_edge, "kokoro": falar_kokoro, "google": falar_google}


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
        motores = ["google"] if o.voz in GOOGLE else ["edge"] if "Neural" in APELIDOS.get(o.voz, o.voz) else ["kokoro"]
    partes = None
    for m in motores:
        voz = APELIDOS.get(o.voz, o.voz) or VOZ[m]
        try:
            partes = FALAR[m](textos, voz, o.velocidade, A, beats)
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
    ap.add_argument("--motor", choices=["auto", "edge", "kokoro", "google"], default="auto")
    ap.add_argument("--velocidade", type=float, default=1.1)
    ap.add_argument("--segundos", type=float, default=0, help="duração máxima; acelera até 1,25x")
    o = ap.parse_args()
    (cmd_voz if o.cmd == "voz" else cmd_conferir)(o)
