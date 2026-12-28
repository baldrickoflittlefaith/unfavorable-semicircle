"""Takes the picture of GOLDEN apart and finds the pieces of the video DUAL in it. Written to be
read.

    python3 golden_parts.py GOLDEN.webm DUAL-0.webm DUAL-1.webm ... DUAL-9.webm

with the names that the files have; the ten videos of DUAL in the order of their numbers.

BACKGROUND. Each frame of GOLDEN has one color and is one pixel of a picture, 769 to a row. DUAL
shows each of its colors in two frames. One frame of each pair, 769 to a row, gives a second
picture of the same size. Rows and columns are counted from 0. "Second picture" is the name for the
pixels of GOLDEN in odd rows and odd columns, one in four.

WHAT IT SHOWS
  1. GOLDEN is two pictures woven together. Colors of half strength (128 of 255) are rarer in the
     second picture than in the other pixels. CONTROL: the other pixels are three groups as well
     (even or odd row, even or odd column). These three must agree with one another.
  2. Scattered points of GOLDEN are pixels of DUAL at the same place. A point is a colorful pixel
     that differs from both neighbors by more than 40 levels and from DUAL by 6 at most.
     CONTROL: DUAL moved along by 2,000 other distances.
  3. The dim rectangle in the top right corner is a piece of DUAL. The upper half is laid on every
     place of DUAL; the lower half, which has no part in the choice, tests the place found.
  4. The dark dots of the strip along the bottom (rows 676 to 768) have their colors from DUAL.
     There are only four such colors. The color of a dot is guessed from the five dots of other
     rows at whose places DUAL is most alike. CONTROL: DUAL moved by one to four rows.
  5. The bottom right panel runs on through the strip. The bright dots of the 8 rows above the
     strip's edge are compared, column by column, with those of the 8 rows below. CONTROLS: the
     lower rows moved sideways by 20 to 360 columns, and the bottom left panel.
  6. The strip holds two versions of its white bands, one in even and one in odd rows. CONTROL: the
     even rows compared with one another (every second one against the rest), and the odd rows too.

GIVEN. The limits of the panels, the place of the rectangle in GOLDEN, and the numbers above, found
by looking. Nothing is given about the place in DUAL, except in 2 and 4, which claim that it is the
same as in GOLDEN.

EXPECTED
  1. Top left 7% in three groups and 2% in the second picture; bottom right 10 to 11% and 1%. Bottom
     left no difference.
  2. 346 points in 218 rows; moved, 30 rows at most.
  3. Row 19, column 489. Both halves miss by about 3 levels; the middle of all places is 50.
  4. 92% or more right; moved, 60% at most.
  5. Right half: 0.65, and no place to the side does as well. Left half: about 0.
  6. Even against odd 0.13; even against even and odd against odd 0.9.
The copy of the picture posted in 2022 has exact colors and gives somewhat clearer numbers.

Needs Python 3, numpy, ffmpeg and video_steps.py in the same folder. The videos have 480 MB.
"""
import sys

import numpy as np

from video_steps import check_files, colours, laid_out, likeness

SIDE = 769
ROW, COLUMN = np.mgrid[:SIDE, :SIDE]
SECOND = (ROW % 2 == 1) & (COLUMN % 2 == 1)            # the pixels of the second picture
PANELS = {                                             # first row, last row, first and last column
    "top left": (0, 375, 0, 383),
    "top right": (0, 375, 385, 768),
    "bottom left": (385, 672, 0, 383),
    "bottom right to row 559": (385, 559, 385, 768),
    "strip": (676, 768, 0, 768),
}
STRIP = 676                                            # the first row of the strip
EDGE = 675                                             # the rows from here on lie below its edge
DARK_COLOURS = np.array([(128, 0, 0), (128, 0, 128), (128, 128, 128), (128, 128, 0)])


