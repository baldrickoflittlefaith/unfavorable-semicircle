"""Draws the pictures.  python3 analysis/dual-lock/figures.py FOLDER_WITH_TSVS"""
import sys
from walls import *
from PIL import Image
F = sys.argv[1]; HERE = os.path.dirname(os.path.abspath(__file__)) + "/"; P = pics.pictures(); z, n = 4, 560; f = lambda a: ((a - a.min()) / np.ptp(a) * 255).astype(np.uint8); g3 = lambda a: np.repeat(f(a)[..., None], 3, 2)
D = pics.shapes()["DUAL"]; PL = pics.planted(P["LOCK"], .5, 0, False); rows = [l.rstrip("\n").split("\t") for t in ("stretch.tsv", "stretch-planted.tsv") for l in open(f"{F}/{t}")]; out = []
for pn, sn, X in (("LOCK", "DUAL", D), ("B rings 3", "DUAL", D), ("LOCK", "planted 0.5 0", PL)):
    r = next(r for r in rows if r[0] == pn and r[1] == sn and r[2] == "plain"); s, t, m, dx, dy, st, sk = map(float, r[5].split(",")); V = wallmap(X, 2, D2 * z, n, 1.5); print(pn, sn, r[4])
    E, _ = turn(edgeset(P[pn])[0], s * D2 * z, t, m, n, dx * z, dy * z, st, sk); G, _ = turn(blur(np.sqrt(P[pn].mean(2)), 1.5), s * D2 * z, t, m, n, dx * z, dy * z, st, sk)
    out.append(np.concatenate([g3(G), g3(V), np.stack([f(E ** .7), f(V), 0 * f(V)], -1)], 1))
Image.fromarray(np.concatenate(out)).resize((1260, 1260), Image.LANCZOS).save(HERE + "lock-scrambled-and-planted.png")
G = img = pics.img(pics.DOC + "june_22_GOLDEN_version.png").reshape(-1, 3); X = pics.rgb(*[f"{pics.SER}dual-{i}.rgb" for i in range(10)]); X = X[:len(X) // 2 * 2].reshape(-1, 2, 3).mean(1)[:len(G)]
h = np.flatnonzero(np.abs(G - X).max(1) <= 6); o = (G.reshape(769, 769, 3) * .3).astype(np.uint8); q = np.zeros((769, 769, 3), np.uint8)
for k in h:
    y, x = divmod(int(k), 769); q[max(0, y - 2):y + 3, max(0, x - 2):x + 3] = np.clip(G[k] * 1.3, 0, 255)
Image.fromarray(np.concatenate([o, np.zeros((769, 12, 3), np.uint8) + 60, q], 1)).save(HERE + "golden-specks-of-dual.png")
