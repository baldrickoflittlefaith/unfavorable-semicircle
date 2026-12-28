"""Tests whether the squares of SLIM and POINT are listed box by box, as the tool "Remesh" of the
3D program Blender lists them. Written to be read.

    python3 box_order.py slim_surface.obj            SLIM. The file is on the wiki's page SLIM
    python3 box_order.py POINT_composite.full.png    POINT, from the community's picture

THE IDEA. Remesh builds a surface anew from squares of about one size. It puts the object into a
cube and halves the cube in all three directions, which gives eight boxes. It halves each of these
again, and so on. Then it writes the list of squares:

    first the squares of box 1, then those of box 2, and so on to box 8,
    and last the squares on the cuts, which belong to no single box.

Inside a box the rule is the same again: its eight smaller boxes, one after the other. The boxes
are counted with the first direction changing slowest and the third fastest, each from low to
high.

THE TEST. At each halving, pairs of squares are taken that share the larger box and lie in two
different smaller ones. In what share of the pairs was the square of the earlier box also sent
earlier? All 48 ways to count eight boxes along three directions are tried, and the best two are
printed. Luck gives 50%.

THE CONTROLS. The same squares in random order; and, for POINT, the cube turned to a wrong
position.

GIVEN. For SLIM the surface, which the wiki read from the connections (slim_surface.py tests it
against the videos). For POINT the position of the cube, seven numbers that this project fitted on
every second stretch of 50 squares; the model was turned after Remesh, so the cube is tilted.
POINT's squares were divided into 16 smaller ones afterwards. Their average is taken as the middle
of the square.

EXPECTED. The same way of counting is best at every halving, with 100.0%. The last 480 squares of
SLIM are exactly those on the first cuts. In random order the best way reaches 51 to 53%. The
fourth halving of POINT is an exception, with 77%: there only few squares are far enough from all
cuts to be used. Another program with the method of Remesh would give the same order.

Needs Python 3 and numpy, and for POINT ffmpeg.
"""

import itertools
import os
import shutil
import subprocess
import sys

import numpy as np

CUBE = 32  # the cube is 32 small boxes wide, which are five halvings

# POINT: the middle of the cube and its width in steps of a colour, and its three directions. Each
# line is one colour (red, green, blue), each column one direction of the cube.
POINT_MIDDLE = np.array([107.845, 119.207, 73.860])
POINT_WIDTH = 285.048
POINT_DIRECTIONS = np.array(
    [[0.27054, 0.74044, -0.61527], [-0.96271, 0.20689, -0.17433], [-0.00179, 0.63948, 0.76880]]
)


# ------------------------------------------------ Reading the squares


def read_slim(name):
    """Returns the middle of each square, in small boxes. The file gives a corner as the number of
    the box in which it lies, so half a box is added to get to the middle of the box."""
    corners, squares = [], []
    with open(name) as file:
        for line in file:
            if line.startswith("v "):
                corners.append([float(word) for word in line.split()[1:]])
            elif line.startswith("f "):
                squares.append([int(word) - 1 for word in line.split()[1:]])
    return np.array(corners)[np.array(squares)].mean(axis=1) + 0.5


