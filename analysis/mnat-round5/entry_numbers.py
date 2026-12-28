"""entry_numbers.py STRANDS.pkl PUB.pkl : the number of each entry, strand by strand. Marks: CHECKS.txt, step 4"""
from letters import *
def heads(n):
    """(place, low byte, second byte) of the entry that begins at each FindInBlueprintManager or value"""
    o, w = O[n], WT[n]; out = []; last = -99
    for a, z, k in FR[n]:
        if k and k[0] == MAN: s = a - 13
        elif not k and z - a > 2: s = a - 21
        else: continue
        if s < 1 or s - last < 5: continue
        v = read(o, w, s - 1, 10)
        if not np.isfinite(v).all(): continue
        if max(abs(v[3]), abs(v[4]), abs(v[6]), abs(v[7]), abs(v[8])) > 22: continue
        out.append((s, float(v[1]), float(v[2]), a, z, k[0] if k else None)); last = s
    return out
def line(h):
    """number = low + 256 * high, growing by one or a little more: best start for the low byte, by steps from entry to entry"""
    lo = np.array([x[1] for x in h]); hi = np.array([x[2] for x in h]); return lo, hi
if __name__ == "__main__":
    for n in range(len(O)):
        if LO[n][0] > 9: continue
        h = heads(n)
        if len(h) < 5: continue
        lo, hi = line(h); i = np.arange(len(h)); d = (np.diff(lo) + 128) % 256 - 128; print("strand %2d (%s) error %.1f entries %3d | second byte: middle %.0f, quarters %.0f %.0f | low byte first %.0f last %.0f | step from entry to entry: middle %.1f, share 0 to 4: %.2f" % (n, "BELT" if PB[n] is PR[0] else "RATE", LO[n][0], len(h), np.median(hi), *np.percentile(hi, [25, 75]), lo[0] % 256, lo[-1] % 256, np.median(d), np.mean((d > -3) & (d < 7))), flush=True)
