"""The drawings on RAPID's page. Run from the project folder: python3 -B analysis/rapid-page/figures.py
Everything is drawn from viewer/composites/one-offs/rapid.rgb and the video. The first frame, a repeat of the second, is left out."""
import glob, subprocess, sys, numpy as np
sys.path.insert(0, "analysis/shorter-pages"); import kit
from kit import sheet, put, words, arrow, ORANGE, BLUE, GREEN, INK, DIM
kit.O = "analysis/rapid-page/"
g = np.fromfile("viewer/composites/one-offs/rapid.rgb", np.uint8).reshape(-1, 3).max(1); p = g[1:].reshape(500, 500)
f = glob.glob("one-offs/second-channel/*RAPID*.webm")[0]
a = np.frombuffer(subprocess.run(["nice", "ffmpeg", "-v", "error", "-threads", "1", "-i", f, "-fps_mode", "passthrough", "-frames:v", "42", "-f", "rawvideo", "-pix_fmt", "gray", "-"], capture_output=True).stdout, np.uint8).reshape(-1, 50, 50)
# 1. frames
im, d = sheet(760)
for i, k in enumerate((0, 1, 2, 35, 36, 41)):
    x, y = 25 + (i % 3) * 325, 60 + (i // 3) * 360; put(im, a[k], x, y, 300, 300); words(d, x, y - 14, f"Frame {k}", ORANGE if k < 2 else INK)
kit.save(im, "frames.png")
# 2. the picture with its parts
im, d = sheet(1000); put(im, p, 0, 0, 1000, 1000)
def box(x0, y0, x1, y1, n, tx, ty, c=ORANGE): d.rectangle([x0, y0, x1, y1], outline=c, width=5); d.ellipse([tx - 27, ty - 27, tx + 27, ty + 27], fill=c); d.text((tx, ty), str(n), font=kit.font(38), fill="#000000", anchor="mm")
box(2, 2, 154, 352, 1, 195, 40); box(2, 490, 154, 997, 1, 195, 530); box(156, 190, 440, 440, 2, 290, 480); box(205, 140, 765, 232, 3, 440, 110, BLUE); box(275, 340, 790, 440, 4, 820, 335, BLUE)
for q in ([(690, 232), (890, 3), (997, 3), (997, 232)], [(160, 815), (160, 760), (520, 388), (997, 388), (997, 997), (160, 997)]): d.line(q + [q[0]], fill=GREEN, width=5)
for x, y in ((650, 60), (610, 700)): d.ellipse([x - 27, y - 27, x + 27, y + 27], fill=GREEN); d.text((x, y), "5", font=kit.font(38), fill="#000000", anchor="mm")
kit.save(im, "parts.png")
# 3. the lean: rows 194 to 408, right of the bar, moved back by 1 pixel a row (as in rows of 499) and by 0.9765
im, d = sheet(1065); q = np.pad(p[194:409, 78:], ((0, 0), (0, 0)))
for n, (s, t) in enumerate(((1.0, "499 wide: 1 pixel a row"), (.9765, "Straightened: 0.9765 a row"))):
    o = np.zeros((215, 332)); y0 = 70 + n * 535
    for r in range(215):
        c = np.arange(332); k = np.round(c + 262 - s * r + 0).astype(int) - 78 + 0; u = (k >= 0) & (k < q.shape[1]); o[r, u] = q[r, k[u]]
    put(im, o, 0, y0, 996, 430); words(d, 10, y0 - 20, t)
    for x in (141, 325, 426, 857): d.line([x, y0, x, y0 + 450], fill=ORANGE, width=3)   # beside four lines of the lower drawing
kit.save(im, "lean.png")
# 4. the left edge, with and without the first frame
im, d = sheet(660)
for n, (s, t) in enumerate(((0, "All frames"), (1, "First frame left out"))):
    e = g[s:s + 250000].reshape(500, 500)[0:24, 0:20]; x = 20 + n * 500; put(im, e, x, 80, 460, 552); d.rectangle([x - 3, 77, x + 462, 634], outline=DIM, width=3); words(d, x, 55, t)
kit.save(im, "edge.png")
# 5. RAPID's part of the drawing analysis/overloaded-layers/layers.png, cut out
from PIL import Image
kit.save(Image.open("analysis/overloaded-layers/layers.png").convert("RGB").crop((0, 0, 1030, 372)).resize((1000, 361), Image.LANCZOS), "layers.png")
