"""Four drawings for the page on missing videos: a known picture, the same with 30 videos taken out, the gap-placing program on the same picture with 600 taken out, and the program on a season whose order was scrambled.
Run from the project folder: TIMES_TMP=/an/empty/folder nice python3 -B analysis/missing-page/draw.py
Every square is one video, 7 pixels wide. Pink marks a place left empty."""
import sys; sys.path.insert(0, "analysis/missing-page")
from controls import *
from PIL import ImageDraw, ImageFont
from matplotlib import font_manager
O, BG, PINK = "analysis/missing-page/", (12, 12, 12), (255, 0, 200); F = ImageFont.truetype(font_manager.findfont("Noto Sans"), 26)
def lay(colours, places, rows):
    a = np.full((rows * 100, 3), BG, np.uint8); a[:places[-1] + 1] = PINK; a[places] = np.clip(colours, 0, 255); return a.reshape(rows, 100, 3)
def sheet(name, panels):
    im = Image.new("RGB", (700, sum(52 + 7 * len(a) for _, a in panels) + 14 * (len(panels) - 1)), BG); d = ImageDraw.Draw(im); y = 0
    for t, a in panels: d.text((0, y + 34), t, font=F, fill="#f3f3f1", anchor="ls"); im.paste(Image.fromarray(a).resize((700, 7 * len(a)), 0), (0, y + 52)); y += 66 + 7 * len(a)
    im.save(O + name, optimize=True); print(name, im.size)
P = known(); n = len(P); every = np.arange(n)
TOP = 42   # rows shown of each pair, so that both fit on a screen
sheet("complete.png", (("Complete: 6,000 videos, 100 to a row", lay(P, every, 60)),))
keep = np.sort(np.random.default_rng(1).permutation(n)[30:]); sheet("worked.png", (("30 taken out, the rest closed up", lay(P[keep], np.arange(len(keep)), 60)[:TOP]), ("Room made at the 30 right places", lay(P[keep], keep, 60)[:TOP])))
keep = np.sort(np.random.default_rng(1).permutation(n)[:5400]); y = P[keep]; m = len(y); g = fit(y, 100, None, hidden(m)); print("estimated", g[-1], "true", keep[-1] - m + 1)
sheet("program.png", (("600 of the 6,000 taken out", lay(y, np.arange(m), 60)[:TOP]), (f"Room made by the program, with {g[-1]} gaps", lay(y, np.arange(m) + g, 60)[:TOP])))
y = pieces(season(17)[0], np.random.default_rng(1)); m = len(y); g = fit(y, 100, None, hidden(m)); print("scrambled, gaps", g[-1]); r = -(-(m + g[-1]) // 100)
sheet("scrambled.png", (("Season 17 scrambled: no picture", lay(y, np.arange(m), 54)[:TOP]), (f"After the program, with {g[-1]:,} gaps", lay(y, np.arange(m) + g, r)[:TOP])))
