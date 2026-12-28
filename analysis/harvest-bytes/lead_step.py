"""Second check, written apart from the other scripts. In VOX ADPCM the largest step is 1552 x 1.875 = 2910 of 4096, or 71.0% of full height; in IMA ADPCM it is 93.7%; plain bytes or numbers have no limit below 100%.
So: how large are the steps between neighbouring points, over the whole layer, up and down?  Points on the floor or ceiling are named by position only.   python3 lead_step.py p.i16"""
import sys, numpy as np
P = np.memmap(sys.argv[1], np.int16, "r"); R = 5000
print(len(P), "points; steps in % of the way from floor to ceiling. Both measured for each ten minutes from the most frequent low and high value")
tot = np.zeros(141); 
def lim(x): h = np.bincount((x.astype(int) + 32768) // 100, minlength=656); m = len(h) // 2; return (h[:m].argmax() + .5) * 100 - 32768, (h[m:].argmax() + m + .5) * 100 - 32768
print("   from   floor ceiling | leave the floor: 65-69 69-73 73-77 77-85 85-100+ | leave the ceiling: same | thousands")
def cnt(d): return " ".join("%7.1f" % (np.sum((d >= a) & (d < b)) / 1e3) for a, b in ((65, 69), (69, 73), (73, 77), (77, 85), (85, 140)))
U = np.zeros(141); D = np.zeros(141)
for t in range(0, len(P) - 600 * R, 600 * R):
    x = np.asarray(P[t:t + 600 * R]); lo, hi = lim(x)
    if hi - lo < 25000: continue
    h = (x - lo) / (hi - lo) * 100; d = np.diff(h); f = np.abs(h[:-1]) < 4; c = np.abs(h[:-1] - 100) < 4; u = d[f & (d > 20)]; v = -d[c & (d < -20)]
    print("%2d:%02d  %7.0f %7.0f | %s | %s" % (t // R // 3600, t // R % 3600 // 60, lo, hi, cnt(u), cnt(v))); U += np.bincount(np.clip(u, 0, 140).astype(int), minlength=141); D += np.bincount(np.clip(v, 0, 140).astype(int), minlength=141)
for n, H in (("up from the floor", U), ("down from the ceiling", D)):
    s = H.sum(); q = np.cumsum(H) / s; print("%s: %d steps over 20%%; larger than 77%%: %.3f%%, larger than 85%%: %.4f%%; histogram from 50 in ones:" % (n, s, 100 * H[77:].sum() / s, 100 * H[85:].sum() / s), H[50:100].astype(int).tolist())