def smooth(rows, width):
    """Each number becomes the average of its surroundings, those nearby counting most."""
    steps = np.arange(-4 * width, 4 * width + 1)
    bell = np.exp(-steps ** 2 / (2 * width ** 2))
    bell /= bell.sum()
    padded = np.pad(rows, [(0, 0), (len(steps) // 2,) * 2], mode="symmetric")
    return np.array([np.convolve(row, bell, "valid") for row in padded])


def test_weave(golden):
    print("\n1. TWO PICTURES. Share of pixels with a color of half strength (112 to 144)")
    half = (np.abs(golden - 128) <= 16).any(axis=2)
    print("                              the three other groups      second picture")
    for name, (top, bottom, left, right) in PANELS.items():
        inside = ((ROW >= top) & (ROW <= bottom) & (COLUMN >= left) & (COLUMN <= right))
        shares = [half[inside & (ROW % 2 == r) & (COLUMN % 2 == c)].mean()
                  for r in (0, 1) for c in (0, 1)]
        print(f"   {name:25s}" + "".join(f"{s:7.1%}" for s in shares[:3]) + f"{shares[3]:15.1%}")


def test_points(golden, dual):
    print("\n2. SCATTERED POINTS")
    one, other = golden.reshape(-1, 3), dual.reshape(-1, 3)
    unlike_before = np.abs(one - np.roll(one, 1, axis=0)).max(axis=1) > 40
    unlike_after = np.abs(one - np.roll(one, -1, axis=0)).max(axis=1) > 40
    colourful = one.max(axis=1) - one.min(axis=1) > 40
    alone = np.flatnonzero(unlike_before & unlike_after & colourful)

    def points(moved):
        near = np.abs(one[alone] - other[(alone - moved) % len(other)]).max(axis=1) <= 6
        return alone[near]

    found = points(0)
    rows, columns = found // SIDE, found % SIDE
    print(f"   {len(found)} points of DUAL in {len(set(rows))} rows of GOLDEN; "
          f"{SECOND[rows, columns].mean():.0%} of them in the second picture")
    distances = np.random.default_rng(7).integers(2000, SIDE * SIDE - 2000, 2000)
    others = [len(set(points(d) // SIDE)) for d in distances]
    print(f"   CONTROL, DUAL moved by 2,000 other distances: {max(others)} rows at most")


def test_rectangle(golden, dual):
    print("\n3. THE RECTANGLE, even rows 0 to 102, odd columns 643 to 767")
    piece = golden[0:104:2, 643:769:2]
    upper, lower = piece[:26], piece[26:]
    places = [(np.abs(dual[row:row + 52:2, column:column + 126:2] - upper).mean(), row, column)
              for row in range(SIDE - 103) for column in range(SIDE - 125)]
    miss, row, column = min(places)
    below = np.abs(dual[row + 52:row + 104:2, column:column + 126:2] - lower).mean()
    print(f"   best of {len(places):,} places for the upper half: row {row}, column {column}, "
          f"miss {miss:.1f} levels")
    print(f"   the lower half at that place: miss {below:.1f}")
    print(f"   CONTROL, the middle of all places: {np.median([p[0] for p in places]):.0f}")


def test_strip_colours(golden, dual):
    print("\n4. THE DARK DOTS OF THE STRIP")
    apart = np.abs(golden[STRIP:, :, None, :] - DARK_COLOURS).max(axis=3)
    is_dot = (apart.min(axis=2) <= 24) & ~SECOND[STRIP:]
    rows, columns = np.nonzero(is_dot)
    kind = apart.argmin(axis=2)[is_dot]
    rows = rows + STRIP
    asked = np.random.default_rng(1).permutation(len(rows))[:2500]

    def right(moved):
        source = dual[(rows + moved) % SIDE, columns]
        good = 0
        for i in asked:
            unlike = np.abs(source - source[i]).sum(axis=1)
            unlike[rows == rows[i]] = np.inf              # dots of its own row may not help
            nearest = np.argpartition(unlike, 5)[:5]
            good += np.bincount(kind[nearest], minlength=4).argmax() == kind[i]
        return good / len(asked)

    print(f"   {len(rows):,} dots of four colors; 2,500 of them guessed from DUAL")
    print(f"   DUAL in place: {right(0):.0%} right")
    moved = {rows_moved: right(rows_moved) for rows_moved in (-4, -2, -1, 1, 2, 4)}
    print("   CONTROL, DUAL moved by rows: "
          + ", ".join(f"{m:+d}: {share:.0%}" for m, share in moved.items()))
    print(f"   always the commonest color: {np.bincount(kind).max() / len(kind):.0%}")


def test_panel_runs_on(golden):
    print(f"\n5. ACROSS THE EDGE OF THE STRIP, 8 rows above and 8 below row {EDGE}")
    bright = (golden.max(axis=2) >= 200).astype(float)

    def across(edge, half, sideways=0):
        above = bright[edge - 8:edge, half].mean(axis=0)
        below = np.roll(bright[edge:edge + 8, half].mean(axis=0), sideways)
        return likeness(*smooth(np.array([above, below]), 3))

    for name, half in (("right", slice(386, 769)), ("left", slice(0, 384))):
        here = across(EDGE, half)
        aside = np.array([across(EDGE, half, s) for s in range(20, 361)])
        inside = np.median([across(row, half) for row in range(560, 660)])
        print(f"   {name} half: likeness {here:5.2f}; {(aside >= here).sum()} of {len(aside)} "
              f"places to the side do as well; inside the panel usually {inside:.2f}")


def test_white_bands(golden):
    print("\n6. THE WHITE BANDS, columns 0 to 399")
    white = (golden[STRIP:, :400].min(axis=2) >= 200).astype(float)

    def density(rows):
        return smooth(smooth(rows, 4).T, 1).T

    even, odd = density(white[0:92:2]), density(white[1:92:2])
    print(f"   even rows against odd rows: likeness {likeness(even, odd):.2f}")
    for name, first in (("even", 0), ("odd", 1)):
        one, other = density(white[first:92:4]), density(white[first + 2:92:4])
        print(f"   CONTROL, {name} rows against {name} rows: {likeness(one, other):.2f}")
    moved = {s: likeness(even[:, s:], odd[:, :400 - s]) for s in range(1, 51)}
    best = max(moved, key=moved.get)
    print(f"   the odd rows moved to the right by {best} columns: {moved[best]:.2f}, the best of 50")


def main(golden_video, dual_videos):
    pixels = colours(golden_video)
    if len(pixels) != SIDE * SIDE:
        sys.exit(f"{golden_video!r} has {len(pixels):,} frames and not 591,361. Is it GOLDEN?")
    golden = laid_out(pixels, SIDE)
    frames = np.concatenate([colours(video) for video in dual_videos])
    print(f"GOLDEN: {len(pixels):,} frames. DUAL: {len(frames):,} frames, two for each pixel")
    if len(frames) != 2 * SIDE * SIDE:
        sys.exit("All ten videos of DUAL are needed, in the order of their numbers.")
    dual = laid_out(frames[1::2], SIDE)
    test_weave(golden)
    test_points(golden, dual)
    test_rectangle(golden, dual)
    test_strip_colours(golden, dual)
    test_panel_runs_on(golden)
    test_white_bands(golden)


if __name__ == "__main__":
    check_files(sys.argv[1:], __doc__, least=11)
    main(sys.argv[1], sys.argv[2:])
