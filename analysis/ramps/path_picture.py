"""One round of MOTH (139 hours) as a line: time across, place in the chart down (top = yellow-cyan edge). Steep = fast."""
import sys; sys.path.insert(0, __file__.rpartition("/")[0] or ".")
from model import *
W, H = 1600, 297; im = np.ones((H, W, 3)); t = np.arange(0, PERIOD, 200); p = place(t)[0]; C = np.load(TMP + "/chart.npy").reshape(-1, 3) / 255
x = t * W // PERIOD; y = p // 33
for d in (0, 1, 2): im[(y + d).clip(0, H - 1), x] = C[p]
b = np.r_[0, END[:-1]] * W // PERIOD; im[:, b[b < W]] = np.minimum(im[:, b[b < W]], .82); save(im, OUT + "/moth-one-round.png")
[print(f"hold {2*h:>4d} frames  rows {a:>2d}->{e:<2d}  {h*abs(a-e)*99*2/30/3600:6.2f} h") for h, a, e in SEG]; print("round", PERIOD * 2 / 30 / 3600, "h")
