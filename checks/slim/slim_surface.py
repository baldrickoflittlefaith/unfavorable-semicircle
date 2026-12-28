"""Tests the surface that the wiki has read from the four videos of SLIM, against the videos
themselves. Written to be read.

    python3 slim_surface.py FOLDER       the folder holds the videos SLIM 0, 1, 2 and 3
    python3 slim_surface.py download     fetches them (36 MB) from the Internet Archive first

It needs the small file slim_surface.obj beside it: 4,710 squares with 4,035 corners. That is the
result to be tested. 3D programs open the file.

THE IDEA. Each frame of SLIM is one plain colour and stands for one corner of a small square;
three frames in a row are three corners of one square. The colours do not say WHERE a corner is.
But a corner that belongs to several squares is sent several times, and within one passage through
the list always in the same colour. So the colours say WHICH corners are the same, and that is
enough to join the squares.

THE TESTS
  1. Does the surface close? Every side must belong to two squares, which pass it in opposite
     directions. This looks only at the file. CONTROL: two corners exchanged in every tenth
     square.
  2. Do the videos agree? All frames that show one corner by the file must have one colour. The
     list of 14,130 frames is sent about six times ("rounds"), so each round is a test of its own.
     CONTROL: the list moved by some hundreds of frames.
  3. How many corners pass, each taken by itself? A corner passes if its frames are more alike
     than 99 of 100 corners are with a list that was moved. A wrongly joined patch would show
     here.
  4. Does a corner keep its colour in later rounds? In rounds 2 to 5 it has a new one each time.
     In round 6 the colours of round 1 come back, turned as a whole. The turn is measured on half
     of the corners and tested on the other half. CONTROL: the same for the other rounds.

EXPECTED. 1: no open side; control, 1,835. 2: 5 to 10 steps of a colour between two frames of a
corner in every round, and 36 to 41 in the control. 3: 3,230 of 3,232. 4: likeness 0.8 for round 6
and 0.02 at most for the others; the turn is 51 degrees.

LIMIT. The program tests the surface but does not find it. The search is described on the wiki.
Two frames at the start of each video are left out: they do not belong to the list. A tint, which
darkens single colours in part of the frames, is not removed. It causes most of the 5 to 10 steps.
Needs Python 3, numpy and ffmpeg.
"""

import collections
import hashlib
import os
import shutil
import subprocess
import sys
import urllib.parse
import urllib.request

import numpy as np

SURFACE = "slim_surface.obj"
SURPLUS = 2  # frames at the start of each video that are not in the list
SENT = [0, 1, 3]  # which corners of a square its three frames show; 2 is never sent
ADDRESS = "https://archive.org/download/unfavorablesemicircle_201912/youtube2/"
VIDEOS = {
    "\u2650SLIM 0-TZzDa-e1nJs.webm": "ac5bc1bc2d264914b276870ec25b95897146f323",
    "\u2650SLIM 1-7aTUD2s0lDA.webm": "16ed954714d646ae9dcf92a0ec425adbddca971e",
    "\u2650SLIM 2-lIx4kwmklU4.webm": "e4ec49d0f6a001da9cb5798d1f18075b23fd6288",
    "\u2650SLIM 3-DezMGw0g5W0.webm": "40d9c00c16f99a6f589de6eba13bee0390cc1d35",
}


# ------------------------------------------------ Reading


def read_squares():
    """Returns the squares as rows of four corner numbers, in the order of the list."""
    if not os.path.isfile(SURFACE):
        sys.exit(f"{SURFACE} is not in this folder. It is on the same page as this program.")
    with open(SURFACE) as file:
        return np.array([line.split()[1:] for line in file if line.startswith("f ")], int) - 1


