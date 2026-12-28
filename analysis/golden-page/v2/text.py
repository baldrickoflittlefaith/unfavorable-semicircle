"""The line of tiny text in GOLDEN, from the words of the wiki page and the video alone. Uses the frame colours that picture.py saved.
   python3 -B analysis/golden-page/v2/text.py WORKFOLDER VERDANA.TTF      (numpy, Pillow)
The phrase is drawn at 4 pixels, each letter's width rounded to whole pixels, every touched pixel (over 2 of 255) is letter; the outline is what is black beside a letter pixel, above, below, left or right. Likeness: correlation with the averages of the rows taken off."""
import glob, sys, numpy as np
from PIL import Image, ImageDraw, ImageFont
G = np.load(glob.glob(sys.argv[1] + "/*GOLDEN*.npy")[0]).reshape(769, 769, 3); P = 51
hi, lo = G.max(2), G.min(2); v = np.where(hi < 16, 0., np.where(hi - lo < 16, 1., np.nan))[361:370, 388:769]          # 1 = grey mark, 0 = black, else unknown
M = np.array([[np.nanmean(v[r, c::P]) if np.isfinite(v[r, c::P]).any() else 0 for c in range(P)] for r in range(9)])
print("share of marks by row 361 to 369:", M.mean(1).round(2).tolist()); print("one round of 51 columns, averaged over the 7.5 rounds, rows 361 to 369:"); [print("  " + "".join("#" if q > .5 else "." for q in r)) for r in M]
def rounded(t, path, size=4):
    f = ImageFont.truetype(path, size, layout_engine=ImageFont.Layout.BASIC); F = ImageFont.truetype(path, 1000, layout_engine=ImageFont.Layout.BASIC); w = 0; a = np.zeros((20, 200), bool)
    for c in t:
        im = Image.new("L", (24, 20)); ImageDraw.Draw(im).text((8, 6), c, 255, font=f); b = np.asarray(im) > 2; a[:, w:w + 24] |= b; w += int(np.floor(F.getlength(c) * size / 1000 + .5))
    return a, w
def unit(m): m = m - m.mean(1, keepdims=True); return m / (np.sqrt((m * m).sum()) + 1e-9)
def like(t, path, size=4):
    a, w = rounded(t, path, size)
    if w != P: return None
    r = np.zeros((20, P), bool)
    for x in range(200): r[:, (x - 8) % P] |= a[:, x]
    q = np.vstack([r[-1:] & False, r, r[-1:] & False]); o = (q[:-2] | q[2:] | np.roll(r, 1, 1) | np.roll(r, -1, 1)) & ~r; T = unit(M)
    return max((float((unit(np.roll(o, s, 1)[y:y + 9].astype(float)) * T).sum()), y, s) for y in range(0, 11) for s in range(P))
V = sys.argv[2]; S = "THERE IS ALWAYS MORE"; print("width of the phrase in Verdana, 4 pixels:", rounded(S, V)[1]); print("phrase:", like(S, V))
words = {}; [words.setdefault(len(w), []).append(w) for w in open("analysis/golden-line/words.txt").read().upper().split() if w.isalpha()]
rng = np.random.default_rng(3); R = []; tries = 0
while len(R) < 1000: tries += 1; t = " ".join(rng.choice(words[n]) for n in (5, 2, 6, 4)); q = like(t, V); R += [(q[0], t)] if q and t != S else []
R.sort(reverse=True); print("1,000 other phrases with the same word lengths and width:", [(round(a, 3), t) for a, t in R[:3]], "| middle %.3f" % np.median([a for a, _ in R]))
print("one word exchanged:", {t: round(like(t, V)[0], 3) for t in ("THREE IS ALWAYS MORE", "THEME IS ALWAYS MORE", "THERE IS ALWAYS NONE") if like(t, V)}); print("in DejaVu Sans:", [(n, like(S, f"/usr/share/fonts/TTF/{n}.ttf")) for n in ("DejaVuSans", "DejaVuSans-Bold")])
