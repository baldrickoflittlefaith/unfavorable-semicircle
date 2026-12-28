"""Test 3d of CHECKS.txt: nice PY -B analysis/mnat-round13/seven_youtube.py > analysis/mnat-round13/seven_youtube.txt   (from the project folder)"""
import csv, collections, os, subprocess, numpy as np
C7 = "1489FVX"; D = "archive-org/first-channel-clips/brill/"; name = {f[-15:-4]: f for f in os.listdir(D)}; V = list(csv.DictReader(open("analysis/videos.csv", encoding="utf-8"))); got = collections.defaultdict(list)
for r in V:
    f = name.get(r["youtube_id"])
    if r["series"] == "brill" and len(r["char"]) == 1 and f and len(got[r["char"]]) < 3: got[r["char"]].append(D + f)
def end(f): a = np.abs(np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", f, "-map", "0:a:0", "-af", "pan=mono|c0=c0", "-ar", "44100", "-f", "f32le", "-"], capture_output=True, stdin=subprocess.DEVNULL).stdout, "<f4")); return np.nonzero(a > .001)[0][-1] / 44100
N = np.array(sorted(got)); L = np.array([np.median([end(f) for f in got[q]]) for q in N]); z = np.isin(N, list(C7)); print("lengths at 0.001:", " ".join(f"{N[i]}{L[i]:.3f}" for i in np.argsort(L)), "| the seven are the shortest:", L[z].max() < L[~z].min())
def look(lab, P):
    o = np.array([i for i, q in enumerate(N) if len(P[q]) > 30]); l = L[o]; s = z[o]
    for nm, f in (("mean without the longest tenth", lambda v: np.sort(v)[:int(.9 * len(v))].mean()), ("middle value", np.median), ("mean", np.mean)):
        m = np.array([f(np.array(P[q], float)) for q in N[o]]); A = np.c_[np.ones(len(o)), l]; B = np.c_[A, s]; e = [0, 0]
        for j in range(len(o)):
            k = np.arange(len(o)) != j
            for w, X in enumerate((A, B)): e[w] += (X[j] @ np.linalg.lstsq(X[k], m[k], rcond=None)[0] - m[j]) ** 2
        g = np.round(l / .04); y = np.array([[l[g == u].mean(), np.average(m[g == u], weights=[len(P[q]) for q in N[o][g == u]])] for u in np.unique(g)])
        print(f"{lab}, {nm}: r = {np.corrcoef(l, m)[0,1]:.4f} (r squared {np.corrcoef(l, m)[0,1]**2:.3f}), without the seven {np.corrcoef(l[~s], m[~s])[0,1]:.3f}, groups of equal length {np.corrcoef(y.T)[0,1]:.4f}; error line {e[0]:.3f}, line and step {e[1]:.3f} ({100*(1-e[1]/e[0]):.0f}% less)")
P = collections.defaultdict(list); B = sorted((int(r["number"]), int(r["time_utc_epoch"]), r["char"]) for r in V if r["series"] == "brill" and r["number"].isdigit() and len(r["char"]) == 1)
for a, b in zip(B, B[1:]):
    if b[0] - a[0] == 1 and 0 < b[1] - a[1] < 60: P[b[2]].append(b[1] - a[1])
look("BRILL", P); P = collections.defaultdict(list); B = sorted((int(r["time_utc_epoch"]), r["char"]) for r in V if r["season"] == "17" and len(r["char"]) == 1)
for a, b in zip(B, B[1:]):
    if 0 < b[0] - a[0] < 60: P[b[1]].append(b[0] - a[0])
look("season 17 (digits)", P)
