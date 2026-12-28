"""Where does the strip along the bottom of GOLDEN begin? Row by row, 666 to 684 (rows from 0). Uses the frame colours that picture.py saved.
   python3 -B analysis/golden-page/v2/edge.py WORKFOLDER PICTURE.png"""
import glob, sys, numpy as np
from PIL import Image
G = np.load(glob.glob(sys.argv[1] + "/*GOLDEN*.npy")[0]).reshape(769, 769, 3); d = np.concatenate([np.load(glob.glob(sys.argv[1] + f"/*DUAL {i}-*.npy")[0]) for i in range(10)]); D = d[np.minimum(np.arange(769 * 769) * 2 + 1, len(d) - 1)].reshape(769, 769, 3)
hi = G.max(2); dark = (hi > 90) & (hi < 170); print("share of the 769 columns, even and odd columns: dark dots (highest value 90 to 170) | bright dots (200 or more), left half and right half | commonest colours, to the nearest 16")
for r in range(666, 685):
    q = [round(float(dark[r, s::2].mean()), 2) for s in (0, 1)]; u, n = np.unique((np.rint(G[r][hi[r] > 40] / 16) * 16).astype(int), axis=0, return_counts=True); o = np.argsort(-n)[:5]
    print(r, q, "|", round(float((hi[r, :384] >= 200).mean()), 2), round(float((hi[r, 385:] >= 200).mean()), 2), "|", [(tuple(u[i].tolist()), int(n[i])) for i in o])
a = np.clip(G[664:688], 0, 255).astype(np.uint8); L = np.kron(np.concatenate([a[:, 100:180], np.zeros((24, 4, 3), np.uint8) + 90, a[:, 420:500]], 1), np.ones((7, 7, 1), np.uint8)); Image.fromarray(L).save(sys.argv[2])
