"""Draws the two figures of the page on the 2022 answers. From the project folder:
nice python3 -B analysis/answers-page/walk/figures.py
timeline.png: the dates are those of the table on the page. lines.png: parts of answers.jpg, enlarged three times, nothing else changed."""
import sys; sys.path.insert(0, "analysis/shorter-pages")
from kit import *
W = "analysis/answers-page/walk/"
R = [("Mar 2016", "REDLOC has DELOCK's song", "", INK), ("Apr 2016", "LOCK's frames are pixels;\nRELOCK is LOCK again", "", INK), ("May 2016", "BRILL, BRINE and NIL\nshare one picture", "", INK), ("Oct 2016", "HARVEST holds DEPTH's\npicture and a text", "", INK), ("Feb 2017", "SLIM and MOTH drawn\nas 3D shapes", "", INK),
     ("Mar 2019", "", "Google+ list names\nthe account", BLUE), ("Jun 2022", "", "THE ANSWERS", ORANGE), ("Jun 2025", "Pictures in\nStabilitory Newing", "", GREEN), ("Dec 2026", "DUAL inside GOLDEN;\nCULLET's construction;\nvery probably, the poem", "", GREEN)]
H = 124; im, d = sheet(96 + H * len(R)); words(d, 8, 44, "Fact made public", INK, 38); words(d, 665, 44, "Account", INK, 38); d.line([550, 66, 550, 86 + H * len(R)], fill="#44444a", width=4)
for i, (t, l, r, c) in enumerate(R):
    y = 90 + H * i + H // 2; words(d, 550, y, t, DIM, 34, "mm"); s = (l or r).split("\n")
    for k, q in enumerate(s): words(d, 8 if l else 665, y + 12 + 40 * k - 20 * (len(s) - 1), q, c, 34)
im.save(W + "timeline.png", optimize=True)
A = Image.open("sources/community-wiki/docs/answers.jpg").convert("RGB")
L = [("CULLET, in the list of answer 7: \"distorted\"", 95, 1403, 325, 17), ("The preface: \"is lost\"", 670, 93, 325, 17), ("GOLDEN: the comets stand under \"Top right\"", 20, 1291, 325, 29)]
im, d = sheet(sum(h * 3 + 74 for *_, h in L) + 8); y = 0
for t, x, y0, w, h in L:
    words(d, 8, y + 44, t, INK, 36); c = A.crop((x, y0, x + w, y0 + h)); im.paste(c.resize((w * 3, h * 3), Image.BICUBIC), (8, y + 62)); y += h * 3 + 74
im.save(W + "lines.png", optimize=True)
