"""The third channel's known pictures with the 25-to-30 frame-rate change undone: true width, true size, and whether any keep their
colours on multiples of 16 (as the text videos do) or other even steps. Saves each picture at its true size."""
import sys; sys.path.insert(0, __file__.rpartition("/")[0])
from common import *
F = dict(port="♐PORT.mp4", run="♐RUN.mp4", node="♐NODE.mp4", coef="♐COEF.mp4", cfo="♐CFO.mp4", gen="♐GEN.mp4")
for n, f in F.items():
    a = raw601(ARCH + f, n); x, w, o = undo_rate(a); ac = autocorr(x, min(3000, len(x) // 2)); side = np.sort(np.stack([np.roll(ac, s) for s in (*range(-12, -2), *range(3, 13))]), 0); up = ac - (side[9] + side[10]) / 2; L = np.arange(20, len(ac) - 13); b = L[np.argsort(-up[L])[:4]]
    W = int(b[0]); print(f"{n}: {len(a)} saved -> {len(x)} at 25 (repeats that change {w:.1%}, other steps {o:.1%}); widths", [(int(k), round(float(up[k]), 3)) for k in b], f"-> {W} x {len(x) / W:.3f}")
    s = []
    for c in range(3):
        v = x[:, c]; v = v[(v > 8) & (v < 247)]; h = np.abs(np.array([np.exp(2j * np.pi * v / p).mean() for p in np.arange(3, 40.1, .25)])); s.append("RGB"[c] + " 16: %.3f, best step %.2f: %.3f" % (h[52], 3 + .25 * h[:100].argmax(), h[:100].max()))
    print("   evenly stepped colours (1 = all on the steps):", "; ".join(s))
    R = -(-len(x) // W); im = np.zeros((R * W, 3), np.uint8); im[:len(x)] = x.round().clip(0, 255); Image.fromarray(im.reshape(R, W, 3)).save(f"{HERE}/pictures/{n}-{W}.png")
