"""Shows how nine videos (season 25) make a picture: a frame of each, in upload order, then their colours laid out three to a row.
Run from the project folder: nice python3 -I analysis/original-series-bands/nine.py   (needs the clips, see tools/unpack_clips.sh, and ffmpeg)"""
import csv, io, pathlib, subprocess
from PIL import Image, ImageDraw, ImageFont
with open("analysis/videos.csv", encoding="utf-8") as f:
    rows = [r for r in csv.DictReader(f) if r["series"] == "unnamed" and r["season"] == "25"]
with open("sources/web-finds/google-sheets/nonbrill_database_2016-02-23.tsv", encoding="utf-8") as f:
    up = {r["youtube_id"]: r["upload_time_as_listed"] for r in csv.DictReader(f, delimiter="\t")}
rows.sort(key=lambda r: up[r["youtube_id"]])
font = lambda n: ImageFont.truetype("/usr/share/fonts/noto/NotoSans-Regular.ttf", n)
ink, bg, F, GAP, C = "#f3f3f1", "#0c0c0c", 100, 12, 110
W = 9 * F + 8 * GAP
out = Image.new("RGB", (W, F + 60 + 40 + 3 * C), bg)
d = ImageDraw.Draw(out)
left = (W - 3 * C) // 2
for i, r in enumerate(rows):
    clip = next(p for p in pathlib.Path("archive-org/first-channel-clips/original").glob(f"*{r['youtube_id']}*") if p.suffix == ".mp4")
    png = subprocess.run(["ffmpeg", "-v", "error", "-ss", "0.5", "-i", clip, "-frames:v", "1", "-f", "image2pipe", "-c:v", "png", "-"], capture_output=True, check=True).stdout
    x = i * (F + GAP)
    out.paste(Image.open(io.BytesIO(png)).convert("RGB").resize((F, F), Image.NEAREST), (x, 0))
    d.text((x + F / 2, F + 26), f"“{r['char']}”", fill=ink, font=font(32), anchor="mm")
    cx, cy = left + i % 3 * C, F + 100 + i // 3 * C
    rgb = tuple(int(r[k]) for k in "rgb")
    d.rectangle((cx, cy, cx + C - 1, cy + C - 1), fill=rgb)
    d.text((cx + C / 2, cy + C / 2), str(i + 1), fill="#0c0c0c" if sum(rgb) > 330 else ink, font=font(32), anchor="mm")
d.polygon([(W / 2 - 14, F + 62), (W / 2 + 14, F + 62), (W / 2, F + 84)], fill="#a5a5a2")
out.save("analysis/original-series-bands/nine.png")
print(*(f"{i + 1} {r['title']} {r['char']} {up[r['youtube_id']]}" for i, r in enumerate(rows)), sep="\n")
