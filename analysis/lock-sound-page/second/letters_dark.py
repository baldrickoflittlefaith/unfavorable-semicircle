"""font.py LOCK.mkv DOOM3.exe PICTURE.png : is the "gradient" at about 25:20 to 25:50 of LOCK's left side the table of drawn letters in Doom 3's program?
Set before the run. Place: calculated from the page's line, seconds = 2.64 + (5,836,800 - p - L) x 32.698 / 48,000. PASS: the 42,560 bytes of the table, reversed, fit the
sound best within 1 second of that place, at five times the best score anywhere else. Rivals: the bytes in the wrong direction; the table's 95 letters in shuffled order, which has the
same kind of bytes and the same row of 448 bytes; if the match came only from that rhythm, it would score as well."""
import sys; sys.path.insert(0, 'analysis/mnat-repo/files')
from common import *
import struct
x = sound(sys.argv[1])[:, 0].astype(float); d = np.frombuffer(open(sys.argv[2], "rb").read(), np.uint8)
SR, STEP, END = 48000, 32.698, 2.64
key = struct.pack("<2i", 0, 16) + struct.pack("<4i", -1, -1, -1, -1)
raw = d.tobytes(); p = -1; hits = []
while (p := raw.find(key, p + 1)) >= 0:
    if struct.unpack_from("<4i", raw, p + 448) == (8, 10, 5, 21): hits.append(p)
print("table of 95 letters x 112 numbers x 4 bytes found at byte", hits); p = hits[0]; L = 95 * 112 * 4
t = np.frombuffer(raw[p:p + L], "<i4").reshape(95, 112); print("strokes (points) and width of ! A a:", [(chr(32 + c), int(t[c, 0]), int(t[c, 1])) for c in (1, 33, 65)])
calc = END + (len(d) - p - L) * STEP / SR; print(f"calculated: {calc:.2f} s ({int(calc // 60)}:{calc % 60:05.2f}) to {calc + L * STEP / SR:.2f} s")
n = int(len(x) / STEP); g = np.interp((np.arange(n) + .5) * STEP, np.arange(len(x)), np.convolve(x, np.ones(33) / 33, "same"))
def fast(v, w=9):                                    # without slow changes, as on the page
    v = v.astype(float); return v - np.convolve(v, np.ones(w) / w, "same")
G = fast(g); rng = np.random.default_rng(1)
sh = d[p:p + L].reshape(95, 448)[rng.permutation(95)].ravel()
for name, b in (("table, reversed", d[p:p + L][::-1]), ("table, forwards", d[p:p + L]), ("letters shuffled, reversed", sh[::-1])):
    c = slide(fast(b)[8:-8], G); k = int(np.argmax(c)); o = c.copy(); o[max(0, k - 40):k + 40] = -1; far = c.copy(); far[max(0, k - 2000):k + 2000] = -1
    print(f"{name}: best {c[k]:.3f} at {(k - 8) * STEP / SR:.2f} s; best elsewhere {o.max():.3f}, more than 2,000 bytes away {far.max():.3f}")
# The drawing. Top: the bytes of the table as LOCK's sound gives them and as the file holds them, one letter to a row. Bottom: letters drawn from the file's table.
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
k0 = int(np.argmax(slide(fast(d[p:p + L][::-1])[8:-8], G))) - 8
def level(v): v = v - np.median(v); s = np.percentile(np.abs(v), 97); return np.clip(v / s, -1, 1)
A = level(fast(d[p:p + L][::-1].astype(float)))[::-1].reshape(95, 448); B = level(fast(g[k0:k0 + L]))[::-1].reshape(95, 448)
print(f"row by row, 448 bytes each: middle likeness {np.median([corr(a, b) for a, b in zip(A, B)]):.2f}")
plt.rcParams.update({"font.size": 25, "font.family": "DejaVu Sans", "text.color": "#eeeeec", "axes.titlecolor": "#eeeeec"}); fig = plt.figure(figsize=(10, 10.4), dpi=100, facecolor="#0c0c0c")
for i, (im, name) in enumerate(((B, "LOCK's sound"), (A, "Doom 3's program"))):
    a = fig.add_axes([.02 + .49 * i, .33, .47, .60]); a.imshow(im[:, :240], aspect="auto", cmap="gray", interpolation="nearest"); a.set_xticks([]); a.set_yticks([]); a.set_title(name, fontsize=27)
a = fig.add_axes([.02, .01, .96, .26]); off = 0
for ch in "ABCabc37&":
    r = t[ord(ch) - 32]; q = r[2:2 + 2 * r[0]].reshape(-1, 2); run = []
    for u, v in list(q) + [(-1, -1)]:
        if (u, v) == (-1, -1): run and a.plot(*np.array(run).T, color="#eeeeec", lw=4); run = []
        else: run.append((off + u, v))
    off += r[1] + 2
a.set_aspect("equal"); a.axis("off"); a.set_title("Letters drawn from the table in the file", fontsize=27); fig.savefig(sys.argv[3])
