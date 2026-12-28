"""Shows that the end of the list of POINT is missing, and how much. Written to be read.

    python3 point_end.py POINT_composite.full.png point-surface.obj

The picture, made by the community, holds the 44 colors of each of the 5,819 clips. The second
file is a result of this wiki: the 2,672 larger faces of the model, the last five of them calculated
and not sent. It is tested here and not taken on trust.

BACKGROUND. The colors are places in space and draw the faces of a 3D model. A small face takes six
colors, and 16 small faces make one larger face (point_shape.py and blender_squares.py show this).
A larger face therefore takes 96 colors.

WHAT IT SHOWS
  1. The list stops inside a face. If it were complete, its length would be a multiple of 96, and
     at least one of 6.
  2. The surface in the file is the one that was sent. Blender's tool Subdivision Surface divides a
     larger face by a published rule (Catmull and Clark, 1978). The program applies it twice to the
     file and compares five points of each larger face with the colors: its middle and the middles
     of its four quarters. The file does not say with which quarter a face begins, so the best of
     the four is taken. CONTROL: each face compared with the colors of the next one, with the same
     choice.
  3. The faces that were sent leave holes. In a closed surface every side belongs to an even number
     of faces. The sides that do not are counted, once for the 2,667 faces sent and once for all.
     CONTROL: any other five faces left out.
  4. The number of colors sent is a square number, the largest that fits into the complete list.
     How many of the lengths from 5,000 to 5,830 clips are square numbers too?

EXPECTED. 256,036 colors are 2,667 larger faces and 4 colors more, so the list stops inside a
face. The file agrees with the colors to 1.1 levels in the middle case, and 97% of the points
within 2; control 11.5 levels and 1%. The faces sent leave 20 open sides, and with the last five
none is left; control, 38 to 40. The complete list has 256,512 colors, 11 clips more. Of 831
numbers of clips two give a square, 5,324 and 5,819.

WHAT REMAINS OPEN. That the list was cut in order to fill a square picture is an inference from 4.
A separate piece of the model of which nothing was sent would leave no hole, so the complete list
could be longer than calculated.

Needs Python 3, numpy and Pillow.
"""
import math
import os
import sys
from collections import defaultdict

import numpy as np
from PIL import Image

CLIPS = 5819                                           # numbers 0 to 5818
COLOURS = 44                                           # of a clip
SMALL = 6                                              # colours of a small face
LARGER = 16 * SMALL
# Where the five points stand among the 16 x 4 corners of the small faces in Blender's order: the
# first corner of the first small face is the middle of the larger one, and in each quarter of
# four small faces the third corner of the first is the middle of the quarter.
MIDDLES = [0] + [16 * quarter + 2 for quarter in range(4)]


def read_picture(name):
    pixels = np.asarray(Image.open(name).convert("RGBA")).reshape(-1, 4)[:CLIPS * COLOURS]
    colours = pixels[:, :3].astype(float)
    colours[pixels[:, 3] == 0] = np.nan                # the 15 clips that nobody saved
    return colours


def read_surface(name):
    corners, faces = [], []
    with open(name, encoding="utf-8") as file:
        for line in file:
            if line.startswith("v "):
                corners.append([float(word) for word in line.split()[1:]])
            elif line.startswith("f "):
                faces.append([int(word) - 1 for word in line.split()[1:]])
    return np.array(corners), np.array(faces)


def sides(faces):
    """The faces on each side. A side is a pair of corners, in either direction."""
    table = defaultdict(list)
    for number, face in enumerate(faces.tolist()):
        for one, other in zip(face, face[1:] + face[:1]):
            table[min(one, other), max(one, other)].append(number)
    return table


