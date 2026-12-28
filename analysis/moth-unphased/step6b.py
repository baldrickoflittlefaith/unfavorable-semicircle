"""Step 6b: as step 6, broad colour taken out, 8 to 40 stages. Do other sounds fit a phaser with one setting? Run from the project folder: python -B analysis/moth-unphased/step6b.py"""
import sys, glob, subprocess; sys.path.insert(0, "analysis/mnat-round14"); from moth_loop2 import *
from scipy.ndimage import uniform_filter1d as uf
fg = np.geomspace(300, 12000, 1500); ug = np.pi * fg / SR; tg = np.tan(ug); wd = int(1500 * np.log(2) / 3 / np.log(40))
def hp(A): return norm(A - uf(A, wd, axis=1))
def compare(A, B, name):
    A, B = [hp(np.array([np.interp(fg, F[1:-1], s) for s in S])) for S in (A, B)]; n = len(A); P = {}; J = {}
    for d in (0, 1, 2, 3):
        for N in range(8, 41):
            ph = 2 * N * np.arctan(tg[None] / C2[:, None]) + 2 * d * ug
            for s in (1, -1): m = hp(-10 * np.log10(1.36 - 1.2 * s * np.cos(ph))); a = m @ A.T; j = a.argmax(0); P[N, d, s] = (m @ B.T)[j, np.arange(n)]; J[N, d, s] = C2[j]
    K = sorted(P, key=lambda k: -P[k].mean()); print(f"{name}: " + "; ".join(f"{k[0]} stages, {k[1]} late, {'+' if k[2] > 0 else '-'} {P[k].mean():.3f}" for k in K[:5])); return P, J, None, K
def get(f, t, d): r = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", str(t), "-t", str(d), "-i", f, "-vn", "-ar", str(SR), "-f", "f32le", "-"], stdin=subprocess.DEVNULL, capture_output=True).stdout; return np.frombuffer(r, "<f4")
def probe(f, k): return subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries", k, "-of", "csv=p=0", f], stdin=subprocess.DEVNULL, capture_output=True, text=True).stdout.strip().split("\n")[0].strip(",")
rows = {l.rstrip("\n").split("\t")[4]: float(l.split("\t")[1]) for l in open("analysis/side-difference/list.tsv")}
for name, pat in (("MOTH", "youtube2/♐MOTH 0-"), ("DELOCK", "♐DELOCK-"), ("LOVE", "/LOVE-"), ("HARVEST", "HARVEST-"), ("FEND 0", "FEND 0"), ("FEND 12", "FEND 12"), ("BROAD 0", "BROAD 0"), ("RECOVER", "RECOVER"), ("WINGSET", "WINGSET"), ("LIMIT", "LIMIT")):
    c = [f for f in rows if pat in f]
    if not c: print(name, "not in the list"); continue
    f = sorted(c)[0]; ch = int(probe(f, "stream=channels")); L = rows[f]; T = (6900.5 + np.linspace(5, 670, 36)) if name == "MOTH" else np.r_[np.linspace(.02, .95, 60 if name == 'LIMIT' else 21) * L, np.linspace(.4 * L, min(.4 * L + 60, .95 * L), 15)]; A, B, C = [], [], []
    for i, t in enumerate(T):
        x = get(f, t, 4).reshape(-1, ch)[:, 0]; h = len(x) // 2
        if h < 2 * 20000 or x[:h].std() < 1e-3 or x[h:].std() < 1e-3: continue
        A.append(spectrum(x[:h])); B.append(spectrum(x[h:])); C.append(i)
    if len(A) < 6: print(name, "only", len(A), "moments with sound"); continue
    P, J, top, K = compare(np.array(A), np.array(B), f"{name} ({len(A)} moments)"); b = K[0]; o = next(k for k in K if abs(k[0] - b[0]) >= 3); s = np.abs(np.diff(np.log(J[b])))[[i for i in range(len(C) - 1) if name == "MOTH" or C[i] >= (60 if name == 'LIMIT' else 21)]]; a = P[b].mean(); print(f"   best {b}: {a:.3f}; best with other stages {o}: {P[o].mean():.3f}; c moves under 0.2 in {np.mean(s < .2) if len(s) else 0:.0%} of {len(s)} steps -> {'FITS' if a >= .25 and a - P[o].mean() >= .05 and len(s) and np.mean(s < .2) > .5 else 'no'}", flush=True)
