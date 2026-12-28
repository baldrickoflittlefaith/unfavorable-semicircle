"""Draws analysis/how-made/lock-rows.png: the first three minutes of LOCK's left channel as the wiki's sound viewer draws them, at two row lengths.
First photograph the viewer (address on the page how-it-was-made) with w=256 and w=250:  node tools/look.mjs DIR/256 'ADDRESS' --full  and the same for 250.
Then, from the project folder:  python3 -B analysis/how-made/lock_rows.py DIR"""
import glob, sys
sys.path.insert(0, "analysis/shorter-pages")
from PIL import Image
from kit import sheet, words, INK
im, d = sheet(585)
for i, (w, x0, x1) in enumerate(((256, 477, 1097), (250, 492, 1082))):   # left and right edge of the picture in the photograph
    a = Image.open(sorted(glob.glob(f"{sys.argv[1]}/{w}/*desktop-1.png"))[0]).convert("RGB").crop((x0, 857, x1, 1496))
    im.paste(a.resize((485, 500), Image.LANCZOS), (5 + 505 * i, 80)); words(d, 5 + 505 * i, 50, f"{w} pixels in a row", INK, 38)
im.save("analysis/how-made/lock-rows.png", optimize=True); print(im.size)
