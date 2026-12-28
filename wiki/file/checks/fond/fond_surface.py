"""Tests whether one of the two patterns of FOND is a 3D surface, listed in the order of the tool
"Remesh" of the 3D program Blender. Written to be read.

    python3 fond_surface.py "FOND 0-3a9LSIXuKNc.webm" "FOND 1-Jbz7Ayc_zVs.webm" ... "FOND 7-..."

THE IDEA. Red, green and blue are read as a place in space. In FOND a second pattern has changed the
brightness of the colors, so the distance from black is lost. The direction from black is kept, as
the proportion of the three numbers. A square of a surface, cut into two triangles, takes six
colors in a row: corners 1, 2, 3 and 3, 4, 1.

THE TESTS
  1. SIXES. Colors 3 and 4 of a group are then one corner, and so are 6 and 1. Their directions
     should agree better than those of other neighbors. CONTROL: groups begun one to five
     colors later.
  2. THE ORDER. Remesh puts the object into a cube, here of 64 x 64 x 64 boxes, and sets one square
     on each edge of a box that the surface crosses. It visits the edges box by box, in an order
     fixed by its published source code (octree.cpp); edge_numbers() below follows it. Each square
     of FOND lies somewhere on a known ray from black, and the ray passes about 200 edges. From each
     ray at most one edge may be chosen. The program finds the longest chain of squares whose edge
     numbers always rise. In the right order nearly all squares fit into it.
     CONTROLS: the same squares backward and in random order; the 47 other ways to arrange the
     three directions of space; and a plain order of the boxes. All may choose among as many edges.

GIVEN. The place of black in the cube, in boxes. This project fitted it on FOND 0 to 3. The test
uses FOND 4 to 7 only.

EXPECTED. Colors 3 and 4, and 6 and 1, differ by 0.25 degrees, the other neighbors by 0.7 to 0.8;
groups begun later have no such two places. 93% of the 3,245 squares of FOND 4 to 7 fit into one
rising chain. Controls: backward 38%, in random order 26%, plain boxes 65%, the best of 47 other
arrangements 69%.

LIMIT. This shows the order. That Blender made the list is very likely, because no other program
with these tables is known. The upright lines, the second pattern, are not tested here.

Needs Python 3, numpy, ffmpeg, and video_steps.py in the same folder. Takes about a minute.
"""
import itertools
import sys
from bisect import bisect_left

import numpy as np

from video_steps import check_files, colours

HELD = 7.5                                             # frames for one colour
PIXELS = 5700                                          # colours in a video
DARK = 12                                              # below this a colour has no clear direction
HALVINGS = 6
BLACK = (1.25, 1.5, 1.4)                               # its place in the cube, in boxes
REACH = 0.5                                            # how near a ray must pass to an edge


# ------------------------------------------------ The order of Remesh. The tables are Blender's

FACES_IN_A_BOX = ((0, 4, 0), (1, 5, 0), (2, 6, 0), (3, 7, 0), (0, 2, 1), (4, 6, 1), (1, 3, 1),
                  (5, 7, 1), (0, 1, 2), (2, 3, 2), (4, 5, 2), (6, 7, 2))
EDGES_IN_A_BOX = ((0, 1, 2, 3, 0), (4, 5, 6, 7, 0), (0, 4, 1, 5, 1), (2, 6, 3, 7, 1),
                  (0, 2, 4, 6, 2), (1, 3, 5, 7, 2))
FACES_IN_A_FACE = (((4, 0, 0), (5, 1, 0), (6, 2, 0), (7, 3, 0)),
                   ((2, 0, 1), (6, 4, 1), (3, 1, 1), (7, 5, 1)),
                   ((1, 0, 2), (3, 2, 2), (5, 4, 2), (7, 6, 2)))
EDGES_IN_A_FACE = (((1, 4, 0, 5, 1, 1), (1, 6, 2, 7, 3, 1), (0, 4, 6, 0, 2, 2), (0, 5, 7, 1, 3, 2)),
                   ((0, 2, 3, 0, 1, 0), (0, 6, 7, 4, 5, 0), (1, 2, 0, 6, 4, 2), (1, 3, 1, 7, 5, 2)),
                   ((1, 1, 0, 3, 2, 0), (1, 5, 4, 7, 6, 0), (0, 1, 5, 0, 4, 1), (0, 3, 7, 2, 6, 1)))
