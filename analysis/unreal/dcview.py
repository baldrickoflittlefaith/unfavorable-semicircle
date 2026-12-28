"""The best four pictures of dcbits.py for caf5ccfe: clip's bits first, then each picture's bits at its best setting. usage: dcview.py TEXTURES.pkl DCBITS.tsv OUT.png"""
import sys, os, csv, pickle, numpy as np, cv2
A = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + "/season15/files/jpeg/caf5ccfe_refine.npy"; T = {t[0]: t[4] for t in pickle.load(open(sys.argv[1], "rb"))}; out = [np.load(A)[..., 0] * 255]; seen = set()
for r in csv.DictReader(open(sys.argv[2]), delimiter="\t"):
    if r["clip"] != "caf5ccfe" or r["picture"] in seen or len(seen) == 4: continue
    seen.add(r["picture"]); im = T[r["picture"]]; g = cv2.cvtColor(im[..., :3], cv2.COLOR_BGR2GRAY) if r["channel"] == "grey" and im.shape[2] >= 3 else im[..., 0 if r["channel"] == "grey" else "BGRA".index(r["channel"])]
    x = cv2.resize(g.astype("f4"), (128, 128), interpolation=cv2.INTER_AREA); k = int(r["turn"]); x = np.rot90(x, k % 4); x = x[:, ::-1] if k > 3 else x; q = np.geomspace(4, 120, 64); q = q[abs(q - float(r["q"])).argmin()]
    out += [np.full((128, 6), 128), (np.floor(8 * (x - 128) / q + float(r["shift"])) % 2) * 255]; print(r["picture"], r["score"])
cv2.imwrite(sys.argv[3], cv2.resize(np.hstack(out).astype("u1"), None, fx=2, fy=2, interpolation=0))
