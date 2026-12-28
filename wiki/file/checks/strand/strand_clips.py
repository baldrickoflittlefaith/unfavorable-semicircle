"""Shows that the clips of STRAND were cut from longer clips, and that its second half belongs to
the picture of SECOND.

    python3 strand_clips.py Strand_599.full.png SECOND.composite.reduced.full.jpg

Both pictures were put together by extra, a member of the community, from the clips while they were
online, and are kept by the community's wiki. The clips themselves are lost but for a few. The
program needs Python 3, numpy and Pillow. It downloads nothing.

STEP 1. Every pixel was one frame of a clip. The clips were made at 25 frames a second and saved at
30, so every sixth pixel repeats the one before. These repeats are taken out, and 1,500 pixels
for each of the 199 numbers are left.
STEP 2. If a picture is cut into clips of 1,800 pixels and only the first 1,500 of each are posted,
its rows fit only when the clips are put 1,800 pixels apart again. For the clips 0 to 49 and 50 to
99 every distance from 1,500 to 2,399 is tried. The LIKENESS of the pixels one row of 599 apart
is 1 for identical colors and about 0 for unrelated ones. Only pairs of pixels from different
clips count, because a pair inside one clip does not depend on the distance.
STEP 3. The clips 118 to 198 are put 1,800 apart, and every row length from 500 to 4,499 is tried.
STEP 4. Each clip is looked for in the picture of SECOND, in which every clip fills 2,159.5 places
because its repeats are still in it.

CONTROLS. Step 2 and 3 with the clips as posted, 1,500 apart. Step 4 with the clips backward, and
with the clips 0 to 99, which should not be found.

EXPECTED. Step 2: 1,800 for both halves, at 0.33; as posted 0.00 and -0.04. Step 3: 2,999 at 0.46.
Step 4: clips 100 to 198 at their own numbers in 98 of 99 cases, with a likeness of 0.97. The
other is 117, a number that SECOND skipped.
"""
import os
import sys

import numpy as np
from PIL import Image

Image.MAX_IMAGE_PIXELS = None
CLIPS, PIXELS = 199, 1500                      # numbers 0 to 198, and what was posted of each
WHOLE = 1800                                   # 72 seconds at 25 a second
EMPTY = 63                                     # STRAND skipped this number
SKIPPED_BY_SECOND = (38, 48, 117)              # extra's picture of SECOND has no gap there
SECOND_CLIP = 2159.5                           # places of one clip in the picture of SECOND


def read_clips(name):
    """Step 1. The picture as 199 clips of 1,500 colors. The last few are not in the picture."""
    pixels = np.asarray(Image.open(name).convert("RGB")).reshape(-1, 3).astype(float)
    same = np.abs(np.diff(pixels, axis=0)).max(axis=1) == 0
    places = np.arange(1, len(pixels)) % 6
    shares = [same[places == place].mean() for place in range(6)]
    repeat = int(np.argmax(shares))
    print("1. Pixels equal to the one before, by place in a group of six:",
          " ".join(f"{share:.0%}" for share in shares))
    pixels = pixels[np.arange(len(pixels)) % 6 != repeat]
    result = np.full((CLIPS * PIXELS, 3), np.nan)
    count = min(len(pixels), len(result))
    result[:count] = pixels[:count]
    clips = result.reshape(CLIPS, PIXELS, 3)
    clips[EMPTY] = np.nan
    return clips


def likeness(one, other):
    known = ~np.isnan(one[:, 0]) & ~np.isnan(other[:, 0])
    one, other = one[known], other[known]
    if len(one) < 2000:
        return 0.0
    one, other = one - one.mean(axis=0), other - other.mean(axis=0)
    return (one * other).sum() / np.sqrt((one ** 2).sum() * (other ** 2).sum())


def put_apart(clips, distance):
    """The clips in one long row, each beginning `distance` pixels after the one before."""
    row = np.full((len(clips) * distance, 3), np.nan)
    owner = np.full(len(row), -1)
    for k, clip in enumerate(clips):
        row[k * distance:k * distance + PIXELS] = clip
        owner[k * distance:k * distance + PIXELS] = k
    return row, owner


def find_distance(clips, width):
    print(f"\n2. HOW FAR APART do the clips stand in a picture {width} wide?")
    for first, last in ((0, 49), (50, 99)):
        scores = {}
        for distance in range(PIXELS, 2400):
            row, owner = put_apart(clips[first:last + 1], distance)
            different = owner[width:] != owner[:-width]
            scores[distance] = likeness(row[width:][different], row[:-width][different])
        best = sorted(scores, key=scores.get, reverse=True)[:3]
        print(f"   clips {first} to {last}: best",
              ", ".join(f"{d:,} ({scores[d]:.2f})" for d in best),
              f"| CONTROL, 1,500 as posted: {scores[PIXELS]:.2f}")


def find_width(clips):
    print("\n3. HOW WIDE is the picture of the clips 118 to 198?")
    for title, distance in (("1,800 apart", WHOLE), ("CONTROL, 1,500 as posted", PIXELS)):
        row, _ = put_apart(clips[118:], distance)
        scores = {width: likeness(row[width:], row[:-width]) for width in range(500, 4500)}
        best = sorted(scores, key=scores.get, reverse=True)[:3]
        print(f"   {title}: best", ", ".join(f"{w:,} ({scores[w]:.2f})" for w in best))


def best_place(piece, row):
    """Lays the piece on every place of the row: (highest likeness, its place)."""
    size = 1 << int(np.ceil(np.log2(len(row) + len(piece))))
    piece = piece - piece.mean()
    products = np.fft.irfft(np.fft.rfft(row, size) * np.conj(np.fft.rfft(piece, size)), size)
    count = len(row) - len(piece) + 1
    sums = np.concatenate([[0], np.cumsum(row)])
    squares = np.concatenate([[0], np.cumsum(row ** 2)])
    n = len(piece)
    spread = squares[n:] - squares[:-n] - (sums[n:] - sums[:-n]) ** 2 / n
    values = products[:count] / np.sqrt(np.maximum(spread, 1) * (piece @ piece))
    return float(values.max()), int(values.argmax())


def look_in_second(clips, name):
    print("\n4. THE CLIPS IN THE PICTURE OF SECOND")
    image = Image.open(name).convert("L")
    row = np.asarray(image.crop((0, 0, image.width, 200))).astype(float).ravel()
    grey = clips @ [0.299, 0.587, 0.114]
    repeats = [2 if k % 5 == 3 else 1 for k in range(PIXELS)]          # as in SECOND's picture
    for first, last in ((0, 99), (100, 198)):
        found, backwards, right = [], [], 0
        for k in range(first, last + 1):
            if np.isnan(grey[k]).any():
                continue
            piece = np.repeat(grey[k], repeats)
            value, place = best_place(piece, row)
            found.append(value)
            backwards.append(best_place(piece[::-1], row)[0])
            number = place / SECOND_CLIP + sum(skipped < k for skipped in SKIPPED_BY_SECOND)
            right += abs(number - k) < 0.1
        print(f"   STRAND {first} to {last}: {right} of {len(found)} at their own number, middle "
              f"likeness {np.median(found):.2f} | CONTROL, backward {max(backwards):.2f} at most")


def main(strand, second):
    clips = read_clips(strand)
    find_distance(clips, 599)
    find_width(clips)
    look_in_second(clips, second)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(print(__doc__))
    for name in sys.argv[1:]:
        if not os.path.isfile(name):
            sys.exit(f"There is no file {name!r}. Without arguments the program prints help.")
    main(*sys.argv[1:])
