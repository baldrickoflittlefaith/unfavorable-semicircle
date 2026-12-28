"""Compares the small line of text in HARVEST with the versions of a Wikipedia article.
Written to be read.

    python3 art_line.py HARVEST-picture.png DejaVuSans.ttf versions.tsv

WHAT IT SHOWS. The line begins like the article "Art" of the English Wikipedia: "Art is a diverse
range of human activities in creating visual, auditory or performing artifacts - artworks,
expressing the author's imaginative or technical skill, intended to be". This wording, with a dash
and a comma, stood there from December 25, 2015, to June 21, 2016. The line is therefore not older.

HOW. The letters are about five pixels high, and only their outlines are drawn. Each wording is
drawn by the program in the same way, letter by letter as a computer writes it, and laid on the
picture. LIKENESS is 1 for equal and about 0 for unrelated pictures. Every wording may be moved by
up to four pixels each way, and the best place counts.

THE FILES. HARVEST-picture.png is written by picture_size.py from the video. DejaVuSans.ttf is a
free typeface (dejavu-fonts.github.io), downloaded by tools/get_fonts.py. versions.tsv lists the 127 versions of the article from
2014 to October 2016 with the first sentence of each, read by this project from Wikipedia. It can
be checked there: the program prints the addresses of the versions at each change.

GIVEN. The place of the line, rows 288 to 299 and columns 378 to 699. The size of 5 pixels, and
DejaVu Sans. Verdana, a typeface of nearly the same shapes, fits better, but is not free.

CONTROLS. 1. The program draws the line itself with a dash and with parentheses, spoils a tenth of
the pixels, and must name each one correctly. 2. What any English text reaches: 150 pieces of the
same length from the manual that comes with Python, drawn and laid on the picture in the same way.
Their likeness is not 0, because all small writing has its marks in the same rows.

EXPECTED. The wording of the first half of 2016 fits best, at 0.77. The same words with parentheses,
which came after it, reach 0.66, and the older wordings 0.51 at most. Other English reaches about
0.4. The older wordings have the first 43 characters in common with the line and lie above that.
The picture alone does not settle the comma: a semicolon reaches nearly the same. But no version of
the article has a semicolon there.

Needs Python 3, numpy and Pillow.
"""
import os
import re
import sys
from pydoc_data.topics import topics

import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROWS, COLUMNS = (288, 300), (378, 700)
SIZE, MOVES, BRIGHT = 5, range(-4, 5), 25

OPENING = "Art is a diverse range of human activities "
CREATING = OPENING + "in creating visual, auditory or performing artifacts"
SKILL = " expressing the author's imaginative or technical skill, intended to be"
PRODUCTS = OPENING + "and the products of those activities"
WORDINGS = {
    "A": ("to November 2014", PRODUCTS + "; this article focuses primarily on the visual arts, "
          "which includes the creation of images"),
    "B": ("to February 2015", PRODUCTS + ". In their most general form these activities include "
          "the production of works of art, the"),
    "C": ("to December 2015", PRODUCTS + ", usually involving imaginative or technical skill. In their "
          "most general form these activities"),
    "D": ("dash and comma", CREATING + " \u2013 artworks," + SKILL),
    "E": ("brackets", CREATING + " (artworks)," + SKILL),
    "-": ("dash and semicolon, in no version", CREATING + " \u2013 artworks;" + SKILL),
}


def drawn(text, font, limit):
    """The outlines of the letters: the pixels that touch a letter but do not belong to it."""
    paper = Image.new("L", (900, 40), 0)
    ImageDraw.Draw(paper).text((20, 14), text, 255, font)
    ink = np.asarray(paper) > limit
    near = np.zeros_like(ink)
    for axis in (0, 1):
        for move in (-1, 1):
            near |= np.roll(ink, move, axis)
    top = 14 + font.getbbox("d")[1]
    return (near & ~ink).astype(float), top


def best_likeness(text, font, line):
    best = -1
    for limit in (60, 110, 160):
        outlines, top = drawn(text, font, limit)
        for down in MOVES:
            for right in MOVES:
                part = outlines[top - 2 + down:top - 2 + down + line.shape[0],
                                20 + right:20 + right + line.shape[1]]
                best = max(best, np.corrcoef(part.ravel(), line.ravel())[0, 1])
    return best


def history(name):
    """The changes of the first sentence, from the list of versions."""
    before = None
    with open(name, encoding="utf-8") as file:
        next(file)
        for row in file:
            number, date, _, sentence = row.rstrip("\n").split("\t")
            if sentence != before:
                shown = WORDINGS.get(sentence, ("not read",))[0]
                print(f"   from {date}: {sentence}, {shown}")
                print(f"      en.wikipedia.org/w/index.php?title=Art&oldid={number}")
                before = sentence


def other_english(font, line, tries=150):
    """The likeness of the line with pieces of another English text, as long as the true wording."""
    manual = re.sub(r"[^A-Za-z,.() ]+", " ", " ".join(topics.values()))
    manual = re.sub(" +", " ", manual)
    length = len(WORDINGS["D"][1])
    chance = np.random.default_rng(1)
    return [best_likeness(manual[start:start + length], font, line)
            for start in chance.integers(0, len(manual) - length, tries)]


def is_harvest(whole):
    """In HARVEST the marks of the first row return, turned and with black and white exchanged, in
    the last row. A wrong picture of the same size does not have this."""
    first = whole[0].mean(axis=1) > 128
    last = whole[-1][::-1].max(axis=1) < 40
    return first.any() and not first.all() and np.mean(first == last) > 0.98


def main(picture, typeface, versions):
    whole = np.asarray(Image.open(picture).convert("RGB"))
    if whole.shape != (700, 700, 3):
        sys.exit(f"{picture!r} is not 700 x 700 pixels. picture_size.py writes it.")
    if not is_harvest(whole):
        sys.exit(f"{picture!r} has the right size but is not the picture of HARVEST: the marks of "
                 "its first row\ndo not return in the last. picture_size.py can write it again.")
    line = (whole[slice(*ROWS), slice(*COLUMNS)].max(axis=2) > BRIGHT).astype(float)
    font = ImageFont.truetype(typeface, SIZE, layout_engine=ImageFont.Layout.BASIC)
    print("likeness of the line in HARVEST with each wording")
    found = {key: best_likeness(text, font, line) for key, (_, text) in WORDINGS.items()}
    for key in sorted(found, key=lambda key: -found[key]):
        print(f"   {found[key]:.3f}  {key} {WORDINGS[key][0]}")
    values = other_english(font, line)
    print(f"CONTROL, {len(values)} other pieces of English of the same length: "
          f"{np.median(values):.3f} in the middle, {max(values):.3f} at most")
    print("CONTROL, lines drawn here with a tenth of the pixels spoiled")
    random = np.random.default_rng(1)
    for key in ("D", "E"):
        outlines, top = drawn(WORDINGS[key][1], font, 110)
        made = outlines[top - 2:top - 2 + line.shape[0], 20:20 + line.shape[1]]
        made = np.where(random.random(made.shape) < 0.1, 1 - made, made)
        scores = {other: best_likeness(text, font, made) for other, (_, text) in WORDINGS.items()}
        print(f"   {WORDINGS[key][0]}: best is {WORDINGS[max(scores, key=scores.get)][0]}")
    print("first sentence of the article")
    history(versions)


if __name__ == "__main__":
    if len(sys.argv) != 4 or not all(os.path.isfile(name) for name in sys.argv[1:]):
        sys.exit(__doc__)
    main(*sys.argv[1:])
