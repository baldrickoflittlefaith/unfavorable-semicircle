"""python figure.py : marks.png, both rows beside the marks of PORT, RUN and NODE at one scale."""
from PIL import Image, ImageDraw, ImageFont
H, L = open("analysis/harvest-marks/marks.txt").read().split(); W = [l.rstrip("\n").split("\t") for l in open("analysis/harvest-marks/words.txt")]
K, U, X, N = 1000, 18, 50, 50; F = lambda s: ImageFont.truetype("/usr/share/fonts/noto/NotoSans-Regular.ttf", s); im = Image.new("RGB", (K, 4000), "#0c0c0c"); d = ImageDraw.Draw(im); y = 24
ink, soft, edge = "#f2f2f2", "#b8b8b8", "#5a5a5a"; YE = (150, 169, 26)
def text(s, size=34, col=ink):
    global y; d.text((X, y), s, font=F(size), fill=col); y += int(size * 1.42)
def strip(s, h=24, one=(255, 255, 255), gap=10):
    global y
    for i, c in enumerate(s): d.rectangle([X + i * U, y, X + i * U + U - 1, y + h - 1], fill={"0": (0, 0, 0), "1": one, "g": (110, 110, 110)}[c])
    d.rectangle([X - 1, y - 1, X + len(s) * U, y + h], outline=edge); y += h + gap
text("HARVEST, row 1: 700 marks"); 
for i in range(0, 700, N): strip(H[i:i + N])
y += 22; text("HARVEST, row 700 (yellow lightened)")
for i in range(0, 700, N): strip(L[i:i + N], one=YE)
y += 22; text("Row 700 is row 1 turned around, colors swapped"); text("Row 1, first 50 marks", 28, soft); strip(H[:50]); text("Row 700, last 50 marks", 28, soft); strip(L[-50:], one=YE); text("The same 50, backward and swapped", 28, soft); strip("".join("10"[int(c)] for c in L[-50:][::-1]))
y += 22; text("Known writing: 8 marks a letter, gray between")
for n, s in W:
    n = {"NODE help": "NODE, row 1", "NODE song": "NODE, row 4"}.get(n, n + ", row 1"); g = s.split("g"); text(n, 28, soft)
    for i in range(0, len(g), 5):
        p = g[i:i + 5]; strip("g".join(p), gap=2)
        for j, b in enumerate(p): c = chr(int(b, 2)); c = "space" if c == " " else c; f = F(30 if len(c) == 1 else 24); d.text((X + (j * 9 + 4) * U - d.textlength(c, font=f) / 2, y), c, font=f, fill=ink)
        y += 48
im.crop((0, 0, K, y + 10)).save("analysis/harvest-marks/marks.png")
