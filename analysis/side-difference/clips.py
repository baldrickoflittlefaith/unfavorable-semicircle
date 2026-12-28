"""Short clips: the plain sound, half a second of silence, then what is left.  python -I -B clips.py TMPDIR   (writes clips/*.mp3)"""
import sys, pathlib, subprocess, numpy as np; H = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(H))
from picture import remainder, R
T = pathlib.Path(sys.argv[1]); path = [l.rstrip("\n").split("\t")[4] for l in open(H/"list.tsv")]; find = lambda k: next(p for p in path if k in p)
def lvl(y): y = np.asarray(y, float).copy(); n = 400; y[:n] *= np.linspace(0, 1, n); y[-n:] *= np.linspace(1, 0, n); return y/np.quantile(np.abs(y), .9995)*.7
def out(name, parts):
    y = np.concatenate([q for p in parts for q in (p, np.zeros(R//2))]); (T/"c.s16").write_bytes((np.clip(y, -1, 1)*32767).astype("<i2").tobytes())
    subprocess.run(["ffmpeg","-nostdin","-v","error","-y","-f","s16le","-ar",str(R),"-ac","1","-i",str(T/"c.s16"),"-b:a","96k","-map_metadata","-1",str(H/"clips"/name)], check=True)
w = find("BRINE0.wav"); x, s = remainder(w, 133, 5.5); out("BRINE-0-tomasf-wav-133s-plain-then-hiss-removed.mp3", [lvl(x[1]), lvl(s)])
out("BRINE-0-tomasf-wav-all-four-places-hiss-removed.mp3", [lvl(remainder(w, a, d)[1]) for a, d in ((33.2, 3), (104.6, 2.8), (133, 5.5))])
for n, k, a, d in (("SN-BROTHER-48-90s-plain-then-remainder.mp3", "⊕ BROTHER 48-", 90, 11), ("SN-BELT-12-341s-plain-then-remainder.mp3", "⊕BELT 12.", 341, 8)):
    x, s = remainder(find(k), a, d); out(n, [lvl(x.mean(0)), lvl(s)])
