"""Voz com controle de emoção em português: Chatterbox Multilingual (MIT), offline, em ONNX.

    python voz_emocao.py "texto" saida.wav [--emocao 0.7] [--ref voz.wav] [--semente 1]

--ref é uma gravação limpa de 7 a 15 s da pessoa que empresta a voz. Só com autorização dela.
"""
import argparse
import os
import subprocess
import urllib.request

import numpy as np

DIR = os.path.join(os.path.expanduser("~"), ".cache", "chatterbox")
URL = "https://huggingface.co/onnx-community/chatterbox-multilingual-ONNX/resolve/main/"
ARQS = ["tokenizer.json", "default_voice.wav"] + [
    "onnx/%s.onnx%s" % (n, s) for n in ("speech_encoder", "embed_tokens", "language_model_q4", "conditional_decoder")
    for s in ("", "_data")]
SR, INI, FIM = 24000, 6561, 6562


def baixar():
    os.makedirs(os.path.join(DIR, "onnx"), exist_ok=True)
    for a in ARQS:
        dst = os.path.join(DIR, a)
        if not os.path.exists(dst):
            print("baixando a voz com emoção (%s, só na primeira vez)..." % a, flush=True)
            urllib.request.urlretrieve(URL + a, dst + ".part")
            os.replace(dst + ".part", dst)


class Voz:
    def __init__(self, ref=None, threads=0):
        import onnxruntime as ort
        from tokenizers import Tokenizer
        baixar()
        op = ort.SessionOptions()
        op.intra_op_num_threads = threads
        op.log_severity_level = 3
        s = lambda n: ort.InferenceSession(os.path.join(DIR, "onnx", n + ".onnx"), op, providers=["CPUExecutionProvider"])
        self.emb, self.lm, self.dec = s("embed_tokens"), s("language_model_q4"), s("conditional_decoder")
        self.tok = Tokenizer.from_file(os.path.join(DIR, "tokenizer.json"))
        r = subprocess.run(["ffmpeg", "-v", "error", "-i", ref or os.path.join(DIR, "default_voice.wav"), "-t", "15",
                            "-ar", str(SR), "-ac", "1", "-f", "f32le", "-"], check=True, capture_output=True)
        a = np.frombuffer(r.stdout, np.float32)[None].copy()
        self.cond, self.ptok, self.xvec, self.feat = s("speech_encoder").run(None, {"audio_values": a})

    def falar(self, texto, emocao=0.7, semente=1, temp=0.7, rep=1.2, top_p=0.95):
        rng = np.random.default_rng(semente)
        ids = np.array([self.tok.encode("[pt]" + texto).ids], np.int64)
        pos = np.where(ids >= INI, 0, np.arange(ids.shape[1])[None] - 1).astype(np.int64)
        ex = np.array([emocao], np.float32)
        x = np.concatenate([self.cond, self.emb.run(None, dict(input_ids=ids, position_ids=pos, exaggeration=ex))[0]], 1)
        kv = {"past_key_values.%d.%s" % (l, k): np.zeros([1, 16, 0, 64], np.float32)
              for l in range(30) for k in ("key", "value")}
        mask = np.ones(x.shape[:2], np.int64)
        saida = [INI]
        teto = 60 + 9 * len(texto.split()) * 2          # corta alucinação: ~25 tokens por segundo de fala
        for i in range(teto):
            lg, *novo = self.lm.run(None, dict(inputs_embeds=x, attention_mask=mask, **kv))
            z = lg[0, -1].astype(np.float64)
            u = np.unique(saida)
            z[u] = np.where(z[u] < 0, z[u] * rep, z[u] / rep)
            z /= temp
            p = np.exp(z - z.max()); p /= p.sum()
            o = np.argsort(-p); c = np.cumsum(p[o]); o = o[:int(np.searchsorted(c, top_p)) + 1]
            t = int(rng.choice(o, p=p[o] / p[o].sum()))
            if t == FIM:
                break
            saida.append(t)
            x = self.emb.run(None, dict(input_ids=np.array([[t]]), position_ids=np.array([[i + 1]]), exaggeration=ex))[0]
            mask = np.concatenate([mask, np.ones((1, 1), np.int64)], 1)
            kv = dict(zip(kv, novo))
        fala = np.array([[t for t in saida[1:] if t < INI]], np.int64)
        w = self.dec.run(None, dict(speech_tokens=np.concatenate([self.ptok, fala], 1), speaker_embeddings=self.xvec,
                                    speaker_features=self.feat))[0]
        return np.squeeze(w).astype(np.float32)


if __name__ == "__main__":
    import soundfile as sf
    ap = argparse.ArgumentParser()
    ap.add_argument("texto"); ap.add_argument("saida")
    ap.add_argument("--emocao", type=float, default=0.7); ap.add_argument("--ref"); ap.add_argument("--semente", type=int, default=1)
    o = ap.parse_args()
    w = Voz(o.ref).falar(o.texto, o.emocao, o.semente)
    sf.write(o.saida, w, SR)
    print("%s: %.1f s" % (o.saida, len(w) / SR))
