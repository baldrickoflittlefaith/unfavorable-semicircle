"""Draws six pictures of the wiki again in the better order. The older drawing programs run unchanged but for the names of their outputs, the words listed here and, for seasons 24 and 25, the sorting.
From the project folder:  PYTHON -B analysis/video-order/pictures.py FOLDER > analysis/video-order/pictures.txt      (FOLDER from copies.py; PYTHON with numpy, Pillow and matplotlib; ffmpeg and the clips of season 25)
FOLDER/NEW/analysis/original-series/parts/restart.txt has to be made first, by restart.py run in FOLDER/NEW."""
import os
import sys

HOME, NEW = os.getcwd(), os.path.join(os.path.abspath(sys.argv[1]), "NEW")
OUT = HOME + "/analysis/video-order/"
os.chdir(NEW)


def part(file, first=None, last=None, *changes):
    """The program from the line that holds FIRST up to the line that holds LAST, with every change made."""
    text = open(file, encoding="utf-8").read()
    if last:
        text = text[:text.index(last)]
    if first:
        head, after = first
        text = text[:text.index(head)] + text[text.index(after):]
    for old, new in changes:
        assert old in text, (file, old)
        text = text.replace(old, new)
    exec(compile(text, file, "exec"), {"__name__": "drawing"})


print("pairs of letters, analysis/letters-page/draw.py")
part("analysis/letters-page/draw.py", None, "print(\"3. SAME", ("fig.savefig(OUT / \"counts.png\", dpi=100)", "pass"), ("OUT / f\"pairs-{f}.png\"", f"'{OUT}' + f\"pairs-{{f}}.png\""),
("as used everywhere here", "here the better order"))
print("row distance of season 17, analysis/original-series-page/draw.py")
part("analysis/original-series-page/draw.py", ("pairs([", "# how unlike"), "# where the dots lie", ("(12, 95, 186, 250)", "(12, 93, 186, 250)"), ("(95, 186)", "(93, 186)"), ("O + \"row", f"'{OUT}' + \"row"))
print("seasons 7, 24 and 25, analysis/letters-pages/draw.py")
part("analysis/letters-pages/draw.py", None, None, ("sorted((r for r in V if r[\"season\"] == str(s)), key=lambda r: L[r[\"youtube_id\"]])", "[r for r in V if r[\"season\"] == str(s)]"),
     ("im.save(O + ", f"im.save('{OUT}' + "))
print("season 25, analysis/original-series-bands/nine.py")
part("analysis/original-series-bands/nine.py", None, None, ("rows.sort(", "0 and rows.sort("), ("out.save(\"analysis/original-series-bands/", f"out.save(\"{OUT}"))
