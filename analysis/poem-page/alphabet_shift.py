"""Is the alphabet page stored three places too high in the table of signs, as the poem page is?
Run from the project folder: nice python3 -B analysis/poem-page/alphabet_shift.py > analysis/poem-page/alphabet_shift.txt
Silence is the byte 128 in every 8-bit recording, whatever text was played. On each alphabet page a straight line is fitted from the levels of
the letters b to z to the bytes 98 to 122. If the page is stored as it is meant, silence comes out as 128 on that line and a blank as 32. If every
character is stored three places higher, silence comes out as 125. The digits are a check: they are not used for the line.
The same line, used on the poem page of the same recording without measuring from its own blank, tells which byte a blank is there.
FEND 2 and FEND 12 are separate files, so for them this last step assumes the same volume."""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).parent))
import read_poem as r
ROOT = Path(__file__).resolve().parents[2]; F = ROOT / "archive-org/unfavorablesemicircle_201912/youtube2"
B = np.arange(98, 123); D = np.array([49, 50, 51, 52, 53, 54, 55, 56, 57, 48]); rate = r.SAMPLES_PER_SECOND
def page(wave, start, end):
    part = r.remove_high_pitches(wave[int(max(0, start) * rate):int(end * rate)])
    best = None
    for delay in range(0, 441, 7):                         # the instant at which the marks explain the wave best
        level = part[delay::441].astype(float); blank = np.median(level)
        full = 96 / (128 - blank); marks, left = r.remove_smear((level - blank) * full); marks = marks / full   # as loud in every copy
        if best is None or left < best[0]: best = left, blank, marks
    return best
def report(name, wave, start, end, poem=None):
    left, blank, marks = page(wave, start, end)
    at = np.flatnonzero(marks * 96 / (128 - blank) > 10); at = at[[i + 236 in set(at) or i - 236 in set(at) for i in at]]; at = at[at > 150][:35]   # the cut-off a stands at the very start
    if len(at) != 35 or set(np.diff(at)) != {236}: print(name, "marks not found:", len(at), set(np.diff(at))); return
    level = blank + marks[at]; slope, offset = np.polyfit(level[:25], B, 1); to = lambda x: slope * x + offset
    print(f"{name}: silence {to(128):.2f} | blank {to(blank):.2f} | digits off by {(to(level[25:]) - D).mean():+.2f} on average, {(to(level[25:]) - D).min():+.2f} to {(to(level[25:]) - D).max():+.2f}"
          f" | letters off by {np.std(to(level[:25]) - B):.2f}" + (f" | a blank of the poem page on this line {to(poem):.2f}" if poem is not None else ""))
w = {n: next(d.glob(g)) for n, d, g in (("FEND 2", F, "FEND 2-*"), ("FEND 12", F, "FEND 12-*"), ("FOND 0", F, "FOND 0-*"), ("MAX TEND", ROOT / "one-offs/second-channel", "*MAX_TEND*"))}
rest = lambda wave, a, b: float(np.median(wave[int(a * rate):int(b * rate):100]))
fend12 = rest(r.load_wave(str(w["FEND 12"])), 5, 1200)
report("FEND 2", r.load_wave(str(w["FEND 2"])), 0, 87.27, fend12)
for n in ("FOND 0", "MAX TEND"):
    wave = r.load_wave(str(w[n])); poem = rest(wave, 100, 1290)
    for i, (a, b) in enumerate(((0, 87.3), (1312.45, 1399.8), (1471.25, 1558.6)), 1): report(f"{n}, alphabet page {i}", wave, a, b, poem)