EDGES_IN_AN_EDGE = (((3, 2, 1, 0, 0), (7, 6, 5, 4, 0)), ((5, 1, 4, 0, 1), (7, 3, 6, 2, 1)),
                    ((6, 4, 2, 0, 2), (7, 5, 3, 1, 2)))
SIDES = ((0, 0, 1, 1), (0, 1, 0, 1))


def edge_numbers(halvings):
    """The number of each edge in the order of Remesh, as a table [direction, x, y, z] for the edge
    that starts at the corner x, y, z. The outer walls of the cube have no edges: -1."""
    size = 2 ** halvings
    table = np.full((3, size, size, size), -1, np.int64)
    count = 0

    def part(box, which):                              # one of the eight smaller boxes of a box
        x, y, z = box
        return 2 * x + (which >> 2 & 1), 2 * y + (which >> 1 & 1), 2 * z + (which & 1)

    def edge(boxes, level, direction):                 # an edge between four boxes
        nonlocal count
        if level == 0:
            table[(direction, *boxes[3])] = count
            count += 1
            return
        for a, b, c, d, turn in EDGES_IN_AN_EDGE[direction]:
            edge((part(boxes[0], a), part(boxes[1], b), part(boxes[2], c), part(boxes[3], d)),
                 level - 1, turn)

    def face(boxes, level, direction):                 # a face between two boxes
        if level == 0:
            return
        for a, b, turn in FACES_IN_A_FACE[direction]:
            face((part(boxes[0], a), part(boxes[1], b)), level - 1, turn)
        for side, *four, turn in EDGES_IN_A_FACE[direction]:
            edge([part(boxes[SIDES[side][k]], four[k]) for k in range(4)], level - 1, turn)

    def inside(box, level):
        if level == 0:
            return
        for which in range(8):
            inside(part(box, which), level - 1)
        for a, b, turn in FACES_IN_A_BOX:
            face((part(box, a), part(box, b)), level - 1, turn)
        for *four, turn in EDGES_IN_A_BOX:
            edge([part(box, which) for which in four], level - 1, turn)

    inside((0, 0, 0), halvings)
    return table


def plain_boxes(numbers):
    """Box by box, without the rule for the squares on the cuts."""
    direction, *place = np.indices(numbers.shape)
    order = sum((place[0] >> bit & 1) * 4 + (place[1] >> bit & 1) * 2 + (place[2] >> bit & 1)
                << 3 * bit for bit in range(HALVINGS)) * 3 + direction
    return np.where(numbers < 0, -1, order)


# ------------------------------------------------ The squares of FOND

def read_directions(videos):
    """The direction from black of each color, and nothing for a dark one."""
    kept = []
    for video in videos:
        frames = colours(video)
        first = (np.arange(PIXELS) * HELD).astype(int) + 2
        kept.append(np.median([frames[first + k] for k in range(5)], axis=0))
    points = np.concatenate(kept)
    points[(points < DARK).any(axis=1)] = np.nan
    return points / np.linalg.norm(points, axis=1, keepdims=True)


