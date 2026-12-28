"""python3 -B figures.py FORM2.npy TMP     -> landscape.png, round.png.  Nothing drawn in: means of pictures, one sample of each block, contrast stretched."""
import sys, re, numpy as np
from means import x, white, r; from PIL import Image, ImageDraw, ImageFont
F = ImageFont.load_default(15); g = lambda P, z, lo=2, hi=98: np.kron(np.clip((P - np.percentile(P, lo)) / (np.percentile(P, hi) - np.percentile(P, lo)) * 255, 0, 255), np.ones(z)).astype(np.uint8)
def sheet(items, cols, fn, gap=26):
    h, w = items[0][1].shape; R = -(-len(items) // cols); im = Image.new("L", (cols * (w + 8) + 8, R * (h + gap) + 8), 255); d = ImageDraw.Draw(im)
    for i, (t, p) in enumerate(items): q, c = divmod(i, cols); d.text((8 + c * (w + 8), 5 + q * (h + gap)), t, fill=0, font=F); im.paste(Image.fromarray(p), (8 + c * (w + 8), gap - 2 + q * (h + gap)))
    im.save(fn)
e = 35977216 - 1328; Q = white(e - 46 * 131072, e).reshape(46, 64, 128, 16); D = white(int(880.51 * 44100) // 16 * 16, int(880.51 * 44100) // 16 * 16 + 5 * 131072).reshape(5, 64, 128, 16).mean(0)
P = lambda a, j: g(a[:, :, j], (5, 5))
sheet([("Mean of 46 pictures of the third set, sample 4 of each block", P(Q.mean(0), 3)), ("The same, sample 10 of each block", P(Q.mean(0), 9)), ("Mean of the 23 odd pictures only, sample 4", P(Q[::2].mean(0), 3)), ("Mean of the 23 even pictures only, sample 4", P(Q[1::2].mean(0), 3))], 2, "landscape.png")
print("landscape, sample 4 of each block: odd pictures against even %.3f, even slid by 8 rows %.3f, one picture against the next %.3f" % (r(Q[::2, :, :, 3].mean(0), Q[1::2, :, :, 3].mean(0)), r(Q[::2, :, :, 3].mean(0), np.roll(Q[1::2, :, :, 3].mean(0), 8, 0)), r(Q[10, :, :, 3], Q[11, :, :, 3])))
sheet([("Fourth set, mean of 5 pictures, sample 3", P(D, 2)), ("The same, sample 5", P(D, 4))], 2, "fourth.png")
B = np.asarray(x[27759405 - 512 - 46 * 131072:27759405 - 512], float).reshape(46, 128, 128, 8).mean(3)       # turned by half a row, so that the round thing is whole
sheet([("picture %d" % (k + 1), g(B[k], (2, 2))) for k in (1, 4, 6, 8, 11, 15, 19, 23, 27, 31, 36, 41)], 6, "round.png")
c = [tuple(map(int, m)) for m in re.findall(r"frame +(\d+): centre column +(-?\d+) row +(-?\d+)", open("rings.txt").read())]; print("centre, column taken round the edge into -64..63: ", [(i, (a + 64) % 128 - 64, b) for i, a, b in c if i > 4]); z = np.array([(i, (a + 64) % 128 - 64, b) for i, a, b in c if i > 4]); print("pictures 5-46: row median %.0f, middle half %.0f to %.0f; column: pictures 5-27 median %.0f, 28-46 median %.0f" % (np.median(z[:, 2]), *np.percentile(z[:, 2], (25, 75)), np.median(z[z[:, 0] < 28, 1]), np.median(z[z[:, 0] >= 28, 1])))
