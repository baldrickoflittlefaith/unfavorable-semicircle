"""own.py OUTDIR : reach, on OUR OWN sounds (controls only, never part of a video): six sources, 13 treatments, 90 s each, saved as AAC, Vorbis or Opus. Then scanned like the soundtracks -> OUTDIR/own/*.npz, own.tsv"""
import sys, pathlib, subprocess, zlib, numpy as np
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]/"stretching")); import make
from scipy.signal import resample_poly, butter, sosfiltfilt
from fractions import Fraction
SR = 44100; D = 90
def st(x, s):
    """SoundTouch as in Audacity 2.0.6 to 3.0.0; s = how many times longer (under 1: shorter)"""
    t = 1/s; seq = int(np.clip(125-50*(t-.5), 50, 125)+.5); seek = int(np.clip(25-10/1.5*(t-.5), 15, 25)+.5); return make.soundtouch(x, s, seq, seek)
def rs(x, r):
    """plays x r times faster (pitch and speed)"""
    q = Fraction(1/r).limit_denominator(200); return resample_poly(x, q.numerator, q.denominator).astype("f4")
T = {"none": (1, lambda x: x)}
for s in (1.1, 1.5, 4.): T["slowed %.2f" % s] = (1/s, lambda x, s=s: st(x, s))
for s in (1.1, 1.5, 3.): T["faster %.2f" % s] = (s, lambda x, s=s: st(x, 1/s))
for p in (1.06, 1.5, 3.2): T["pitch up %.2f" % p] = (1, lambda x, p=p: rs(st(x, p), p))
for p in (.94, .67, .4): T["pitch down %.2f" % p] = (1, lambda x, p=p: st(rs(x, p), p))
def sources():
    rng = np.random.default_rng(5); n = SR*280; W = pathlib.Path(sys.argv[1]).parent; o = {}
    tile = lambda x: np.tile(x-x.mean(), int(np.ceil(n/len(x))))[:n]
    for k in ("saints", "greensleeves"): o[k] = tile(np.concatenate([np.fromfile(W/("mp3s/%s_%d.f32" % (k, i)), "<f4") for i in (0, 40)]).astype("f4"))
    o["speech"] = tile(make.dec(str(pathlib.Path.home()/"speech-samples/fdr.wav"), "-ss", "20", "-t", "120")); o["noise"] = rng.standard_normal(n).astype("f4")
    b = np.fromfile("/usr/bin/ffmpeg" if False else "/usr/bin/bash", "u1").astype("f4")-128; b = np.tile(b, 1+n//len(b))
    o["program 600/s"] = resample_poly(b[:n*600//SR+9], 147, 2).astype("f4")[:n]; o["loud saints"] = np.clip(o["saints"]/np.abs(o["saints"]).max()*30, -1, 1); return {k: v/np.abs(v).max()*.6 for k, v in o.items()}
def code(x, c, f):
    a = {"aac": ["-c:a", "aac", "-b:a", "128k"], "vorbis": ["-c:a", "libvorbis", "-b:a", "104k"], "opus": ["-c:a", "libopus", "-b:a", "96k"]}[c]; g = f+(".mp4" if c == "aac" else ".webm"); subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", *a, g], input=x.astype("<f4").tobytes(), check=True); return g
if __name__ == "__main__":
    import scan; O = pathlib.Path(sys.argv[1])/"own"; O.mkdir(exist_ok=True); (O/"a").mkdir(exist_ok=True); L = open(pathlib.Path(__file__).resolve().parent/"own.tsv", "w"); S = sources(); i = 0
    for t, (u, g) in T.items():
        for k, x in S.items():
            c = ("aac", "opus", "vorbis")[i % 3]; i += 1; y = g(x[:int(SR*(D*u+8))])[:SR*D]; nm = "own~%s~%s" % (t.replace(" ", "_"), k.replace(" ", "_").replace("/", "")); f = code(y, c, str(O/"a"/nm)); sr = 48000 if c == "opus" else SR; scan.run(nm, f, 1, sr, len(y)/SR, O); print(nm, c, sr, 1, "%.2f" % (len(y)/SR), t, sep="\t", file=L, flush=True)
