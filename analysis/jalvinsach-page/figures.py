"""The drawings for JALVINSACH's page.   PYTHON -B analysis/jalvinsach-page/figures.py   (numpy, matplotlib, Pillow, ffmpeg)
moved-rows.png, first-rows.png, with-574016.png, sound-plan.png, sound-tones.png"""
import sys, re, subprocess; sys.path.insert(0, "analysis/jalvinsach-whole")
import numpy as np, matplotlib, os; from PIL import Image, ImageDraw, ImageFont
from common import J, H
P = "analysis/jalvinsach-page/"; BG = (12, 12, 12); INK = (235, 235, 235); DIM = (150, 150, 150); OR, BL, GR = (230, 110, 35), (60, 145, 240), (20, 165, 135)
F = lambda n: ImageFont.truetype(os.path.join(matplotlib.get_data_path(), "fonts/ttf/DejaVuSans.ttf"), n); B, S = F(35), F(34)
def big(a, x, y): return Image.fromarray(np.asarray(a).astype(np.uint8)).resize((a.shape[1] * x, a.shape[0] * y), 0)
def new(h): im = Image.new("RGB", (1000, h), BG); return im, ImageDraw.Draw(im)
t = open("analysis/jalvinsach-whole/put_back2.txt").read(); s = np.array(eval(re.search(r"shifts of rows 2 to 250: (\[.*?\])", t)[1]))
bright = np.clip(J * 2, 0, 255); T = np.tile(H, 4)
# 1 moved rows
im, d = new(1290); y = 8
d.text((20, y), "HARVEST, marks 201 to 300", font=B, fill=INK); im.paste(big(np.repeat(H[200:300][None, :, None] * 255, 3, 2), 9, 40), (50, y + 50)); y += 108
for name, k in (("JALVINSACH, rows 2 to 29 as they stand", 0), ("The same rows, each moved back", 1)):
    d.text((20, y), name, font=B, fill=INK); a = np.stack([np.roll(bright[r], -k * s[r - 1], 0)[200:300] for r in range(1, 29)]); a = np.where(a.max(2, keepdims=True) < 30, 26, a)
    im.paste(big(a, 9, 9), (50, y + 50)); y += 50 + 252 + 18
d.text((20, y), "How far each row was moved, in pixels", font=B, fill=INK); y += 62; z = y + 130; X = lambda r: 110 + int((r - 2) * 3.45)
for v in (-25, 0, 25): d.line((110, z - v * 5, 972, z - v * 5), fill=(70, 70, 70)); d.text((98, z - v * 5), f"{v:+d}".replace("-", "−") if v else "0", font=S, fill=DIM, anchor="rm")
for r in range(2, 251): d.line((X(r), z, X(r), z - s[r - 2] * 5), fill=BL if r < 45 else OR, width=3)
d.text((110, z + 142), "rows 2 to 44: read", font=S, fill=BL); d.text((972, z + 142), "rows 45 to 250: estimated", font=S, fill=OR, anchor="ra")
im = im.crop((0, 0, 1000, z + 200)); im.save(P + "moved-rows.png")
# 2 first rows
im, d = new(560); y = 8; f = bright.reshape(-1, 3); bright[0] = J[0]      # row 1 is bright enough
for name, a in (("As posted, rows 1 to 36", bright[:36]), ("Without the first 900 pixels", f[900:36900].reshape(36, 1000, 3))):
    d.text((10, y), name, font=B, fill=INK); im.paste(big(a, 1, 6), (0, y + 50)); y += 50 + 216 + 14
