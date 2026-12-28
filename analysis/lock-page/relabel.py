"""Three drawings of the page on LOCK with larger letters, for a phone. Nothing is measured here: the panels are cut from
analysis/sound-pages/lock.png, analysis/sound-pages/doom.png and analysis/shorter-pages/held-frames.png, and only the words are new.
  nice python3 -B analysis/lock-page/relabel.py"""
import sys; sys.path[:0] = ["analysis/shorter-pages"]
from PIL import Image
from kit import sheet, words, arrow, INK, DIM
OUT = "analysis/lock-page/"
def save(im, n): im.save(OUT + n, optimize=True); print(n, im.size)
def panel(im, src, box, x, y, size=None): p = src.crop(box); im.paste(p.resize(size, Image.NEAREST) if size else p, (x, y))
# the first icon in grey: one peak of the wave is one pixel
s = Image.open("analysis/sound-pages/lock.png").convert("RGB"); im, d = sheet(1000)
words(d, 5, 40, "0.035 seconds of the sound, at 0:40", n=38); panel(im, s, (4, 42, 997, 306), 4, 56)
words(d, 5, 366, "One pixel for each peak, high ones dark", n=38); panel(im, s, (4, 351, 997, 407), 4, 382)
words(d, 5, 486, "Rows of 256, mirrored", n=38); words(d, 505, 486, "Hearthstone's icon", n=38)
panel(im, s, (5, 450, 494, 956), 5, 504, (489, 489)); panel(im, s, (505, 459, 994, 946), 505, 504, (489, 489)); save(im, "icon-grey.png")
# the three pictures of Doom 3
s = Image.open("analysis/sound-pages/doom.png").convert("RGB"); im, d = sheet(800)
for x, t, f in zip((4, 337, 671), ("cube", "wheel", "star"), ("ccrgb.bmp", "cchsb.bmp", "doom.ico")):
    words(d, x + 4, 40, "LOCK: " + t, n=38); panel(im, s, (x, 39, x + 326, 364), x, 56); words(d, x + 4, 432, f, n=38); panel(im, s, (x, 418, x + 326, 742), x, 448)
save(im, "doom-pictures.png")
# held blocks in the right channel, and in a known file
s = Image.open("analysis/shorter-pages/held-frames.png").convert("RGB"); im, d = sheet(720)
words(d, 60, 40, "LOCK, right channel", n=38); words(d, 535, 40, "Doom 3 as GSM", n=38)
panel(im, s, (111, 42, 522, 594), 60, 58, (455, 590)); panel(im, s, (573, 42, 984, 594), 535, 58, (455, 590))
arrow(d, 28, 70, 28, 636, DIM); words(d, 60, 696, "one block to a row, 700 blocks, time runs down", DIM, 38); save(im, "held-blocks.png")