def subdivide(corners, faces):
    """The rule of Catmull and Clark. Each face becomes four; quarter k holds corner k."""
    middles = corners[faces].mean(axis=1)
    table = sides(faces)
    number = {side: k for k, side in enumerate(table)}
    on_sides = np.array([np.concatenate([corners[list(side)], middles[near]]).mean(axis=0)
                         for side, near in table.items()])
    moved = corners.copy()
    faces_at, sides_at = defaultdict(list), defaultdict(list)
    for k, face in enumerate(faces.tolist()):
        for corner in face:
            faces_at[corner].append(k)
    for side in table:
        for corner in side:
            sides_at[corner].append(corners[list(side)].mean(axis=0))
    for corner, near in faces_at.items():
        count = len(sides_at[corner])
        moved[corner] = (middles[near].mean(axis=0) + 2 * np.mean(sides_at[corner], axis=0)
                         + (count - 3) * corners[corner]) / count
    new, first_side, first_middle = [], len(corners), len(corners) + len(table)
    for k, face in enumerate(faces.tolist()):
        around = [first_side + number[min(a, b), max(a, b)]
                  for a, b in zip(face, face[1:] + face[:1])]
        new += [[first_middle + k, around[q - 1], face[q], around[q]] for q in range(4)]
    return np.concatenate([moved, on_sides, middles]), np.array(new)


def test_surface(colours, corners, faces, sent):
    points, quarters = subdivide(corners, faces)
    middle_of_face = len(points) - len(faces) + np.arange(len(faces))
    finer, _ = subdivide(points, quarters)
    of_quarters = finer[len(finer) - len(quarters):].reshape(-1, 4, 3)
    calculated = np.concatenate([finer[middle_of_face][:, None], of_quarters], axis=1)[:sent]
    small = colours[:sent * LARGER].reshape(-1, 16, SMALL, 3)[:, :, [0, 1, 2, 4]]
    seen = small.reshape(sent, 64, 3)[:, MIDDLES]
    for name, moved in (("in place", 0), ("CONTROL, the next face", 1)):
        starts = []
        for start in range(4):                         # with which quarter a face begins
            turned = np.concatenate([calculated[:, :1], np.roll(calculated[:, 1:], start, 1)], 1)
            starts.append(np.linalg.norm(turned[:sent - moved] - seen[moved:], axis=2))
        starts = np.array(starts)
        best = np.nansum(starts, axis=2)
        apart = starts[best.argmin(axis=0), np.arange(sent - moved)]
        known = apart[np.isfinite(apart)]
        print(f"   {name:24s} {np.median(known):5.2f} levels apart in the middle case; "
              f"{(known < 2).mean():.1%} of {len(known):,} points within 2")


def open_sides(faces):
    return [side for side, near in sides(faces).items() if len(near) % 2]


def main(picture, surface):
    colours = read_picture(picture)
    total = len(colours)
    sent, rest = divmod(total, LARGER)
    print(f"1. {total:,} colors = {sent:,} larger faces of {LARGER} and {rest} colors more")
    print(f"   The last small face has {total % SMALL} of its {SMALL} colors. At least "
          f"{LARGER - rest} colors are missing, {math.ceil((LARGER - rest) / COLOURS)} clips")

    corners, faces = read_surface(surface)
    print(f"\n2. THE FILE, {len(faces):,} larger faces, COMPARED WITH THE COLORS")
    test_surface(colours, corners, faces, sent)

    print("\n3. OPEN SIDES")
    holes = open_sides(faces[:sent])
    print(f"   the {sent:,} faces sent: {len(holes)}")
    print(f"   with the {len(faces) - sent} last ones: {len(open_sides(faces))}")
    chance = np.random.default_rng(1)
    others = []
    for _ in range(200):
        kept = np.ones(len(faces), bool)
        kept[chance.choice(sent, len(faces) - sent, replace=False)] = False
        others.append(len(open_sides(faces[kept][:-(len(faces) - sent)])))
    print(f"   CONTROL, five others also left out, 200 times: {min(others)} to {max(others)}")

    whole = len(faces) * LARGER
    side = math.isqrt(whole)
    print(f"\n4. The complete list has {whole:,} colors, {math.ceil(whole / COLOURS):,} clips, "
          f"{math.ceil(whole / COLOURS) - CLIPS} more than were sent")
    print(f"   The largest square in it is {side} x {side} = {side * side:,}. Sent: {total:,}")
    square = [n for n in range(5000, 5831) if math.isqrt(n * COLOURS) ** 2 == n * COLOURS]
    print(f"   Of 831 numbers of clips, these give a square: {square}")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    for path in sys.argv[1:]:
        if not os.path.isfile(path):
            sys.exit(f"There is no file {path!r} here. Without arguments the program prints help.")
    main(*sys.argv[1:])
