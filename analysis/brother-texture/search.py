"""BROTHER against every texture. python -B -I search.py BROTHER.npy STORE LIST.tsv OUT.tsv A|B|O [START END]    Continues where OUT.tsv stops.
Targets: BROTHER, then the cut-up copies (8 in A, 2 in B).
O: stage A with other composites as targets (BROTHER.npy is then their .npz, made by analysis/families/brother-lock/prep.py), for comparison only."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from lib import *; import time
bro, store, lst, out, st = sys.argv[1:6]
if st == "O":
    from PIL import Image; Z = np.load(bro); NM = [n for n in Z if min(Z[n].shape[:2]) >= 400 and "/" not in n and "known" not in n and n != "BROTHER"][:12]; print("targets:", NM); D = [target(np.asarray(Image.fromarray(Z[n].astype(np.float32).mean(2)).resize((512, 512)))) for n in NM]
else: g = target(np.load(bro)); seeds = range(1, 9) if st == "A" else (1, 5); D = [g] + [decoy(g, s) for s in seeds]
TC, TF, TP = targets(D)
L = [l.rstrip("\n").split("\t") for l in open(lst)][1:]; L = L[int(sys.argv[6]):int(sys.argv[7])] if len(sys.argv) > 7 else L; done = {l.split("\t")[0] for l in open(out)} if os.path.exists(out) else set(); t0 = time.time(); fo = open(out, "a")
for j, l in enumerate(L):
    if l[0] in done: continue
    ch = channels(np.load(f"{store}/{l[0]}.npy"))
    if not ch or (st == "B" and not {"grey", "alpha"} & {n for n, _ in ch}): continue
    with torch.no_grad(): r = stageA(ch, TC, TF) if st != "B" else stageB(ch, TC, TP)
    for t, b in enumerate(r): fo.write(f"{l[0]}\t{t}\t{b[0]:.3f}\t{b[1]:.4f}\t" + "\t".join(map(str, b[2:])) + "\n")
    fo.flush()
    if j % 50 == 0: print(j, len(L), "%.0f s" % (time.time() - t0), flush=True)
