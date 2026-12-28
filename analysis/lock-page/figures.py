"""The four drawings made for the page on LOCK: 1,000 pixels wide, dark, with letters that can be read on a phone. The programs are only read, never run, and are not kept in the project.
  nice python3 -B analysis/lock-page/figures.py LOCK.f32 DOOM3.exe HEARTHSTONE.ico BUILD8416 BUILD9166 BUILD9554
The reading of the icons with Doom 3's program subtracted, and the places of the pieces, are those of analysis/lock-ico/figure.py and online.py."""
import sys; A = sys.argv[:]; sys.path[:0] = ["analysis/lock-ico", "analysis/shorter-pages"]; sys.argv = [A[0], A[1]]
import online; from pe_icons import icons; from measure import *; from kit import sheet, put, words, BG, INK, DIM, ORANGE, BLUE, GREEN
OUT = "analysis/lock-page/"; save = lambda im, n: (im.save(OUT + n, optimize=True), print(n, im.size)); PINK = "#d98cc0"
S = Sound(A[1]); b = np.fromfile(A[2], "u1").astype(float); C = np.r_[0, np.cumsum(b[::-1] - b.mean())]; J = np.arange(len(C)); R = {n: im for n, _, _, im, *_ in read_ico(A[3])}
def colours(q): c = (q[..., 1:] - q[..., :1])[:, ::-1]; lo, hi = np.percentile(c, (4, 96)); return ((c - lo) / (hi - lo)).clip(0, 1) * 255
def read(n):          # as in analysis/lock-ico/figure.py
    m = n * n * 4; Z = np.stack([np.diff(np.interp((S.at[n] + 16 * k + 32 * np.arange(m + 1) - 126750) / 32.69781, J, C)) for k in range(-16, 17)] + [np.ones(m)], 1); y = S.bytes(n, 0); w = np.linalg.lstsq(Z, y, rcond=1e-8)[0]; return colours((y - Z @ w).reshape(n, n, 4))
# --- the icon in colour
im, d = sheet(550); real = Image.open(PICTURE).convert("RGB").resize((490, 490), 1)
words(d, 5, 40, "Read from LOCK's sound"); words(d, 505, 40, "The game's icon"); put(im, colours(S.bytes(256, 0).reshape(256, 256, 4)), 5, 56, 490, 490); put(im, np.asarray(real), 505, 56, 490, 490); save(im, "icon-colour.png")
# --- icons from the sound and from the program, and the places of the pieces in three builds
im, d = sheet(1290); X = (110, 410, 710)
for x, n in zip(X, (192, 48, 16)):
    words(d, x, 40, f"{n} pixels"); put(im, read(n), x, 56, 280, 280); put(im, np.asarray(Image.alpha_composite(Image.new("RGBA", (n, n), (12, 12, 12, 255)), Image.fromarray(R[n])))[..., :3], x, 350, 280, 280)
for t, y in (("LOCK", 196), ("program", 490)):
    q = Image.new("RGB", (280, 60), BG); from PIL import ImageDraw; words(ImageDraw.Draw(q), 140, 30, t, INK, 36, "mm"); im.paste(q.rotate(90, expand=True), (30, y - 140))
words(d, 5, 690, "Distance from the calculated place, in bytes"); x0, x1, y0, y1 = 130, 985, 865, 1185; px = lambda m: x0 + m / 27.5 * (x1 - x0); py = lambda v: (y0 + y1) / 2 - v / 420 * (y1 - y0) / 2
for i, (f, c, l) in enumerate(zip(A[4:], (ORANGE, BLUE, PINK), ("April, build 8416", "May and June, builds 8834 and 9166", "July, build 9554"))):
    x, y = ((5, 735), (5, 785), (505, 735))[i]; d.ellipse([x + 4, y - 24, x + 24, y - 4], fill=c); words(d, x + 36, y, l, c, 34)
for v in (-400, 0, 400): d.line([x0, py(v), x1, py(v)], fill="#3a3a3a", width=2); words(d, x0 - 14, py(v), str(v), DIM, 34, "rm")
for m in (0, 5, 10, 15, 20, 25): words(d, px(m), y1 + 32, str(m), DIM, 34, "mm")
words(d, (x0 + x1) // 2, 1264, "Minutes into LOCK", DIM, 34, "mm")
for f, c in ((A[4], ORANGE), (A[6], PINK), (A[5], BLUE)):
    r = open(f, "rb").read(); o = next(o for o, z in icons(r)[1].values() if z == 270376) + 40 + 262144
    for _, k, _, p in online.run(np.frombuffer(r, "u1"), o, f.split("/")[-1]): u, v = px(p * 32 / 48000 / 60), py(k); d.ellipse([u - 4, v - 4, u + 4, v + 4], fill=c)
save(im.crop((0, 0, 1000, 640)), "hearthstone-icons.png"); save(im.crop((0, 645, 1000, 1290)), "hearthstone-places.png")
# --- which part of each program is heard when. Times: Hearthstone (11,236,451 - byte) / 1,500; Doom 3 2.64 + (5,836,800 - byte) x 32.698 / 48,000
im, d = sheet(660); t = lambda s: 10 + s / 1644.74 * 980; H = lambda b: (11236451 - b) / 1500; D3 = lambda b: 2.64 + (5836800 - b) * 32.698 / 48000; END = 1644.74
def bar(y, parts):
    for a, z, c, l in parts: d.rectangle([t(a), y, t(z) - 3, y + 76], fill=c); l and words(d, (t(a) + t(z)) / 2, y + 38, l, "#0c0c0c", 34, "mm") if 0 else (l and d.text(((t(a) + t(z)) / 2, y + 38), l, font=__import__("kit").font(34), fill="#0c0c0c", anchor="mm"))
words(d, 10, 42, "Left: Hearthstone.exe, from its end backward"); bar(58, ((0, H(10679296), ORANGE, "pictures"), (H(10679296), H(8799232), BLUE, "tables and data"), (H(8799232), END, GREEN, "")))
words(d, 10, 196, "Left: DOOM3.exe, from its end backward"); bar(212, ((D3(5836800), D3(5698478), "#4a4a4a", ""), (D3(5698478), D3(5468160), "#9b9b98", ""), (D3(5468160), D3(5001216), ORANGE, "pictures"), (D3(5001216), D3(3452928), BLUE, "tables and data"), (D3(3452928), END, GREEN, "")))
d.text(((t(2.64) + t(96.87)) / 2, 250), "0", font=__import__("kit").font(34), fill=INK, anchor="mm")
words(d, 10, 350, "Right: a file not identified"); bar(366, ((0, END, PINK, "repeated blocks"),))
for m in (0, 5, 10, 15, 20, 25): d.line([t(m * 60), 452, t(m * 60), 466], fill=DIM, width=3); words(d, t(m * 60) + (12 if not m else 0), 490, str(m) if m < 25 else "25 min", DIM, 34, "mm")
for x, c, l in ((10, "#4a4a4a", "only zeros: silent"), (400, "#9b9b98", "address table"), (720, GREEN, "code")): d.rectangle([x, 550, x + 34, 584], fill=c); words(d, x + 48, 580, l, INK, 34)
words(d, 10, 640, "The voice says L, O, C, K on both sides at 0:27", DIM, 34); save(im, "layers.png")
for n, p in (("Hearthstone", (10679296, 8799232)),): print(n, [round(H(q), 1) for q in p])
print("DOOM3", [round(D3(q), 1) for q in (5836800, 5698478, 5468160, 5001216, 3452928)])
