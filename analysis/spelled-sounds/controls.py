"""OUR OWN test sounds, made by us and not part of the project's material.  PYTHON -B controls.py WORK   writes WORK/ours_*.wav (and .mp3) and WORK/ours.tsv
The poem (analysis/poem/poem.txt, letters and spaces, small) spelled three times in 27 stretches of filtered noise: 1 s each, 0.2 s each, unequal lengths of 0.1 to 0.5 s, and mixed with other noise of the same loudness; a loop; a drum bar; plain noise."""
import sys, re, subprocess, numpy as np
from scipy.signal import lfilter
from scipy.io import wavfile
W = sys.argv[1]; R = 44100; rng = np.random.default_rng(20261224); t = " ".join(re.sub(r"[^a-z ]", "", open("analysis/poem/poem.txt").read().lower().replace("\n", " ")).split())+" "
def kind(n): a = rng.uniform(-.7, .7); z = lfilter([1], [1, a, rng.uniform(-.2, .6)], rng.normal(size=n)); return z/z.std()*.1
def spell(L, text): A = {c: kind(int(L(c)*R)) for c in sorted(set(text))}; return np.concatenate([A[c] for c in text])
ln = {c: rng.uniform(.1, .5) for c in sorted(set(t))}; n = lambda s: rng.normal(size=int(s*R))*.1; D = {}
D["poem_1s"] = spell(lambda c: 1.00014, t*3); D["poem_02s"] = spell(lambda c: .2, t*3); D["poem_unequal"] = spell(lambda c: ln[c], t*3); z = spell(lambda c: .5, t*3); D["poem_under_noise"] = z+n(len(z)/R)[:len(z)]
D["loop"] = np.tile(n(30), 20); H = [kind(int(.12*R))*np.exp(-np.arange(int(.12*R))/900) for _ in range(4)]; bar = np.concatenate([np.pad(H[i], (0, int(.13*R))) for i in (0, 2, 1, 2, 0, 0, 1, 3)]); D["drums"] = np.tile(bar, 200)+n(len(bar)*200/R)[:len(bar)*200]*.01; D["noise"] = n(600)
o = open(W+"/ours.tsv", "w")
for k, z in D.items():
    f = f"{W}/ours_{k}.wav"; wavfile.write(f, R, (np.clip(z, -1, 1)*32000).astype("<i2")); o.write(f"ours_{k}\t{len(z)/R:.1f}\t1\t0\t{f}\n")
    if k in ("poem_1s", "poem_02s"): g = f"{W}/ours_{k}.mp3"; subprocess.run(["ffmpeg", "-y", "-nostdin", "-v", "error", "-i", f, "-b:a", "64k", g], check=True); o.write(f"ours_{k}_mp3\t{len(z)/R:.1f}\t1\t0\t{g}\n")
