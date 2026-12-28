"""forward.py STRANDS PUB S.pkl : step 2b. Unknown strings of strands 19, 25 and 64 by words; the first 13 letters of the class of 24"""
import sys; sys.path.insert(0, __file__.rsplit("/", 2)[0] + "/mnat-round5")
from words5 import *; from names import load, name; from readall import strings
q2, NM, D = load(sys.argv[2]); S = pickle.load(open(sys.argv[3], "rb")); fam = {380, 444, 915, 1364, 1369}; tot = collections.Counter(); hide = 0
for n in (19, 25, 64):
    d = S[n]; y, sg = d["y"], d["sg"]; print("strand", n, "sigma %.2f" % sg)
    prev = []
    for a, b in strings(y, sg):
        if b - a < 3: continue
        z = y[a:b]
        if not np.isfinite(z).all(): continue
        L = y[a - 4] - 1 if a >= 4 else 0; r = name(z, D, max(1.4 * sg, 2.2), 1.4); hx = b - a == 32
        if r: prev.append(r[0].decode()); tot["named"] += 1; tot["backwards named"] += name(z[::-1], D, max(1.4 * sg, 2.2), 1.4) is not None; w = NM[r[0]]; tag = "" if w & fam or hx else "  <- not in the template family, public indexes %d" % len(w); (tag or hx) and print("   named %-34s place %d error %.1f next %.1f%s" % (r[0].decode() if not hx else "[public box number] " + r[0].decode(), a, r[1], r[2], tag)); continue
        if abs(L - (b - a)) > 3 * sg + 1 or b - a > 40 or hx: tot["length does not agree, or a box number"] += 1; prev.append("[%d]" % (b - a)); continue
        v = verdict(z, sg); k = verdict(z[::-1], sg, 30); s = verdict(rng.permutation(z), sg, 30); tot["open strings"] += 1; tot[v[3] or "none"] += 1; tot["backwards " + (k[3] or "none")] += 1; tot["shuffled " + (s[3] or "none")] += 1
        print("   open: %2d letters, place %d, after %s: %s" % (b - a, a, [p for p in prev if p != "FindInBlueprintManager"][-3:], "READ %s (margin %.1f, error %.1f)" % v[:3] if v[3] == "READ" else (v[3] or "none") + ", margin %.1f" % v[1])); prev.append("(%d)" % (b - a))
print(dict(tot)); a = [(S[n]["y"][p:p + 24], S[n]["sg"]) for n, p in ((3, 624), (5, 843))]; z = sum(y / s ** 2 for y, s in a) / sum(s ** -2 for _, s in a); v = verdict(z[:13], 2.6); print("the 13 letters before Character_C: margin %.1f, error %.1f, %s" % (v[1], v[2], v[3] or "open"))
