"""Test 3c of CHECKS.txt. nice PY -B analysis/mnat-round13/seven_group.py > analysis/mnat-round13/seven_group.txt   (from the project folder)"""
import re, os, subprocess, collections, numpy as np
C7 = "1489FVX"; L = {a: float(b) for a, b in (l.split("\t")[:2] for l in open("analysis/mnat-repo/first/voice_lengths.tsv"))}; G = open("transcripts/generated/nil.txt").read().strip(); names = np.array(sorted(L)); z = np.isin(names, list(C7)); ll = np.array([L[q] for q in names])
R = sorted({int(n): (int(v) >> 22, int(t) >> 22) for v, n, t in re.findall(r"ext_tw_video/(\d+)/.*?</td><td>(\d+)</td>.*?status/(\d+)'", open("analysis/tweets/nil.html", encoding="utf-8", errors="replace").read())}.items())
n = np.array([r[0] for r in R]); v = np.array([r[1][0] for r in R], float); t = np.array([r[1][1] for r in R], float); i = np.flatnonzero(np.diff(n) == 1) + 1; d = v[i] - t[i - 1]; k = n[i]; c = np.array([G[q] for q in k])
x = d - np.array([np.median(d[max(0, j - 15):j + 16]) for j in range(len(d))]); s = np.isin(c, list(C7)); w = np.abs(x) < 1000
tr = lambda u: np.array([(lambda q: np.sort(q)[len(q) // 20: len(q) - len(q) // 20].mean())(x[u & (c == q)]) for q in names])
print("(i) the seven characters with the longest pause: " + "; ".join(f"{lab} {''.join(sorted(names[np.argsort(tr(u))[::-1][:7]]))}, lowest of these {np.sort(tr(u))[::-1][6]:+.0f} ms, next {np.sort(tr(u))[::-1][7]:+.0f} ms" for lab, u in (("first half", w & (k < 3200)), ("second half", w & (k >= 3200)), ("all", w))))
m = tr(w); e1 = e2 = 0
for j in range(36): o = np.arange(36) != j; A = np.c_[np.ones(36), ll]; B = np.c_[A, z]; e1 += (A[j] @ np.linalg.lstsq(A[o], m[o], rcond=None)[0] - m[j]) ** 2; e2 += (B[j] @ np.linalg.lstsq(B[o], m[o], rcond=None)[0] - m[j]) ** 2
print(f"(ii) error of characters left out: line {e1:.0f}, line and step {e2:.0f} ({100*(1-e2/e1):.0f}% less)")
print(f"(iii) pauses within 1 s of the usual: the seven {x[w&s].mean():+.0f}, the others {x[w&~s].mean():+.0f} ms; middle values {np.median(x[w&s]):+.0f} and {np.median(x[w&~s]):+.0f}"); b = np.arange(-300, 701, 50)
for lab, q in (("seven", s), ("others", ~s)): h = np.histogram(x[w & q], b)[0]; print("     ", lab, "share of pauses per 50 ms from -300:", " ".join(f"{100*a/(w&q).sum():.0f}" for a in h))
D = "archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/Twitter/NIL series/"; got = collections.defaultdict(list)
for f in sorted(os.listdir(D)):
    q = re.fullmatch(r"♐NIL (\d+)\.mp4", f)
    if q and int(q[1]) < len(G) and len(got[G[int(q[1])]]) < 3: got[G[int(q[1])]].append(D + f)
T = (.0005, .001, .003, .005, .01, .02, .05); M = np.zeros((36, len(T) + 3))
for j, q in enumerate(names):
    z3 = []
    for f in got[q]:
        a = np.abs(np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", f, "-map", "0:a:0", "-af", "pan=mono|c0=c0", "-ar", "44100", "-f", "f32le", "-"], capture_output=True, stdin=subprocess.DEVNULL).stdout, "<f4")); by = [sum(int(y.strip(",")) for y in subprocess.run(["ffprobe", "-v", "error", "-select_streams", st, "-show_entries", "packet=size", "-of", "csv=p=0", f], capture_output=True, text=True).stdout.split()) for st in ("a:0", "v:0")]
        z3.append([np.nonzero(a > h)[0][-1] / 44100 for h in T] + by + [os.path.getsize(f)])
    M[j] = np.median(z3, 0)
print("(iv) which measure separates the seven?")
for j, lab in enumerate([f"end of sound at {h}" for h in T] + ["bytes of sound", "bytes of film", "bytes of file"]):
    a, b = M[z, j], M[~z, j]; print(f"      {lab:24s} the seven {a.min():.6g} to {a.max():.6g}, the others from {b.min():.6g} to {b.max():.6g}; wrongly ordered pairs {(b[:, None] < a).mean() + (b[:, None] == a).mean()/2:.3f}; lowest ten: {' '.join(names[np.argsort(M[:, j])[:10]])}")