def middle_angles(directions, begin):
    """The middle angle, in degrees, between neighbors in the group, from 1-2 to 6-1."""
    groups = directions[begin:]
    groups = groups[:len(groups) // 6 * 6].reshape(-1, 6, 3)
    along = (groups * np.roll(groups, -1, axis=1)).sum(axis=2)
    return np.nanmedian(np.degrees(np.arccos(np.clip(along, -1, 1))), axis=0)


def rays_of_squares(directions):
    """The direction of the middle of each square, from the two diagonals that are known."""
    one, two, three, four, five, six = directions.reshape(-1, 6, 3).transpose(1, 0, 2)

    def mean(some):
        some = np.stack(some)
        known = np.isfinite(some[..., :1])
        return np.where(known, some, 0).sum(axis=0) / np.where(known.any(axis=0),
                                                               known.sum(axis=0), np.nan)
    ray = mean([mean([one, six]) + mean([three, four]), two + five])
    ray /= np.linalg.norm(ray, axis=1, keepdims=True)
    return ray[np.isfinite(ray[:, 0])]


# ------------------------------------------------ The longest rising chain

def edges_on_rays(rays, black, numbers):
    """For each ray the numbers of the edges whose middle it passes, from high to low."""
    size, rows = numbers.shape[1], np.arange(len(rays))
    main = rays.argmax(axis=1)                         # each ray is followed along its main axis
    others = [(main + 1) % 3, (main + 2) % 3]
    which, found = [], []
    for direction, layer in itertools.product(range(3), range(size)):
        # An edge runs from a corner x, y, z one box along its direction. Its middle:
        middle = np.where(np.arange(3) == direction, 0.5, 1.0)
        height = layer + middle[main] - black[main]
        with np.errstate(divide="ignore", invalid="ignore"):
            steps = height / rays[rows, main]
        near = [np.floor(black[o] + steps * rays[rows, o] - middle[o]) for o in others]
        for move in itertools.product((0, 1), repeat=2):
            box = np.empty((len(rays), 3), int)
            box[rows, main] = layer
            for o, start, more in zip(others, near, move):
                box[rows, o] = start + more
            place = box + middle - black
            along = (place * rays).sum(axis=1)
            good = ((height > 0) & (along > 0) & (box >= 0).all(axis=1) & (box < size).all(axis=1)
                    & ((place ** 2).sum(axis=1) - along ** 2 <= REACH ** 2))
            corner = box[good] + (np.arange(3) != direction)
            inside = (corner < size).all(axis=1)
            number = numbers[(direction, *corner[inside].T)]
            which.append(np.flatnonzero(good)[inside][number >= 0])
            found.append(number[number >= 0])
    which, found = np.concatenate(which), np.concatenate(found)
    order = np.lexsort((-found, which))
    return np.split(found[order], np.cumsum(np.bincount(which, minlength=len(rays)))[:-1])


def longest_chain(choices):
    """How many squares can be put on edges with rising numbers, at most one edge each."""
    ends = []
    for numbers in choices:
        for number in numbers.tolist():                # from high to low, so only one can count
            place = bisect_left(ends, number)
            ends[place:place + 1] = [number]
    return len(ends)


def other_arrangements(rays, black, numbers):
    for axes in itertools.permutations(range(3)):
        for turned in itertools.product((False, True), repeat=3):
            if axes == (0, 1, 2) and not any(turned):
                continue
            table = numbers
            for axis in np.flatnonzero(turned):
                # A corner at x is one box further from the other end, except along the edge
                table = np.stack([np.roll(np.flip(table[d], axis), int(d != axis), axis)
                                  for d in range(3)])
            choices = edges_on_rays(rays[:, axes], black[list(axes)], table)
            yield longest_chain(choices) / len(rays)


def main(videos):
    directions = read_directions(videos)
    tested = directions[len(directions) // 2:]
    print("1. SIXES: middle angle in degrees between neighbors, FOND 4 to 7")
    print("   groups begin       1-2   2-3   3-4   4-5   5-6   6-1")
    for begin in range(6):
        name = "with color 1" if begin == 0 else f"{begin} later, CONTROL"
        print(f"   {name:17s}" + "".join(f"{a:6.2f}" for a in middle_angles(tested, begin)))

    black, numbers = np.array(BLACK), edge_numbers(HALVINGS)
    rays = rays_of_squares(tested)
    choices = edges_on_rays(rays, black, numbers)
    print(f"\n2. THE ORDER: {len(rays):,} squares, {np.mean([len(c) for c in choices]):.0f} edges "
          "on a ray. Share in one rising chain")
    chance = np.random.default_rng(1)

    def show(name, some):
        print(f"   {name:32s} {longest_chain(some) / len(rays):.1%}", flush=True)
    show("order of Remesh", choices)
    show("CONTROL, squares backward", choices[::-1])
    show("CONTROL, squares in random order", [choices[k] for k in chance.permutation(len(rays))])
    show("CONTROL, plain order of the boxes", edges_on_rays(rays, black, plain_boxes(numbers)))
    shares = list(other_arrangements(rays, black, numbers))
    print(f"   CONTROL, {len(shares)} other arrangements   {max(shares):.1%} at most")


if __name__ == "__main__":
    if len(sys.argv) != 9:
        sys.exit(__doc__)
    check_files(sys.argv[1:])
    main(sys.argv[1:])
