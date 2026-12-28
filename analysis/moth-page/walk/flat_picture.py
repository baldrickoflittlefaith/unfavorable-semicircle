"""The community's flat picture of MOTH against the decoded colours: colour order, last video, missing frames. Run from the project folder: nice python3 -B analysis/moth-page/walk/flat_picture.py > analysis/moth-page/walk/flat_picture.txt"""
import numpy as np
from PIL import Image; Image.MAX_IMAGE_PIXELS = None
a = np.asarray(Image.open("sources/community-wiki/docs/MOTH_composite.full.png")); print("size", a.shape[1], "x", a.shape[0]); a = a.reshape(-1, 4); a = a[a[:, 3] > 0][:, :3].astype(int); print("frames drawn", len(a), "; frames in MOTH 0 to 43:", 44000000, "; share missing %.4f" % (1 - len(a) / 44000000))
R = lambda k: np.fromfile(f"viewer/composites/series/moth-{k}.rgb", np.uint8).reshape(-1, 3).astype(int); m = R(0)[:3000]
print("first 3,000 frames, mean difference: colours as they are %.2f, red and blue exchanged %.2f" % (np.abs(a[:3000] - m).mean(), np.abs(a[:3000, ::-1] - m).mean()))
def best(x, y, i): q = np.arange(0, 20000, 97); return min((np.abs(x[i + q] - y[j + q]).max(1).mean(), j) for j in range(max(0, i - 5000), min(len(y) - 20000, i + 5000)))
for k in (43, 44): y = R(k); e = min((np.abs(a[-20000::97] - y[len(y) - 20000 - d:len(y) - d][::97]).max(1).mean(), d) for d in range(3000)); print(f"last 20,000 frames drawn against the end of MOTH {k}: mean miss {e[0]:.2f}, {e[1]} frames before its end")
