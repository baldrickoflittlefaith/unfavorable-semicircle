"""L6: are the dots in the small pictures of lost videos (Reddit, 25 February 2016) those of the frames of the same number in BRILL 49999?
PYTHON -B analysis/lost-frames/thumbs.py > analysis/lost-frames/thumbs.txt   Its work picture is labelled by figure.py."""
from lib import *
from PIL import Image, ImageDraw
G = "sources/web-finds/imgur/"
T = [(40210, "N2AraFz.png", 179), (40182, "N2AraFz.png", 527), (40208, "N2AraFz.png", 875), (40183, "Rlmh9gG.png", 189), (40181, "Rlmh9gG.png", 537)]
def cells(a, x0, yc, s, h):
    """means of the middle of each square; squares outside the visible height are left out"""
    g, ok = np.zeros((50, 50), np.float32), np.zeros((50, 50), bool)
    for r in range(50):
        for c in range(50):
            y, x = yc + (r - 24.5) * s, x0 + (c + .5) * s; e = s * .25
            if yc - h / 2 + s / 2 < y < yc + h / 2 - s / 2: g[r, c] = a[int(round(y - e)):int(round(y + e)) + 1, int(round(x - e)):int(round(x + e)) + 1].mean(); ok[r, c] = True
    return g, ok
f = glob.glob("one-offs/second-channel/*BRILL 49999-D9X9*.webm")[0]
v = np.concatenate(list(pieces(f))); num = np.array([int(38 * k / 30 + .35) for k in range(len(v))]); y = grey(v); d = np.clip(y - np.median(y, (1, 2), keepdims=True), -60, 60)
def rank(name, g, ok, D, N, n):
    m = ok.ravel(); a = np.clip(g - np.median(g[ok]), -60, 60).ravel()[m]; a = a - a.mean(); b = D.reshape(len(D), -1)[:, m]; b = b - b.mean(1, keepdims=True); s = b @ a / (np.linalg.norm(b, axis=1) * np.linalg.norm(a) + 1e-6)
    i = np.nonzero(N == n)[0]; o = np.argsort(-s)
    print(f"{name}: " + (f"likeness with its own number {s[i[0]]:.3f}, rank {int((s > s[i[0]]).sum()) + 1} of {len(s)}" if len(i) else "its number is not shown") + f"; best {N[o[0]]} {s[o[0]]:.3f}, second {N[o[1]]} {s[o[1]]:.3f}; the picture is matched on {m.sum()} squares"); return i
tiles = []
for n, p, yc in T:
    a = np.asarray(Image.open(G + p).convert("L")).astype(np.float32); g, ok = cells(a, 128, yc, 7.68, 284); ok[:, 47:] = False; ok[25:, 37:] = False; g[~ok] = 0
    i = rank(f"BRILL {n}, small picture", g, ok, d, num, n); tiles.append((n, g, y[i[0]] if len(i) else None, ok))
im = [x for x in pieces("sources/web-finds/youtube-reuploads/nTceMc5r1Jw.mkv", 2, 1, fmt="gray") ] if 0 else None
p = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", "2", "-i", "sources/web-finds/youtube-reuploads/nTceMc5r1Jw.mkv", "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "gray", "-"], stdin=subprocess.DEVNULL, capture_output=True).stdout
g, ok = cells(np.frombuffer(p, np.uint8).reshape(720, 1280).astype(np.float32), 160, 360, 19.2, 720); ok[:, 47:] = False; g[~ok] = 0; rank("BRILL 37067, somebody's copy", g, ok, d, num, 37067); tiles.append((37067, g, None, ok))
for b, n in ((4, 40183), (3, 37067)):
    for t, F in (("WebM", glob.glob(f"brine/BRINE {b}-*.webm")[0]), ("MP4", glob.glob(f"archive-org/unfavorable-semicircle-archive/extracted-brine-mp4/*BRINE {b}.mp4")[0])):
        w = grey(np.concatenate(list(pieces(F)))); w = np.clip(w - np.median(w, (1, 2), keepdims=True), -60, 60); g, ok = [(q[1], q[3]) for q in tiles if q[0] == n][0]
        rank(f"BRILL {n} against BRINE {b} {t}", g, ok, w, 10000 * b + np.floor(1.85 * np.arange(len(w))).astype(int), n)
z = 5; H = Image.new("RGB", (6 * (50 * z + 14) + 14, 2 * (50 * z + 14) + 14), (60, 60, 70))
for j, (n, g, own, ok) in enumerate(tiles):
    for r, q in enumerate((g, own)):
        if q is None: continue
        o = np.clip(q * 1.2 + 10, 0, 255).astype(np.uint8); o = np.stack([o] * 3, -1)
        if r == 0: o[~ok] = (40, 50, 90)
        H.paste(Image.fromarray(o).resize((50 * z, 50 * z), 0), (14 + j * (50 * z + 14), 14 + r * (50 * z + 14)))
H.save(WORK + "thumbs.png")
