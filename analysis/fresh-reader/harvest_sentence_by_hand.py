"""The line of small letters in HARVEST: the page's sentence against ten sentences of the same
length written by the reader, with an own way of drawing.
python -B analysis/fresh-reader/harvest_sentence_by_hand.py HARVEST.npy FONT..."""
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
SAY = "Art is a diverse range of human activities in creating visual, auditory or performing artifacts – artworks, expressing the author's"
OWN = ["The river was high in the spring and the old bridge had been closed to carts, so the farmers took the longer road across the hills today",
 "Every winter the harbour freezes for some weeks and the ferries stop; mail and bread then travel over the ice on small wooden sleds again",
 "A good map shows not only the roads and towns but also the slope of the land, the kind of soil and the depth of water along the coastline",
 "She opened the letter slowly, read the first two lines twice, and put it back in the drawer without telling anyone what it had said to her",
 "Copper conducts heat better than iron does, which is why cooks who can afford it prefer copper pans for sauces, sugar and other fine work",
 "Music is an arrangement of sounds in time through melody, harmony, rhythm and timbre, and it is found in all known human societies so far",
 "In summer the museum stays open until nine, and visitors may walk through the garden, the library and both of the upper galleries at will",
 "Science is a systematic endeavour that builds and organises knowledge in the form of testable explanations and predictions about our world",
 "When the engine had cooled down the mechanic removed four bolts, lifted the cover and found a broken spring lying underneath the main belt",
 "History is the study of the past, in particular of how people lived, traded, fought and governed themselves before the present day arrived"]
N = len(SAY)
OWN = [s[:N].rstrip() + '.' * (N - len(s[:N].rstrip())) for s in OWN]
assert all(len(s) == N for s in OWN)
h = np.load(sys.argv[1]).max(2)
lit = (h[288:300, 378:700] > 25).astype(float)     # rows 289 to 300, columns 379 to 700, counted from 1
print('characters', N, '| lit pixels', int(lit.sum()), '| rows with letters', 289 + np.flatnonzero(lit.sum(1) > 10))
print('columns of the line without a lit pixel, counted from 1:', 379 + np.flatnonzero(lit[2:9].sum(0) == 0))

def drawn(text, font, thr, high, wide):
    f = ImageFont.truetype(font, 64); w = int(f.getlength(text)); im = Image.new('L', (w, 100), 0)
    ImageDraw.Draw(im).text((0, 10), text, 255, f)
    top, low = f.getbbox('d')[1] + 10, f.getbbox('p')[3] + 10          # from the top of d to the foot of p
    a = np.asarray(im.crop((0, top, w, low)).resize((wide, high), Image.BOX)) / 255. > thr
    p = np.pad(a, 2); near = np.zeros_like(p)
    for ax, k in ((0, 1), (0, -1), (1, 1), (1, -1)): near |= np.roll(p, k, ax)
    return (near & ~p).astype(float)
def r(a, b):
    a = a - a.mean(1, keepdims=True); b = b - b.mean(1, keepdims=True)
    return (a * b).sum() / (np.sqrt((a * a).sum() * (b * b).sum()) + 1e-9)
def best(text):
    out = (-1,)
    for font in sys.argv[2:]:
        for thr in (.25, .4, .55):
            for high in (5, 6, 7):
                for wide in range(318, 325):
                    im = drawn(text, font, thr, high, wide)
                    for dy in range(-1, 5):
                        for dx in range(-3, 4):
                            c = np.zeros((lit.shape[0] + 16, 360)); c[8 + dy:][:im.shape[0], 10 + dx - 2:][:, :im.shape[1]] = im
                            q = r(c[8:-8, 10:10 + 322], lit); out = max(out, (q, font.split('/')[-1], thr, high, wide, dy, dx))
    return out
b = best(SAY); print('the sentence %.3f' % b[0], b[1:])
o = [best(s)[0] for s in OWN]
print('ten others', np.round(sorted(o)[::-1], 3), 'mean %.3f spread %.3f' % (np.mean(o), np.std(o)))
_, font, thr, high, wide, dy, dx = b
im = drawn(SAY, [f for f in sys.argv[2:] if f.endswith(font)][0], thr, high, wide)
c = np.zeros((28, 360)); c[8 + dy:][:im.shape[0], 8 + dx:][:, :im.shape[1]] = im; c = c[8:-8, 10:332]
print('likeness by eighths of the line:', [round(r(c[:, k:k + 40], lit[:, k:k + 40]), 2) for k in range(0, 320, 40)])
k = np.arange(11) + 47
print('the drawing has', int(c[:, k].sum()), 'lit pixels in columns 426 to 436, where the video has', int(lit[2:9, k].sum()))
