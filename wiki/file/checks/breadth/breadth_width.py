"""Shows that the second picture in the hues of BREADTH is 1,024 pixels wide and 128 high, and that
the three flat discs of the 3D shape come from it. Written to be read.

    python3 breadth_width.py "♐BREADTH 0-4PKz7utHdsg.webm"

THE IDEA. A picture that is enlarged without smoothing repeats some of its columns and rows. In the
list of BREADTH the hidden picture has rows of 1,376 (breadth_hues.py shows this). If it was 1,024
wide before, 352 of its 1,376 columns must be copies of the one before, at places that a rule gives.

TEST 1, THE WIDTH. For each two neighboring columns the program counts how often their hues are
equal. All widths from 900 to 1,200 are tried, enlarged first to a width between 1,300 and 1,420 and
then to 1,376, and scored on the even rows. The best rule is then tested on the odd rows, which had
no part in the choice.
TEST 2, THE HEIGHT. The same for the rows, with all heights from 100 to 160 enlarged to 200 to 230
rows. The list has 213 rows; the first row of the picture lies before the list begins. The rule is
chosen on the even columns and tested on the odd ones.
TEST 3, THE DISCS. Red, green and blue are taken as a place in space. The model ends 87 levels from
the middle. How many colors lie more than 95 levels away, in the part with the hidden picture and in
the rest of the video, and how many of them lie in one of the three planes where two of the three
numbers are equal?

CONTROLS. 1 and 2: the same search after the columns, or the rows, were put in random order. 3: the
rest of the video, and all colors of the first part for the planes.

EXPECTED. 1: a width of 1,024, enlarged to 1,370, makes 352 copied columns. On the odd rows they
equal the column before in 96.7% of the places, the other columns in 50.4%; in the control 20.0%
and 21.8%. 2: a height of 128, enlarged to 214, makes 85 copied rows, 90.6% and 8.9%; control 22.4%
and 23.1%. 3: 6,361 colors of the first part lie farther out than 95 levels, and one in the rest.
97% of them lie near one of the three planes, against 69% of the colors of the first part between
70 and 95 levels.
Needs Python 3, numpy and ffmpeg, and breadth_hues.py in the same folder.
"""
import os
import sys

import numpy as np

from breadth_hues import HIDDEN_FRAMES, frame_colours, hues_of

WIDE, HIGH = 1376, 213
MIDDLE = (111.2, 107, 109)                  # of the balls: red, green, blue


def equal_neighbors(hues, use):
    """For each column and the next: how many of the rows in `use` have a hue in both, and in how
    many it is the same."""
    one, other = hues[use, :-1], hues[use, 1:]
    known = (one > 0) & (other > 0)
    return known.sum(axis=0), (known & (one == other)).sum(axis=0)


def copied_columns(small, large):
    """True where column c + 1 shows the same column of the small picture as column c."""
    middle = (2 * np.arange(WIDE) + 1) * large // (2 * WIDE)
    return np.diff((2 * middle + 1) * small // (2 * large)) == 0


def copied_rows(small, large):
    """The same for the rows. Row 0 of the list is row 1 of the enlarged picture."""
    return np.diff((2 * (np.arange(HIGH) + 1) + 1) * small // (2 * large)) == 0


def search(hues, rule, smalls, larges):
    """Chooses the rule on the even lines. A copy should be equal in 93% of the cases, others
    as often as all pairs together; the score adds up how well each pair fits a copy (as a logarithm
    of the chance)."""
    known, equal = equal_neighbors(hues, np.s_[::2])
    usual = equal.sum() / known.sum()
    score = equal * np.log(0.93 / usual) + (known - equal) * np.log(0.07 / (1 - usual))
    small, large = max(((s, l) for s in smalls for l in larges), key=lambda r: score[rule(*r)].sum())
    known, equal = equal_neighbors(hues, np.s_[1::2])
    copies = rule(small, large)
    shares = [equal[k].sum() / known[k].sum() for k in (copies, ~copies)]
    return (f"{small:,} enlarged to {large:,}; {copies.sum()} copies. In the lines not used: copies "
            f"equal in {shares[0]:.1%}, others in {shares[1]:.1%}")


def main(video):
    colors = frame_colours(video)
    hues = hues_of(colors[:HIDDEN_FRAMES], 0)
    hues = np.r_[hues, np.zeros(WIDE * HIGH, int)][:WIDE * HIGH].reshape(HIGH, WIDE)
    chance = np.random.default_rng(0)
    mixed = chance.permutation(hues, axis=1), chance.permutation(hues, axis=0)
    widths, heights = (copied_columns, range(900, 1201), range(1300, 1421)), (
        copied_rows, range(100, 161), range(200, 231))
    print("1. width: ", search(hues, *widths))
    print("   CONTROL, columns in random order:", search(mixed[0], *widths))
    print("2. height:", search(hues.T, *heights))
    print("   CONTROL, rows in random order:", search(mixed[1].T, *heights))

    away = np.linalg.norm(colors - np.array(MIDDLE), axis=1)
    apart = np.abs(colors - np.roll(colors, 1, axis=1)).min(axis=1) / np.sqrt(2)
    first = np.arange(len(colors)) < HIDDEN_FRAMES
    far = away > 95
    print(f"3. more than 95 levels from the middle: {np.sum(far & first):,} of {first.sum():,} "
          f"colors in the first part")
    print(f"   CONTROL, the rest of the video: {np.sum(far & ~first):,} of {(~first).sum():,}")
    print(f"   of the far ones {np.mean(apart[far & first] < 4):.0%} lie within 4 levels of a plane "
          "where two numbers are equal")
    shell = first & (away > 70) & (away <= 95)
    rest = ~first & (away > 70) & (away <= 95)
    print(f"   CONTROL, colors 70 to 95 levels away, in the first part {np.mean(apart[shell] < 4):.0%}"
          f", in the rest {np.mean(apart[rest] < 4):.0%}")


if __name__ == "__main__":
    if len(sys.argv) != 2 or not os.path.isfile(sys.argv[1]):
        sys.exit(__doc__)
    main(sys.argv[1])