def frame_colours(video):
    """One colour for each frame, the average of the whole picture."""
    pixels = subprocess.run(
        [
            "ffmpeg",
            "-nostdin",
            "-v",
            "error",
            "-i",
            video,
            "-map",
            "0:v:0",
            "-fps_mode",
            "passthrough",
            "-vf",
            "scale=8:8:flags=area+accurate_rnd+full_chroma_int",
            "-pix_fmt",
            "rgb24",
            "-f",
            "rawvideo",
            "-",
        ],
        stdout=subprocess.PIPE,
    ).stdout
    if not pixels:
        sys.exit(f"ffmpeg could not read {video!r}.")
    return np.frombuffer(pixels, np.uint8).reshape(-1, 64, 3).mean(axis=1)


def read_the_list(folder):
    parts = []
    for number in range(4):
        names = [
            name
            for name in os.listdir(folder)
            if f"SLIM {number}" in name and not name.endswith((".part", ".obj", ".png"))
        ]
        if not names:
            sys.exit(f"SLIM {number} is not in the folder {folder!r}. All four videos are needed.")
        colours = frame_colours(os.path.join(folder, names[0]))
        print(f"read SLIM {number}, {len(colours):,} frames", flush=True)
        parts.append(colours[SURPLUS:])
    return np.concatenate(parts)


# ------------------------------------------------ Test 1: the surface closes


def open_sides(squares):
    """Counts the sides, passed in one direction, that no other square passes in the other
    direction."""
    start, end = squares.ravel(), np.roll(squares, -1, axis=1).ravel()
    passed = collections.Counter(zip(start.tolist(), end.tolist()))
    return sum(max(0, times - passed[b, a]) for (a, b), times in passed.items())


