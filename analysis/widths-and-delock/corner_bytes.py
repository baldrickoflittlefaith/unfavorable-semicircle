"""The marks in the first pixels of the third channel's pictures, with doubled frames taken out: a grey marker, then eight black or white
pixels, again and again = one byte each. Prints the pixels and the letters. Every start (0-8) and both bit orders are shown where unclear."""
import sys; sys.path.insert(0, __file__.rpartition("/")[0])
from common import *
F = dict(port="♐PORT.mp4", run="♐RUN.mp4", node="♐NODE.mp4", coef="♐COEF.mp4", cfo="♐CFO.mp4", gen="♐GEN.mp4")
for n, f in F.items():
    x = undo_rate(raw601(ARCH + f, n))[0]; v = x.mean(1); s = x.max(1) - x.min(1); k = np.where(s > 40, "?", np.where(v > 200, "1", np.where(v < 45, "0", np.where((v > 60) & (v < 180), "|", "?")))); t = "".join(k[:400]); print(f"\n{n}: first 400 colours (1 white, 0 black, | grey, ? anything else)\n  {t}")
    for i in range(9): # marker places
        g = [j for j in range(i, 391, 9) if t[j] == "|" and set(t[j + 1:j + 9]) <= {"0", "1"}]
        if len(g) >= 3: b = [int(t[j + 1:j + 9], 2) for j in g]; r = [int(t[j + 1:j + 9][::-1], 2) for j in g]; print(f"  markers at {i} + 9k: {len(g)} bytes from {g[0]} to {g[-1] + 8}: first bit highest {bytes(b)!r}; last bit highest {bytes(r)!r}")
print("\nThe first 80 pixels of the first 12 and last 3 rows, at the true widths:")
for n, w in (("node", 699), ("port", 332), ("run", 449), ("cfo", 365), ("gen", 240)):
    x = undo_rate(raw601(ARCH + F[n], n))[0]; print(n)
    for r in (*range(12), *range(len(x) // w - 3, len(x) // w)):
        q = x[r * w:r * w + 80]; v = q.mean(1); s = q.max(1) - q.min(1); t = "".join(np.where(s > 25, "?", np.where(v > 200, "1", np.where(v < 45, "0", "|"))))
        l = "".join(chr(int(t[j:j + 8], 2)) if set(t[j:j + 8]) <= {"0", "1"} else "." for j in range(0, 72, 9)); print(f"  row {r:3d} {t}  {l!r}")
