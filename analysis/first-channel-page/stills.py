"""One real frame of each main kind of video on the first channel: stills.png. From the project folder:
nice python3 -B analysis/first-channel-page/stills.py
Each frame is cut to a square from its middle and enlarged without smoothing; colours are unchanged."""
import glob, io, subprocess, sys; sys.path[:0] = ["analysis/shorter-pages"]
from PIL import Image
from kit import sheet, font, INK, DIM
F = "one-offs/first-channel/"; C = "archive-org/first-channel-clips/"
find = lambda pattern: sorted(glob.glob(pattern))[0]
KINDS = [("original series", "one dot", find(C + "original/**/*565612-*") if glob.glob(C + "original/**/*565612-*") else find(C + "original/*565612*"), 1), ("BRILL", "up to ten dots", find(C + "brill/*BRILL 28550-*"), 1), ("LOCK", "one plain frame", find(F + "*♐LOCK*"), 600), ("OR", "a still picture", find(F + "OR_*"), 1), ("DELOCK", "a moving grid", find(F + "*DELOCK*"), 60), ("PER", "a loop", find(F + "*PER*"), 1)]
im, d = sheet(860); W = 316
for i, (name, note, path, t) in enumerate(KINDS):
    png = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t), "-i", path, "-frames:v", "1", "-f", "image2pipe", "-c:v", "png", "-"], capture_output=True, check=True).stdout
    f = Image.open(io.BytesIO(png)).convert("RGB"); print(name, path.rsplit("/")[-1], f.size, "at", t, "s"); s = min(f.size); a, b = (f.width - s) // 2, (f.height - s) // 2
    x, y = 14 + i % 3 * (W + 12), 12 + i // 3 * 428
    im.paste(f.crop((a, b, a + s, b + s)).resize((W, W), Image.NEAREST), (x, y)); d.rectangle([x, y, x + W - 1, y + W - 1], outline="#55555a")
    d.text((x, y + W + 38), name, font=font(36), fill=INK, anchor="ls"); d.text((x, y + W + 78), note, font=font(34), fill=DIM, anchor="ls")
im.save("analysis/first-channel-page/stills.png", optimize=True)
