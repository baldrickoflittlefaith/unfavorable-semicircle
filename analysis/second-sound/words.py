"""words.py > words.txt : on-off characters in the 55 sounds of the Twitter series of 2016 (step 5B of CHECKS.txt)."""
import os, subprocess, numpy as np
P = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); A = P+"/archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/Twitter/"; W = P+"/work/second-sound/twitter.tsv"
M = dict(zip([".-", "-...", "-.-.", "-..", ".", "..-.", "--.", "....", "..", ".---", "-.-", ".-..", "--", "-.", "---", ".--.", "--.-", ".-.", "...", "-", "..-", "...-", ".--", "-..-", "-.--", "--.."], "abcdefghijklmnopqrstuvwxyz"))
seen = {}
for l in open(W):
    s, f, m = l.rstrip("\n").split("\t")
    if s in ("CAB", "NIL", "MUL") and m not in seen: seen[m] = (s, f)
folder = {}
for r, d, fs in os.walk(A):
    for f in fs: folder[f] = r
got = {}
for m, (s, f) in sorted(seen.items(), key=lambda q: q[1]):
    b = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", folder[f]+"/"+f, "-map", "0:a:0", "-ar", "16000", "-f", "f32le", "-ac", "2", "-"], stdin=subprocess.DEVNULL, stdout=subprocess.PIPE).stdout; x = np.frombuffer(b, "<f4").reshape(-1, 2); e = np.sqrt((x[:len(x)//160*160]**2).mean(1).reshape(-1, 160).mean(1)); e = np.convolve(e, np.ones(3)/3, "same")
    on = np.r_[0, (e > .35*np.percentile(e, 95)).astype(int), 0]; a, z = np.flatnonzero(np.diff(on) == 1), np.flatnonzero(np.diff(on) == -1); L = (z-a)*.01; L = L[L >= .03]
    q = np.sort(L); r = q[1:]/q[:-1] if len(q) > 1 else np.array([1.]); j = int(r.argmax()); two = len(q) > 1 and r[j] > 1.6; sh, lo = (q[:j+1].mean(), q[j+1:].mean()) if two else (q.mean() if len(q) else 0, 0); ratio = lo/sh if two else 0; ok = two and 2.5 <= ratio <= 3.5
    code = "".join("-" if v > (sh+lo)/2 else "." for v in L) if two else ""; got.setdefault("static" if s in ("CAB", "MUL") else "voice", []).append((ok, code)); print("%s %s: %.2f s, bursts %s, long to short %.2f%s %s %s" % (s, m[:8], len(x)/16000, np.round(L, 2).tolist(), ratio, " PASS" if ok else "", code, M.get(code, "") if s != "NIL" else ""))
for k, v in got.items(): print(k, len(v), "sounds, on-off code in", sum(o for o, _ in v))