im.save(P + "first-rows.png")
# 3 574016
q = np.fromfile("viewer/composites/one-offs/574016.rgb", np.uint8).reshape(-1, 3); keep = np.ones(900, bool); keep[15::7] = False; w = np.zeros((900, 3), int) + 12; w[keep] = q[:keep.sum()]
print("574016:", len(q), "frames, kept places", keep.sum(), "; average difference %.2f" % np.abs(q[:keep.sum()].astype(int) - J[0, :900][keep]).mean())
im, d = new(560); y = 8
for a in (0, 200): 
    d.text((20, y), f"Pixels {a + 1} to {a + 200}: 574016, then JALVINSACH", font=S, fill=INK); im.paste(big(w[a:a + 200][None], 5, 95), (0, y + 50)); im.paste(big(J[0, a:a + 200][None], 5, 95), (0, y + 155)); y += 275
im.save(P + "with-574016.png")
# 4 plan and wave
def load(n, r): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", "analysis/jalvinsach-layers/" + n, "-ac", "1", "-ar", str(r), "-f", "f32le", "-"], capture_output=True).stdout, np.float32)
K = 933.5705401; im, d = new(1200); d.text((20, 8), "What plays when", font=B, fill=INK); X = lambda sec: 60 + sec / 8333.36 * 900
def bar(y, a, b, c, txt): d.rectangle((X(a), y, max(X(b), X(a) + 8), y + 46), fill=c); d.text(((X(a) + X(b)) / 2, y + 23), txt, font=S, fill=BG, anchor="mm")
d.text((60, 60), "Handshake, at both ends", font=S, fill=GR); bar(106, 930 / K, 23789 / K, GR, ""); bar(106, 7748959 / K, 7772512 / K, GR, "")
d.text((60, 160), "Sound A, started three times", font=S, fill=OR)
for a, b, c in ((84270, 3293715, "1"), (3454011, 6663459, "2"), (6865974, 7599723, "3")): bar(206, a / K, b / K, OR, c)
d.text((60, 260), "Sound B, once", font=S, fill=BL); bar(306, 930 / K, 7776952 / K, BL, "")
for m in (0, 60, 120): d.line((X(m * 60), 362, X(m * 60), 374), fill=DIM); d.text((X(m * 60), 376), ("0:00", "1:00", "2:00")[m // 60] + (" h" if m == 0 else ""), font=S, fill=DIM, anchor="ma")
d.text((20, 440), "0.1 seconds of the wave, from 10:01", font=B, fill=INK); y = 500
for name, c, n in (("Sound A", OR, "sound-A-separated-10m00.mp3"), ("Sound B", BL, "sound-B-separated-10m00.mp3"), ("Their sum in the video: three heights", INK, "as-in-the-video-10m00.mp3")):
    v = load(n, 44100); m = np.quantile(abs(v), .99); v = v[44100:48510] / m; d.text((60, y), name, font=S, fill=c); h = 70; mid = y + 60 + h
    d.line((60, mid, 960, mid), fill=(70, 70, 70)); d.line([(60 + i * 900 / 4410, mid - u * h) for i, u in enumerate(v)], fill=c, width=4); y += 225
im.save(P + "sound-plan.png")
# 5 tones: the two panels of analysis/jalvinsach-layers/parts.png, with larger letters (the separated sounds themselves are not kept in the project)
im, d = new(1010); y = 8; q = Image.open("analysis/jalvinsach-layers/parts.png").convert("RGB")
for name, box, L, ks in (("Sound A at its original speed", (111, 657, 1047, 842), 66.9, (0, 20, 40, 60)), ("Sound B at its original speed", (111, 915, 1048, 1101), 162, (0, 50, 100, 150))):
    d.text((20, y), name, font=B, fill=INK); im.paste(q.crop(box).resize((840, 340), 1), (130, y + 52))
    for h_ in (0, 1000, 2000, 3000): d.text((120, y + 52 + 340 * (1 - h_ / 3500)), str(h_) if h_ else "0 Hz", font=S, fill=DIM, anchor="rm")
    for k in ks: d.text((130 + 840 * k / L, y + 398), str(k) + (" s" if k == 0 else ""), font=S, fill=DIM, anchor="ma" if k else "la")
    y += 500
im.save(P + "sound-tones.png")
