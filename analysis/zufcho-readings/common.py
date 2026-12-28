"""Shared by the programs of this folder: sound in and out, the word list, sounds of words, the two speech programs."""
import os, sys, re, glob, json, subprocess
os.environ.setdefault("OMP_NUM_THREADS", "1"); os.environ["HF_HUB_OFFLINE"] = "1"
from pathlib import Path
import numpy as np
D = Path(__file__).resolve().parent; P = D.parents[1]; SR = 44100
sys.path.insert(0, str(P / "analysis/zufcho-phrase"))
HUB = Path(os.environ.get("HF_HUB_CACHE", Path.home() / ".cache/huggingface/hub"))
LET, PHO = "facebook/wav2vec2-large-960h-lv60-self", "facebook/wav2vec2-lv-60-espeak-cv-ft"

def snap(name, need):  # the folder of a model on the disk that holds the file `need`
    return sorted((HUB / ("models--" + name.replace("/", "--")) / "snapshots").glob("*/" + need))[0].parent

VOC = {n: json.load(open(snap(n, "vocab.json") / "vocab.json")) for n in (LET, PHO)}

def ipa(lines):  # one list of phonemes for each line, as the phoneme program was taught them
    f = "\n".join(l + "." for l in lines) + "\n"
    o = subprocess.run(["espeak-ng", "-q", "--ipa", "--sep= ", "-v", "en-us", "--stdin"], input=f.encode(), capture_output=True).stdout.decode().split("\n")
    o = [l for l in o if l.strip()]; assert len(o) == len(lines), (len(o), len(lines))
    return [[t for t in re.sub("[ˈˌ\u200d]", "", l).split() if t] for l in o]
VOW = set("aeiouæɑɒɔəɚɛɜɪʊʌɐᵻ")
def syll(ph): return sum(1 for t in ph if t[0] in VOW or t[-1] == "\u0329")

def words():  # the whole words of the BERT vocabulary, most frequent first, with their sounds
    v = [l.rstrip("\n") for l in open(snap("sentence-transformers/all-MiniLM-L6-v2", "vocab.txt") / "vocab.txt")][1996:]
    w = [x for x in v if x.isascii() and x.isalpha() and (len(x) > 1 or x in "ai")]
    if "i" not in w: w.insert(0, "i")
    if "a" not in w: w.insert(0, "a")
    return w

def ids(name, phrase, ph):  # a phrase as the numbers of the program's own signs
    v = VOC[name]
    if name == LET: return [v[c] for c in phrase.upper().replace(" ", "|")]
    o = []
    for t in ph:
        if t in v: o.append(v[t]); continue
        while t:                                   # a sound the program lacks is cut into the longest parts that it knows
            for k in range(len(t), 0, -1):
                if t[:k] in v: o.append(v[t[:k]]); t = t[k:]; break
            else: t = t[1:]
    return o

def load(name):
    import torch, transformers; torch.set_num_threads(1); transformers.logging.set_verbosity_error()
    d = snap(name, "pytorch_model.bin"); c = transformers.Wav2Vec2Config.from_pretrained(d); m = transformers.Wav2Vec2ForCTC(c)
    q = torch.load(d / "pytorch_model.bin", map_location="cpu", mmap=True, weights_only=True)
    q = {k.replace("weight_g", "parametrizations.weight.original0").replace("weight_v", "parametrizations.weight.original1") if "pos_conv" in k else k: v for k, v in q.items()}
    r = m.load_state_dict(q, strict=False); assert not r.unexpected_keys and set(r.missing_keys) <= {"wav2vec2.masked_spec_embed"}, r
    return m.eval()

def emit(m, y):  # log probabilities, steps of 0.02 s; y at 16,000 samples a second
    import torch
    y = torch.tensor((y - y.mean()) / (y.std() + 1e-9), dtype=torch.float32)[None]
    with torch.inference_mode(): return m(y).logits[0].log_softmax(-1).numpy()
