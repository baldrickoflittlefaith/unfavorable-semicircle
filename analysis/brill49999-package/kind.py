"""What the second package's table itself tells: the same coarse measures on the sound and on public packages with 500 to 750 exports.   usage: B49999=WORK W=10 kind.py HEADS_DIR..."""
import sys, os, numpy as np
sys.dont_write_bytecode = True; sys.path[:0] = ["analysis/season15/ue4"]; import uasset
V = np.load(os.environ["B49999"] + "/V622.npy"); rng = np.random.default_rng(8); z = V[:, 32:60]
def m(M): return [100 * (M[:, 25] > 60).mean(), M[:, 24].mean(), 100 * (M[:, 9] > 60).mean(), np.median(M[:, 8]), 100 * (M[:, 13] > 60).mean(), M[:, 0].std(), np.mean([abs(M[1:, 0] - M[:-1, 0]).mean()])]
print("a zero is read as over 60 in %.1f %% of cases, error %.1f" % (100 * (z > 60).mean(), z.std())); names = ("byte 25 over 60, %", "mean of byte 24", "byte 9 over 60, %", "median of byte 8", "byte 13 over 60, %", "spread of byte 0", "step of byte 0")
print("BRILL 49999:", "; ".join("%s %.0f" % q for q in zip(names, m(V)))); G = {}
print("control, first package, a Blueprint by its names, read the same way:", "; ".join("%s %.0f" % q for q in zip(names, m(np.roll(np.load(os.environ["B49999"] + "/fa8_exports.npz")["B"], 0, 1)[:169]))))
for d in sys.argv[1:]:
    for f in os.listdir(d):
        if f.endswith(".n"): continue
        b = open(d + "/" + f, "rb").read(); o = uasset.parse(b)
        if o["esz"] == 68 and 500 <= o["ec"] <= 750 and o["eo"] + 68 * o["ec"] <= len(b):
            t = np.frombuffer(b, "u1", 68 * o["ec"], o["eo"]).reshape(-1, 68); s = t[:, 24:28].copy().view("<i4")[:, 0]; k = "map" if "WorldSettings" in o["names"] else "Blueprint" if "EdGraphPin" in o["names"] else "other"; G.setdefault(k, []).append((m(t + rng.normal(0, z.std(), t.shape)), np.median(s), s.mean(), np.mean(t[:, 1] == 255), o["hdr"], len(b)))
for k, g in G.items(): q = np.array([x[0] for x in g]); print(f"{k}: {len(g)} files;", "; ".join("%s %.0f to %.0f" % (n, *np.percentile(q[:, i], [5, 95])) for i, n in enumerate(names)), "; median size %.0f to %.0f; header %.0f to %.0f" % (*np.percentile([x[1] for x in g], [5, 95]), *np.percentile([x[4] for x in g], [5, 95])))
