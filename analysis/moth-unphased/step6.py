"""Step 6: do other sounds fit a phaser with one setting? Run from the project folder: python -B analysis/moth-unphased/step6.py"""
import sys, glob, subprocess; sys.path.insert(0, "analysis/mnat-round14"); from moth_loop2 import *
def get(f, t, d): r = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", str(t), "-t", str(d), "-i", f, "-vn", "-ar", str(SR), "-f", "f32le", "-"], stdin=subprocess.DEVNULL, capture_output=True).stdout; return np.frombuffer(r, "<f4")
def probe(f, k): return subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries", k, "-of", "csv=p=0", f], stdin=subprocess.DEVNULL, capture_output=True, text=True).stdout.strip().split("\n")[0].strip(",")
rows = {l.rstrip("\n").split("\t")[4]: float(l.split("\t")[1]) for l in open("analysis/side-difference/list.tsv")}
for name, pat in (("MOTH", "youtube2/♐MOTH 0-"), ("DELOCK", "♐DELOCK-"), ("LOVE", "/LOVE-"), ("HARVEST", "HARVEST-"), ("FEND 0", "FEND 0"), ("FEND 12", "FEND 12"), ("BROAD 0", "BROAD 0"), ("RECOVER", "RECOVER"), ("WINGSET", "WINGSET"), ("LIMIT", "LIMIT")):
    c = [f for f in rows if pat in f]
    if not c: print(name, "not in the list"); continue
    f = sorted(c)[0]; ch = int(probe(f, "stream=channels")); L = rows[f]; T = (6900.5 + np.linspace(5, 670, 36)) if name == "MOTH" else np.r_[np.linspace(.02, .9, 21) * L, np.linspace(.4 * L, min(.4 * L + 60, .95 * L), 15)]; A, B, C = [], [], []
    for i, t in enumerate(T):
        x = get(f, t, 4).reshape(-1, ch)[:, 0]; h = len(x) // 2
        if h < 2 * 20000 or x[:h].std() < 1e-3 or x[h:].std() < 1e-3: continue
        A.append(spectrum(x[:h])); B.append(spectrum(x[h:])); C.append(i)
    if len(A) < 6: print(name, "only", len(A), "moments with sound"); continue
    P, J, top, K = compare(np.array(A), np.array(B), f"{name} ({len(A)} moments)"); b = K[0]; o = next(k for k in K if abs(k[0] - b[0]) >= 3); s = np.abs(np.diff(np.log(J[b])))[[i for i in range(len(C) - 1) if name == "MOTH" or C[i] >= 21]]; a = P[b].mean(); print(f"   best {b}: {a:.3f}; best with other stages {o}: {P[o].mean():.3f}; c moves under 0.2 in {np.mean(s < .2) if len(s) else 0:.0%} of {len(s)} steps -> {'FITS' if a >= .35 and a - P[o].mean() >= .05 and len(s) and np.mean(s < .2) > .5 else 'no'}", flush=True)
