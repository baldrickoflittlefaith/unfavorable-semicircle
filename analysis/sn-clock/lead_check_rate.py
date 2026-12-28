"""lead_check_rate.py : lead_check.py for RATE, same marks, set before the run; windows of 0.25 s, seed 11, 12 with a clock and marked as files, 12 without; no limit for each video, as there is one. Values joined by straight lines bend only at the values, so the second difference of the wave is large once per value and small between.
For a clock r the size of the bend is folded at r; the measure is how far it gathers at one phase: |sum b exp(2 pi i r t)| / sum b.
Sample drawn beforehand by seed 11: 12 sounds of BELT marked as files with a clock of 9,000 to 14,000 and 0.15 s or longer, at most two a video, and 12 marked without a clock, of the same length.
Said beforehand: with a file the strongest rate within 0.3% of the stated clock lies within 0.03% of it and is at least twice the strongest of rates 1 to 8% away, in 10 of 12. Without a clock no rate from 9,000 to 14,000 exceeds 0.25, in 10 of 12.
Rows: for each of the 12 files the values are read at the bends, and the likeness of each value to the one 2 to 80 places later is given: a table has one distance that stands out, noise has none."""
import sys, csv, subprocess, glob, collections, numpy as np
sr = 44100; cache = {}
def load(k):
    if k not in cache:
        f = sys.argv[1]; cache[k] = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", "2", "-ar", str(sr), "-f", "f32le", "-"], capture_output=True).stdout, "<f4").reshape(-1, 2).astype(float)
    return cache[k]
def seg(r): a = load(r["track"]); i = int(float(r["start"])*sr)+400; n = int(float(r["length"])*sr)-800; return a[i:i+n, "LR".find(r["side"]) if r["side"] in "LR" else 0]
def gather(x, R): b = np.abs(np.diff(x, 2)); b = np.minimum(b, np.quantile(b, .97)); t = (np.arange(len(b))+1)/sr; b = b-b.mean()*0; return np.array([abs((b*np.exp(-2j*np.pi*r*t)).sum())/b.sum() for r in R])
g = np.random.default_rng(11); V = [r for r in csv.DictReader(open("analysis/sn-clock/verdict-RATE.tsv"), delimiter="\t") if r["file"] == "1" and 9000 < float(r["rate"]) < 14000 and float(r["length"]) >= .15]
Z = [r for r in csv.DictReader(open("analysis/sn-clock/survey-RATE.tsv"), delimiter="\t") if r["clock"] == "0" and float(r["length"]) >= .15 and float(r["rate"]) == 0]
def pick(L):
    c = collections.Counter(); o = []
    for i in g.permutation(len(L)):
        if c[L[i]["track"]] < 99: c[L[i]["track"]] += 1; o.append(L[i])
        if len(o) == 12: return o
    return o
print(len(V), "files and", len(Z), "without a clock to draw from"); ok = 0
for r in pick(V):
    x = seg(r); q = float(r["rate"]); near = q*(1+np.arange(-.003, .003, .00005)); far = q*np.r_[1-np.arange(.01, .08, .0002), 1+np.arange(.01, .08, .0002)]; a, b = gather(x, near), gather(x, far).max(); p = near[a.argmax()]; good = abs(p/q-1) < 3e-4 and a.max() > 2*b; ok += good
    ph = -np.angle((lambda b: (b*np.exp(-2j*np.pi*p*(np.arange(len(b))+1)/sr)).sum())(np.abs(np.diff(x, 2))))/2/np.pi; t = np.arange(0, int(len(x)*p/sr)-2)+(ph % 1); v = np.interp(t/p*sr, np.arange(len(x)), x); v = v-v.mean(); L = [np.corrcoef(v[:-k], v[k:])[0, 1] for k in range(2, 81)]; o = np.argsort(L)[::-1]
    print(f"file  {r['track']}{r['side']} {float(r['start']):8.2f} s, {float(r['length']):.2f} s | stated {q:.1f}, found {p:.1f} | {a.max():.3f} against {b:.3f} elsewhere | {'yes' if good else 'NO'} | rows of {o[0]+2} ({L[o[0]]:.2f}), {o[1]+2} ({L[o[1]]:.2f}); middle {np.median(L):.2f}")
print("files confirmed:", ok, "of 12"); n = 0
for r in pick(Z):
    m = gather(seg(r), np.arange(9000, 14000, 2.)).max(); n += m < .25; print(f"none  {r['track']}{r['side']} {float(r['start']):8.2f} s | strongest {m:.3f}")
print("without a clock:", n, "of 12")