def test_closing(squares):
    print("\n1. DOES THE SURFACE CLOSE?")
    print(
        f"   {len(squares):,} squares with {len(np.unique(squares)):,} corners; "
        f"sides without a partner: {open_sides(squares)} of {squares.size:,}"
    )
    chance = np.random.default_rng(0)
    damaged = squares.copy()
    rows = chance.permutation(len(squares))[: len(squares) // 10]
    damaged[rows, 1] = damaged[np.roll(rows, 1), 1]
    print(f"   CONTROL, a corner exchanged in every tenth square: {open_sides(damaged):,}")


# ------------------------------------------------ Tests 2 and 3: the frames agree


def pairs_of_one_corner(corner_of_place):
    """All pairs of places in the list that show the same corner, and which corner it is."""
    places = collections.defaultdict(list)
    for place, corner in enumerate(corner_of_place.tolist()):
        places[corner].append(place)
    rows = [
        (a, b, corner)
        for corner, all_of_it in places.items()
        for i, b in enumerate(all_of_it)
        for a in all_of_it[:i]
    ]
    return np.array(rows).T


def distances(colours, one, other, first_frame):
    """How far apart the colours of the pairs are in the round that begins at `first_frame`. The
    last round is not complete: pairs after the end of the videos are left out (NaN)."""
    inside = (np.maximum(one, other) + first_frame) < len(colours)
    apart = np.full(len(one), np.nan)
    apart[inside] = np.linalg.norm(
        colours[one[inside] + first_frame] - colours[other[inside] + first_frame], axis=1
    )
    return apart


def test_the_rounds(colours, one, other, length):
    print(
        "\n2. DO THE FRAMES OF ONE CORNER HAVE ONE COLOUR?   "
        "typical distance, in steps of a colour"
    )
    print("   round     list at its place     CONTROL, list moved by 401 frames")
    for number in range(-(-len(colours) // length)):
        right, moved = (distances(colours, one, other, number * length + by) for by in (0, 401))
        print(f"   {number + 1:3}  {np.nanmedian(right):16.1f}  {np.nanmedian(moved):22.1f}")


def spread_of_each_corner(colours, one, other, corner, length, moved_by):
    """For each corner: the median distance of its pairs over the first five rounds."""
    apart = np.stack(
        [distances(colours, one, other, number * length + moved_by) for number in range(5)]
    )
    return {c: np.median(apart[:, corner == c]) for c in np.unique(corner)}


def test_each_corner(colours, one, other, corner, length):
    """Only corners that are sent three times or more have enough pairs, three at least."""
    names, count = np.unique(corner, return_counts=True)
    often = np.isin(corner, names[count >= 3])
    one, other, corner = one[often], other[often], corner[often]
    moved = np.concatenate(
        [
            list(spread_of_each_corner(colours, one, other, corner, length, by).values())
            for by in (401, 1301, 2801)
        ]
    )
    limit = np.percentile(moved, 1)
    spread = np.array(list(spread_of_each_corner(colours, one, other, corner, length, 0).values()))
    print("\n3. HOW MANY CORNERS PASS, EACH BY ITSELF?")
    print(
        f"   {np.sum(spread < limit):,} of {len(spread):,} corners that are sent "
        "three times or more. "
        f"The limit is {limit:.1f} steps;\n   CONTROL: 1% of the corners pass with a moved list"
    )


# ------------------------------------------------ Test 4: from round to round


def best_turn(one, other):
    """The turn that brings the points of `one` nearest to those of `other` (Procrustes method)."""
    u, _, vt = np.linalg.svd(one.T @ other)
    handed = np.diag([1, 1, np.sign(np.linalg.det(u @ vt))])  # a turn, never a mirror image
    return u @ handed @ vt


def test_the_turn(colours, corner_of_place, length):
    print("\n4. DO THE COLOURS OF ROUND 1 COME BACK?")
    print("   round   likeness as sent   after the best turn   angle of the turn")
    half = corner_of_place % 2 == 0  # corners with even numbers measure the turn
    first = colours[:length]
    for number in range(1, 6):
        later = colours[number * length : (number + 1) * length]
        a, b = first[: len(later)], later
        fit, test = half[: len(later)], ~half[: len(later)]
        a, b = a - a[fit].mean(axis=0), b - b[fit].mean(axis=0)
        turn = best_turn(a[fit], b[fit])
        as_sent = np.corrcoef(a[test].ravel(), b[test].ravel())[0, 1]
        turned = np.corrcoef((a[test] @ turn).ravel(), b[test].ravel())[0, 1]
        angle = np.degrees(np.arccos((np.trace(turn) - 1) / 2))
        print(f"   {number + 1:3} {as_sent:15.2f} {turned:20.2f} {angle:17.0f} degrees")


def main(folder):
    squares = read_squares()
    colours = read_the_list(folder)
    corner_of_place = squares[:, SENT].ravel()  # the corner that each frame of a round shows
    length = len(corner_of_place)
    one, other, corner = pairs_of_one_corner(corner_of_place)
    test_closing(squares)
    test_the_rounds(colours, one, other, length)
    test_each_corner(colours, one, other, corner, length)
    test_the_turn(colours, corner_of_place, length)
    print(
        "\nIf the frames of a corner are much more alike than with a moved list, "
        "the videos send this surface."
        "\nThe order of its squares is tested by box_order.py."
    )


def download():
    for name, sha1 in VIDEOS.items():
        if not os.path.exists(name):
            address = ADDRESS + urllib.parse.quote(name)
            print("downloading", address, flush=True)
            try:
                urllib.request.urlretrieve(address, name + ".part")
            except OSError as error:
                sys.exit(
                    f"The download failed: {error}\nThe file can be saved by hand from there."
                )
            os.rename(name + ".part", name)
        with open(name, "rb") as file:
            if hashlib.file_digest(file, "sha1").hexdigest() != sha1:
                sys.exit(f"{name} is not the file expected. Delete it and try again.")
    return "."


if __name__ == "__main__":
    words = sys.argv[1:]
    if len(words) != 1 or words[0] in ("-h", "--help"):
        sys.exit(print(__doc__))
    if not shutil.which("ffmpeg"):
        sys.exit(
            "This program needs ffmpeg, a free program that decodes videos: https://ffmpeg.org"
        )
    if words[0] != "download" and not os.path.isdir(words[0]):
        sys.exit(f"There is no folder {words[0]!r}. Run the program without words for help.")
    main(download() if words[0] == "download" else words[0])
