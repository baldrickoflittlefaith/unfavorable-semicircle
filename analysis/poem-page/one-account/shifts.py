"""Draws the share of the 675 symbols that become signs of Windows-1252, for each number of places moved back, dark and readable on a phone.
Reads the nine shares from analysis/mnat-round2/links/cipher2.txt.   From the project folder: python3 -B analysis/poem-page/one-account/shifts.py   (Pillow, matplotlib for the font)"""
import re, sys; sys.path.insert(0, "analysis/shorter-pages")
from kit import *
share = [(int(a), float(b)) for a, b in re.findall(r"moved back by (\d): .*?\(([\d.]+)%\)", open("analysis/mnat-round2/links/cipher2.txt").read())]; assert len(share) == 9
im, d = sheet(150 + 62 * 9); words(d, 20, 50, "Symbols that become signs of Windows-1252"); words(d, 20, 105, "Places moved back", DIM, 34)
for i, (k, s) in enumerate(share):
    y = 165 + 62 * i; c = ORANGE if k == 3 else DIM; words(d, 40, y + 34, str(k), INK)
    d.rectangle([100, y, 100 + 7 * s, y + 42], fill=c); words(d, 820, y + 34, f"{s}%", INK)
im.save("analysis/poem-page/one-account/shifts.png", optimize=True)