def read_point(picture):
    """Returns the middle of each square in steps of a colour. 16 small faces of 6 colours are one
    square. A few colours are missing, and the average is taken over the others."""
    pixels = subprocess.run(
        [
            "ffmpeg",
            "-nostdin",
            "-v",
            "error",
            "-i",
            picture,
            "-pix_fmt",
            "rgba",
            "-f",
            "rawvideo",
            "-",
        ],
        stdout=subprocess.PIPE,
        check=True,
    ).stdout
    pixels = np.frombuffer(pixels, np.uint8).reshape(-1, 4)[: 5819 * 44]
    colours = pixels[:, :3].astype(float)
    colours[pixels[:, 3] == 0] = np.nan
    return np.nanmean(colours[: len(colours) // 96 * 96].reshape(-1, 96, 3), axis=1)


def into_the_cube(points, directions):
    """Turns the points so that the cube stands straight, and measures them in small boxes from
    its corner."""
    return ((points - POINT_MIDDLE) @ directions / POINT_WIDTH + 0.5) * CUBE


# ------------------------------------------------ The test


def ways_to_count():
    """The 48 ways: which direction changes slowest, which next, which fastest, and which run
    backwards."""
    for directions in itertools.permutations(range(3)):
        for backwards in itertools.product((False, True), repeat=3):
            yield directions, backwards


def name_of(way):
    return " ".join(f"{'-' if back else '+'}{direction + 1}" for direction, back in zip(*way))


def pairs_to_compare(large_box, usable, how_many=100000):
    """Pairs of squares in the same large box; the first of a pair was sent first."""
    chance = np.random.default_rng(1)
    squares = np.flatnonzero(usable)
    squares = squares[
        np.argsort(large_box[squares], kind="stable")
    ]  # one large box after the other
    begin = np.searchsorted(large_box[squares], large_box[squares], "left")
    end = np.searchsorted(large_box[squares], large_box[squares], "right")
    one = chance.integers(0, len(squares), how_many)
    other = chance.integers(begin[one], end[one])
    one, other = squares[one], squares[other]
    return np.minimum(one, other), np.maximum(one, other)


def test_the_order(middles, unsure):
    """`unsure` is the distance from a cut, in small boxes, at which it is not certain on which
    side of the cut a square lies. Such squares are left out."""
    print("   halving   squares   best way to count   sent in this order   next best way")
    sure = np.ones(len(middles), bool)
    for halving in range(1, 5):
        small, large = CUBE / 2**halving, CUBE / 2 ** (halving - 1)
        in_large = np.floor(middles / large).astype(int)
        from_cut = middles - (in_large * large + small)
        sure &= (np.abs(from_cut) > unsure).all(axis=1)
        half = (from_cut > 0).astype(int)  # 0 is the lower half of the large box, 1 the upper
        first, second = pairs_to_compare(in_large @ [CUBE**2, CUBE, 1], sure)
        differ = (half[first] != half[second]).any(axis=1)
        first, second = first[differ], second[differ]
        shares = {}
        for way in ways_to_count():
            number = sum((half[:, d] ^ back) * factor for d, back, factor in zip(*way, (4, 2, 1)))
            shares[way] = np.mean(number[first] < number[second])
        best, next_best = sorted(shares, key=shares.get, reverse=True)[:2]
        print(
            f"   {halving:4}   {len(np.unique([first, second])):9,}        "
            f"{name_of(best):12}{shares[best]:15.1%}"
            f"{shares[next_best]:17.1%}"
        )


def test_the_end(middles, near):
    """The squares on the first cuts should be the last of the list."""
    on_a_cut = (np.abs(middles - CUBE / 2) < near).any(axis=1)
    last = on_a_cut.sum()
    print(
        f"   {last} squares lie within {near} of a box of the first cuts. "
        f"Of the last {last} squares of the "
        f"list {on_a_cut[-last:].mean():.0%} do,\n"
        f"   of all earlier ones {on_a_cut[:-last].mean():.0%}"
    )


def main(name):
    if name.lower().endswith(".obj"):
        middles, unsure = read_slim(name), 0.25
        print(f"SLIM, {len(middles):,} squares")
    else:
        points, unsure = read_point(name), 0.75
        middles = into_the_cube(points, POINT_DIRECTIONS)
        print(f"POINT, {len(middles):,} squares")
    test_the_order(middles, unsure)
    test_the_end(middles, unsure)
    print("CONTROL, the same squares in random order")
    shuffled = np.random.default_rng(1).permutation(middles)
    test_the_order(shuffled, unsure)
    test_the_end(shuffled, unsure)
    if unsure > 0.5:
        print("CONTROL, the cube turned by 45 degrees about its first direction")
        c = np.sqrt(0.5)
        turned = POINT_DIRECTIONS @ np.array([[1, 0, 0], [0, c, -c], [0, c, c]])
        test_the_order(into_the_cube(points, turned), unsure)
    print(
        "\n+1 +2 +3 means: the first direction changes slowest, the third fastest, "
        "all from low to high. If"
        "\nthis way of counting is best at every halving, the list was made box by box."
    )


if __name__ == "__main__":
    words = sys.argv[1:]
    if len(words) != 1 or words[0] in ("-h", "--help"):
        sys.exit(print(__doc__))
    if not os.path.isfile(words[0]):
        sys.exit(
            f"There is no file {words[0]!r} here. Run the program without words for help."
        )
    if not words[0].lower().endswith(".obj") and not shutil.which("ffmpeg"):
        sys.exit("For POINT this program needs ffmpeg, a free program: https://ffmpeg.org")
    main(words[0])
