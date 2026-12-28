"""search.py real|back|other : search A. All FILE references over the soundtracks, all speeds, stage 1 and 2. Writes WORK/a-NAME.pkl."""
import sys
from known import *
w = sys.argv[1]; T = [0, 1, 12, 13, 15, 18, 19, 32, 45, 48]; names = [f"BR{n}{c}" for n in T for c in "LR"] if w != "other" else [f"OT{i:02d}" for i in range(20)]
B = len(sys.argv) > 2; ids = np.array([i for i, k in enumerate(K) if k["file"]])
if B:                                                                                    # C: the other references that matched in search B
    b = pickle.load(open(f"{W}/b-real.pkl", "rb")); q = (b[1][:, 0] >= .5)&(b[1][:, 3] < .6*b[1][:, 0]); ids = np.array(sorted({int(i) for i in b[0][q, 0] if not K[int(i)]["file"]}))
T1 = Tracks(names, 1200, 2); R = Refs([X[i] for i in ids], w == "back"); h, tot = scan(T1, R, cut=.36); n0 = len(h); h = merge(h); T1 = None; f = fine(Tracks(names, 2300, 1), R, h); h[:, 0] = ids[h[:, 0].astype(int)]; pickle.dump((h, f, tot, names), open(f"{W}/{'c' if B else 'a'}-{w}.pkl", "wb"))
print(w, len(ids), "references;", tot.sum(0), "pieces, with enough detail;", n0, "hits,", len(h), "after merging; hits with stage 2 over", {c: int((f[:, 0] >= c).sum()) for c in (.4, .45, .5, .55, .6, .7, .8)}, "references:", {c: len(set(h[f[:, 0] >= c, 0])) for c in (.4, .5, .6, .7)}, "highest %.3f" % f[:, 0].max(), flush=True)
