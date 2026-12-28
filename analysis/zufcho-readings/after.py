"""Added after the readings were scored; no mark.   python -B after.py FOLDER > after.txt"""
from common import *; W = Path(sys.argv[1]); L = lambda f: [l.split("\t") for l in (D / f).read_text().split("\n")[1:] if l]
g = [r for r in L("gate.tsv") if r[2] != "CLEAN"]; T, F, KD, OK = {}, {}, {}, {}
for r in g: T[r[0]] = T.get(r[0], 0) + float(r[5]); F[r[0]] = F.get(r[0], 0) + float(r[7]); KD[r[0]] = r[1]; OK[r[0], r[2], r[3]] = int(r[4])
z = sorted(float(r[-1]) for r in L("readings.tsv") if r[0] == "ZUFCHO")[::-1]; b = sorted(float(r[-1]) for r in L("readings.tsv") if r[0] == "backward")[::-1]
for k in ("made", "human"): q = sorted(T[c] for c in T if KD[c] == k); print(f"sum of four scores, true phrase, {k}: lowest {q[0]:.1f}, middle {np.median(q):.1f}, highest {q[-1]:.1f}; below ZUFCHO's highest reading ({z[0]:.1f}): {sum(v < z[0] for v in q)} of {len(q)}")
q = sorted(F.values()); print(f"wrong phrases on known sounds: middle {np.median(q):.1f}, highest five {[round(v, 1) for v in q[::-1][:5]]} of {len(q)}"); print(f"14 readings on ZUFCHO: {[round(v, 1) for v in z]}\n14 readings on ZUFCHO backward: {[round(v, 1) for v in b]}")
E = np.load(W / "letters.npz")
for v, zu in (("ORIG", 4), ("REST", 6)):
    n = sorted((int((E[f"{c}.{v}"].argmax(1) != 0).sum()), KD[c], OK[c, v, "letters"]) for c in T); print(f"letters, {v}: ZUFCHO has {zu} steps with a sound. The ten known cases with the fewest (steps, kind, decoys as high): {n[:10]}; fewer than or as many as ZUFCHO: {sum(a <= zu for a, *_ in n)} of {len(n)}")
