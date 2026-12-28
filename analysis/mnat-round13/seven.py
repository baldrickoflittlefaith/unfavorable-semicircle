"""Test 3 of CHECKS.txt: are 1 4 8 9 F V X exactly the characters shorter than 1.78 s, and does the pause drop at that length?
   nice PY -B analysis/mnat-round13/seven.py > analysis/mnat-round13/seven.txt      (from the project folder)"""
import csv, collections, glob, os, re, subprocess, numpy as np
C7 = set("1489FVX"); D = "archive-org/first-channel-clips/brill/"; N = "archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/Twitter/NIL series/"
def sh(*a): return subprocess.run(a, capture_output=True, stdin=subprocess.DEVNULL).stdout
def raw(f): return np.abs(np.frombuffer(sh("ffmpeg", "-nostdin", "-v", "error", "-i", f, "-map", "0:a:0", "-af", "pan=mono|c0=c0", "-ar", "44100", "-f", "f32le", "-"), "<f4"))
def info(f):
    t = sh("ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries", "stream=duration:packet=size", "-of", "csv=p=0", f).decode().split(); b = sum(int(x.strip(",")) for x in t if x.strip(",").isdigit()); d = [float(x.strip(",")) for x in t if re.fullmatch(r"\d+\.\d+,?", x)]; return b, d[0] if d else np.nan
name = {f[-15:-4]: f for f in os.listdir(D)}; V = [r for r in csv.DictReader(open("analysis/videos.csv", encoding="utf-8"))]; got = collections.defaultdict(list)
for r in V:
    f = name.get(r["youtube_id"])
    if r["series"] == "brill" and len(r["char"]) == 1 and f and len(got[r["char"]]) < 3: got[r["char"]].append(D + f)
nil = open("transcripts/nil.txt").read().split() if False else None
W = collections.defaultdict(dict)
for c, fs in got.items():
    q = []
    for f in fs:
        a = raw(f); on = lambda t: np.nonzero(a > t)[0]; b, d = info(f); q.append((on(.002)[-1] / 44100, on(.02)[-1] / 44100, (on(.002)[-1] - on(.002)[0]) / 44100, (on(.02)[-1] - on(.02)[0]) / 44100, (on(.1)[-1] - on(.1)[0]) / 44100, b, d, os.path.getsize(f)))
    for i, n in enumerate(("end of sound (0.002)", "end of sound (0.02)", "first to last, 0.002", "first to last, 0.02", "first to last, 0.1", "bytes of sound", "stored length", "bytes of file")): W[n][c] = float(np.median(np.array(q)[:, i]))
S = sorted(got); print(len(S), "characters")
for n, w in W.items():
    a = np.array([w[c] for c in S if c in C7]); b = np.array([w[c] for c in S if c not in C7]); auc = (b[:, None] < a).mean() + (b[:, None] == a).mean() / 2; o = sorted(S, key=lambda c: w[c])
    print(f"   {n:22s} the seven {a.min():.3f} to {a.max():.3f}, the others from {b.min():.3f}; wrongly ordered pairs {auc:.3f} (0 = the seven are the shortest); in order: {' '.join(o[:14])}")
# pauses
P = collections.defaultdict(list); B = sorted((int(r["number"]), int(r["time_utc_epoch"]), r["char"]) for r in V if r["series"] == "brill" and r["number"].isdigit() and len(r["char"]) == 1)
for (n0, t0, c0), (n1, t1, c1) in zip(B, B[1:]):
    if n1 - n0 == 1 and 0 < t1 - t0 < 60: P[c1].append(t1 - t0)
L = np.array([W["end of sound (0.002)"][c] for c in S]); se = np.array([c in C7 for c in S])
for lab, f in (("mean", np.mean), ("mean without the longest tenth", lambda v: np.sort(v)[:int(.9 * len(v))].mean()), ("middle value", np.median), ("share under 17 s", lambda v: np.mean(np.array(v) < 17))):
    m = np.array([f(np.array(P[c], float)) for c in S]); r = lambda k: np.corrcoef(L[k], m[k])[0, 1]
    e1 = e2 = 0
    for i in range(len(S)):
        k = np.arange(len(S)) != i; X1 = np.c_[np.ones(len(S)), L]; X2 = np.c_[X1, se]; e1 += (X1[i] @ np.linalg.lstsq(X1[k], m[k], rcond=None)[0] - m[i]) ** 2; e2 += (X2[i] @ np.linalg.lstsq(X2[k], m[k], rcond=None)[0] - m[i]) ** 2
    X3 = lambda t: np.c_[np.ones(len(S)), L, L < t]; T = np.arange(1.52, 2.05, .02); res = [((X3(t) @ np.linalg.lstsq(X3(t), m, rcond=None)[0] - m) ** 2).sum() for t in T]
    print(f"PAUSE before, {lab}: with length r = {r(np.ones(len(S), bool)):.4f}, without the seven {r(~se):.3f}, within the seven {r(se):.3f}; error of characters left out: line {e1:.4g}, line and a step for the seven {e2:.4g} ({100*(1-e2/e1):.0f}% less); best place of a step in length {T[int(np.argmin(res))]:.2f} s")
