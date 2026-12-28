#!/usr/bin/env python3
"""Figures measured for the page on BRILL 49999 beyond the older results. Run from the project folder, after analysis/fresh-reader/brill49999_by_hand.py has filled TEMP:
  nice python -B analysis/brill49999-page/measure.py TEMP > analysis/brill49999-page/measure.txt"""
import sys, numpy as np
from pathlib import Path
from scipy import signal
T = Path(sys.argv[1]); sr = 44100; B, P0 = .78331644, .71512; H = "analysis/brill-blocks/"
s = np.memmap(T/"s.raw", np.int16, "r").reshape(-1, 2)
def corr(a, b): a = a-a.mean(); b = b-b.mean(); return float(a@b/np.sqrt((a@a)*(b@b)))
print("1. PICTURE: frame k shows pixel floor(38 k / 30 + start); average colour of the frame, average of red, green and blue")
f = np.fromfile(T/"f.rgb", np.uint8).reshape(-1, 3).mean(1); p = np.fromfile(T/"p.rgb", np.uint8).reshape(-1, 3).mean(1); k = np.arange(len(f))
q = np.fromfile("viewer/composites/one-offs/brill-49999-long.rgb", np.uint8).reshape(-1, 3).mean(1)
for st in (0, .1, .2, .34, .35, .5, .7, .9):
    n = np.floor(k*38/30+st+1e-9).astype(int); ok = n < len(p); print(f"   start {st:.2f}: {corr(f[ok], p[n[ok]]):.3f}   with the colours the viewer uses {corr(q[ok], p[n[ok]]):.3f}")
seen = set(np.floor(k*38/30+.35).astype(int)); lost = range(40221, 49999); print(f"   pixels 40,221 to 49,998 shown: {sum(x in seen for x in lost)} of {len(lost)}")
br = set(int(v*10000+x) for v in range(16) for x in np.floor(np.arange(5406)*55.5/30).astype(int) if x < 10000)
print(f"   of the same pixels BRINE (May 2016, 55.5 a second, rows 1 to 160) shows about {sum(x in br for x in lost)}; the two together {sum(x in br or x in seen for x in lost)}")
print("2. THE VOICE: how much later the same sound returns, right side 700 to 1,700 Hz (the 4 and the 9s) and left side 40 to 700 Hz (loud layer), against whole blocks")
def piece(t0, t1, ch, lo, hi):
    a = int(round(t0*sr)); x = s[a-4410:a+int(round((t1-t0)*sr))+4410, ch].astype(float)
    return signal.sosfiltfilt(signal.butter(4, (lo, hi), "band", fs=sr, output="sos"), x)[4410:-4410]
def lag(t0, t1, ch, lo, hi, guess, w=.02):
    x = piece(t0, t1, ch, lo, hi); y = piece(t0+guess-w, t1+guess+w, ch, lo, hi); c = signal.correlate(y, x, "valid", "fft"); j = int(c.argmax())
    a, b, d = c[j-1:j+2]; fr = .5*(a-d)/(a-2*b+d); g = (int(round((t0+guess-w)*sr))+j+fr-int(round(t0*sr)))/sr; return g, corr(x, y[j:j+len(x)])
for nb in (675, 1143, 468):
    t = 0 if nb != 468 else 675*B
    for name, a, b, ch, lo, hi in (("the 4, right", 103.6, 104.5, 1, 700, 1700), ("the three 9s, right", 105.1, 109.4, 1, 700, 1700), ("loud layer, left, 1:48 to 1:58", 108, 118, 0, 40, 700), ("the 0, left", 101.8, 102.6, 0, 700, 1700)):
        g, r = lag(a+t, b+t, ch, lo, hi, nb*B); print(f"   {nb:5} blocks = {nb*B:.5f} s | {name:32} {g:.5f} s, off by {(g-nb*B)*1000:+.3f} ms, likeness {r:.3f}")
print("   place of the library that the left side's layer plays under the 4 (smap.tsv):")
for b0, sm in ((131, 1659.9104), (806, 2334.9104), (1274, 2802.9104)): print(f"      block {b0} at {P0+b0*B:.2f} s: place {sm-b0:.2f}")
print("   steps between the spoken characters at 1:42, right:")
print("3. MIRROR near 583.50: place on the grid"); m0 = 583.5025; print(f"   ({m0} - {P0}) / {B} = {(m0-P0)/B:.4f}; place 744 is at {P0+744*B:.4f} s")
R = [l.split() for l in list(open(H+"placed.tsv"))[1:]]; L = [l.split() for l in list(open(H+"smap.tsv"))[1:]]
print("4. WHAT unfavorablist LOGGED on 12 June 2016 against the joins of the maps (smap.tsv left, placed.tsv right)")
joins = {"left": sorted({float(x) for l in L if float(l[6]) >= .035 for x in (int(l[0]), int(l[1])+1)}), "right": sorted({float(x) for l in R for x in (int(l[0]), int(l[1])+1)})}
for t, w in ((168, "2:48 offset changes, begins"), (182, "3:02 ends"), (330, "5:30 looks like an edit"), (378, "6:18 end of it"), (648, "10:48 data transmission sounds, begins"), (669, "11:09 ends")):
    print("   "+w+": "+"; ".join(f"nearest {sd} join {P0+min(J, key=lambda x: abs(P0+x*B-t))*B:.1f} s, {P0+min(J, key=lambda x: abs(P0+x*B-t))*B-t:+.1f}" for sd, J in joins.items()))
for sd, J in joins.items(): print(f"   {sd}: {len(J)} joins, one second named at random lies within 1 s of one in {np.mean([min(abs(P0+x*B-t) for x in J) <= 1 for t in range(1324)]):.2f} of cases")
print("5. SHARES of the 1,690 blocks (placed.tsv; A = main sound)")
A = Bn = O = 0; places = set()
for a, b, u, v, d, st in R:
    a, b, u = int(a), int(b), float(u); n = b-a+1
    if st == "OPEN": O += n; continue
    isB = u > 614 or a in (1061, 1073, 1546, 1609)
    if isB: Bn += n
    else: A += n
    lo = min(u, float(v)); places |= {round(lo+i, 2) for i in range(n)}
print(f"   main sound {A} blocks = {A*B/60:.2f} min; library alone {Bn} = {Bn*B/60:.2f} min; open {O}; rest {1690-A-Bn-O}; different places {len(places)}")
bts = lambda P: sum(1 for _ in P)*5000*B
SL = {round(min(float(l[4]), float(l[5]))+i, 2) for l in L if float(l[6]) >= .035 and l[3] == "-" for i in range(int(l[1])-int(l[0])+1)}
def cover(P): return sum(1 for _ in {int(x) for x in P})
print(f"   bytes of jfxwebkit.dll: right side {bts(places)/1e6:.2f} million, with the left side {cover(places | SL)*5000*B/1e6:.2f} million, of 39.3 million")
A2 = [l for l in R if l[5] != "OPEN"]; print("   turned:", sum(int(l[1])-int(l[0])+1 for l in A2 if l[4] == "1"), "forwards:", sum(int(l[1])-int(l[0])+1 for l in A2 if l[4] == "0"))
