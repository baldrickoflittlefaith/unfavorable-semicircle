"""Tests whether the video BREADTH 1 is the list of faces that Blender makes in nine steps, and
whether other random selections would do as well. Written to be read.

    python3 breadth_check.py VIDEO                BREADTH 1, or BREADTH 0
    python3 breadth_check.py                      BREADTH 1, downloaded (62 MB) if it is not there
    python3 breadth_check.py start noise.c        only calculates RANDOM_START below, from Blender's
                                                  source code

Needs Python 3, numpy, ffmpeg, and the small file breadth_cube.txt in the same folder. Blender is
not needed.

breadth_cube.txt is the model after step 1, a cube whose faces were divided three times: 386
corners. Blender 2.79b wrote it with the program tools/repeat/breadth_blender.py of this project,
which makes the file again. Steps 2 to 9 are calculated here, with Blender's own random numbers and
order of edges. The steps are listed on the wiki's page about BREADTH.

WHERE THE CONSTANTS COME FROM
  AXIS          measured on 60,000 frames of BREADTH 1, before the steps in Blender were known
  102 for 90    102 corners fill 90 frames, so 12 are left out; seen from the pairs of equal frames
  CLAMP, SHRINK, UNIT and REGIONS   FITTED to the first half of the edges after the replaced hues.
                Nothing outside the videos supports these numbers
  EXTRA         corner 113 has the random number 0.638 with seed 1, so that Blender keeps it, but it
                is missing in the videos. The reason is NOT KNOWN. It is taken out here
  RANDOM_START  from the source code of Blender:
      https://raw.githubusercontent.com/blender/blender/v2.79b/source/blender/blenlib/intern/noise.c
                and rand.c in the same folder
The three seeds 1, 2 and 4 were found from the videos.

TWO FIGURES. "in order" is the share of the video's edges that stand in the calculated order. It does
not see edges that are calculated but missing in the video. "surplus" counts these: of the calculated
edges, from the first to the last that BREADTH 1 needs, the share that is paired with no edge of the
video in that order. Step 8, the deleted regions, is tested by the second figure only.

EXPECTED: 96.2% in order. CONTROL: each of the seven other seeds from 1 to 8 in each of the three
selections, 9% to 29%. If corner 113 is kept, 12%.
Surplus: 4.2%. CONTROL: 76% without step 8, which leaves the first figure at 96.2%; 71% or more with
every other seed.
"""

import bisect
import hashlib
import os
import re
import shutil
import socket
import subprocess
import sys
import urllib.parse
import urllib.request
from collections import Counter

import numpy as np

if "-h" in sys.argv or "--help" in sys.argv:
    sys.exit(print(__doc__))

socket.setdefaulttimeout(120)  # a download that is silent for this many seconds is given up
if not shutil.which("ffmpeg"):
    sys.exit("This program needs ffmpeg, a free program that decodes videos: https://ffmpeg.org")

ITEM = "https://archive.org/download/unfavorablesemicircle_201912/"
PATH = "youtube2/\u2650BREADTH 1-YjNPCIEXtEU.webm"
CHECKSUM = "9522833cf65f081026941ba166df130b883452df"  # SHA-1, as the archive states it
EXTRA = 113  # step 2: one more corner deleted, see above
CLAMP = 0.16886502  # step 3: how near a second corner must stay, see edges_of_two_layers()
AXIS = (111.2, 107.0)  # red and green of the axis of the last turn
UNIT = 20.99  # levels of colour in one unit of Blender
SHRINK = 0.56570718  # the scaling in step 7
STEPS = 16  # steps in a full turn
REGIONS = [  # step 8, corners deleted by hand: from x, to x, from y, to y
    (-1.65262539, 8.59219099, -10.35761584, 95),
    (-95, 95, 2.67386598, 4.98458704),
    (38.27259109, 47.69297527, -78, 78),
    (-95, 95, -22.6, -21.8),
]
# Where the random numbers of Blender 2.7 start for the seeds 1 to 8, see random_start()
RANDOM_START = {
    1: 1707707254,
    2: 1542441363,
    3: 1391943494,
    4: 863046735,
    5: 1306930830,
    6: 1203206575,
    7: 742126910,
    8: 1898909611,
}


def fetch(address, name):
    """Downloads one file. If that fails, the address is printed, so that the file can be saved by
    hand."""
    try:
        urllib.request.urlretrieve(address, name + ".part")
    except OSError as error:
        sys.exit(
            f"The download of {name} failed: {error}\nIts address is {address}\n"
            f"Start the program again later, or save the file in this folder "
            f"under the name {name}."
        )
    os.rename(name + ".part", name)


def download():
    name = os.path.basename(PATH)
    if not os.path.exists(name):
        print(f"downloading {name}, 62 MB", flush=True)
        fetch(ITEM + urllib.parse.quote(PATH), name)
    with open(name, "rb") as file:
        if hashlib.sha1(file.read()).hexdigest() != CHECKSUM:
            sys.exit(f"{name} is not the file expected. Delete it and try again.")
    return name


def frame_colours(video):
    """The mean colour of each frame."""
    ffmpeg = subprocess.Popen(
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
            "scale=50:50",
            "-pix_fmt",
            "rgb24",
            "-f",
            "rawvideo",
            "-",
        ],
        stdout=subprocess.PIPE,
    )
    colours = []
    while block := ffmpeg.stdout.read(50 * 50 * 3 * 1000):  # 1,000 frames at a time
        colours.append(np.frombuffer(block, np.uint8).reshape(-1, 2500, 3).mean(axis=1))
    return np.concatenate(colours)


# ------------------------------------------------------------------ What the video sends


def turn_about_blue(points, angle):
    cos, sin = np.cos(angle), np.sin(angle)
    x, y, z = points.T
    return np.stack([cos * x - sin * y, sin * x + cos * y, z], axis=1)


def edges_sent(colours):
    """The edges that were given the last turn. A face is sent as its corners 1 2 3 3 4 1. Corners
    1 and 2 are the two ends of an edge at one step of the turn, corners 4 and 3 the same two ends
    one step later. Every frame is turned back to step 0, and the 32 positions of each end are
    averaged."""
    entry = (
        102 * np.arange(len(colours)) + 414
    ) // 90  # the place of each frame in the full list of corners
    face = entry // 6
    corner = np.array([0, 1, 2, 2, 3, 0])[entry % 6]
    end = np.array([0, 1, 1, 0])[corner]  # which end of the edge
    later = np.array([0, 0, 1, 1])[corner]  # 1 if it is one step later
    points = colours - np.array([*AXIS, np.median(colours[:, 2])])

    best = None
    for first in range(STEPS):  # at which face does a ring of 16 begin?
        since = face - first
        used = since >= 0
        edge = since[used] // STEPS
        which = 2 * edge + end[used]  # one number for each end of each edge
        count = 2 * (edge.max() + 1)
        back = turn_about_blue(
            points[used], -2 * np.pi * (since[used] % STEPS + later[used]) / STEPS
        )
        frames = np.maximum(np.bincount(which, minlength=count), 1)
        mean = (
            np.stack([np.bincount(which, back[:, i], count) for i in range(3)], axis=1)
            / frames[:, None]
        )
        squares = np.bincount(which // 2, ((back - mean[which]) ** 2).sum(axis=1), count // 2)
        error = np.sqrt(squares / np.maximum(np.bincount(which // 2, minlength=count // 2), 1))
        if (
            best is None or np.median(error) < best[0]
        ):  # the right beginning leaves the least error
            best = (np.median(error), first, mean.reshape(-1, 2, 3), error)
    typical, first, edges, error = best
    good = error < 5
    print(
        f"a ring begins at face {first + 1}. {len(good)} edges, "
        f"typical error {typical:.1f} levels;"
    )
    print(f"   {good.sum()} of them with an error under 5 levels", flush=True)
    return edges[good]


# ------------------------------------------------------------------ What Blender would make


def random_start(noise_file):
    """RANDOM_START from the table of 512 numbers in Blender's noise.c, by the rule in its rand.c
    (BLI_rng_srandom): the seed is changed twice by a number of the table and one random step."""
    with open(noise_file) as file:
        text = file.read()
    text = text[text.index("hash[512] = {") + 13:]
    table = [int(number, 0) for number in re.findall(r"0x[0-9A-Fa-f]+|\d+", text[:text.index("}")])]
    start = {}
    for seed in range(1, 9):
        number = seed
        for _ in range(2):
            number = (number + table[number & 255]) & 0xFFFFFFFF
            state = (0x5DEECE66D * (number << 16 | 0x330E) + 0xB) & (1 << 48) - 1
            number = state >> 17 & 0xFFFFFFFF
        start[seed] = (number + table[number & 255]) & 0xFFFFFFFF
    return start


def random_numbers(seed, count):
    """The random numbers from 0 to 1 that Blender 2.7 gives for a seed (the drand48 rule)."""
    state = RANDOM_START[seed] << 16 | 0x330E
    numbers = np.empty(count)
    for i in range(count):
        state = (0x5DEECE66D * state + 0xB) & (1 << 48) - 1
        numbers[i] = (state >> 17) / 2**31
    return numbers


def screw(corners, edges, axis):
    """Blender's Screw modifier, a full turn in 16 steps. It lists the corners step by step. Of
    the edges it lists first the old ones, then those along the circle, then the turned copies of
    the old ones."""
    count = len(corners)
    i, j = [(1, 2), (2, 0), (0, 1)][axis]
    turned = []
    for step in range(STEPS):
        cos, sin = np.cos(2 * np.pi * step / STEPS), np.sin(2 * np.pi * step / STEPS)
        copy = corners.copy()
        copy[:, i] = cos * corners[:, i] - sin * corners[:, j]
        copy[:, j] = sin * corners[:, i] + cos * corners[:, j]
        turned.append(copy)
    number = np.arange(STEPS * count)
    around = np.stack([number, (number + count) % (STEPS * count)], axis=1)
    copies = (edges[:, None] + count * np.arange(1, STEPS)[None, :, None]).reshape(-1, 2)
    return np.concatenate(turned), np.concatenate([edges, around, copies])


def read_cube(name):
    with open(name) as file:
        rows = [line.split() for line in file if line[0] in "vef"]
    corners = np.array([row[1:] for row in rows if row[0] == "v"], float)
    edges = np.array([row[1:] for row in rows if row[0] == "e"], int)
    faces = np.array([row[1:] for row in rows if row[0] == "f"], int)
    return corners, edges, faces


def thinned_out(cube, seed, extra):
    """Step 2: corners with a random number under 0.5 are deleted, and with them every edge and
    face that has lost a corner. Those left are numbered anew, in the same order."""
    corners, edges, faces = cube
    keep = random_numbers(seed, len(corners)) >= 0.5
    if extra is not None:
        keep[extra] = False
    number = np.cumsum(keep) - 1
    return (corners[keep], number[edges[keep[edges].all(axis=1)]],
            number[faces[keep[faces].all(axis=1)]])


def two_layers(corners, edges, faces):
    """Step 3, Blender's Solidify with a thickness of 5: every corner gets a second one, 5 units
    away through the middle, or at most its shortest edge / CLAMP. The direction is that of the
    faces at the corner, or of the corner itself if it has no face. Listed are the old edges, their
    copies, and one edge between the layers for each corner at an open side of a face."""
    count = len(corners)
    lengths = np.linalg.norm(corners[edges[:, 0]] - corners[edges[:, 1]], axis=1)
    shortest = np.full(count, np.inf)
    np.minimum.at(shortest, edges.ravel(), np.repeat(lengths, 2))
    outwards, sides = np.zeros((count, 3)), Counter()
    for face in faces:
        a, b, c, d = corners[face]
        upright = np.cross(c - a, d - b)
        upright /= np.linalg.norm(upright)
        for k in range(4):
            here, before, after = corners[face[k]], corners[face[k - 1]], corners[face[(k + 1) % 4]]
            one, two = before - here, after - here
            angle = np.arccos(one @ two / np.linalg.norm(one) / np.linalg.norm(two))
            outwards[face[k]] += upright * angle
            sides[tuple(sorted((int(face[k - 1]), int(face[k]))))] += 1
    alone = ~outwards.any(axis=1)
    outwards[alone] = corners[alone]
    outwards /= np.linalg.norm(outwards, axis=1)[:, None]
    second = corners - outwards * np.minimum(5, shortest / CLAMP)[:, None]
    rim = sorted({corner for side, faces_there in sides.items() if faces_there == 1
                  for corner in side})
    between = np.array([(corner, corner + count) for corner in rim], int).reshape(-1, 2)
    return np.concatenate([corners, second]), np.concatenate([edges, edges + count, between])


def edges_made(cube, seed_2, seed_6, seed_7, extra=EXTRA, regions=REGIONS):
    """Steps 2 to 8: the list of edges that is given the last turn, in levels of colour from the
    middle."""
    corners, edges = two_layers(*thinned_out(cube, seed_2, extra))  # steps 2 and 3
    corners, edges = screw(
        *screw(corners, edges, axis=2), axis=1
    )  # steps 4 and 5: two full turns
    keep = (
        random_numbers(seed_6, len(corners)) >= 0.5
    )  # step 6: those under 50% are selected and deleted
    left = np.flatnonzero(keep)
    chosen = left[
        random_numbers(seed_7, len(left)) < 0.5
    ]  # step 7: half of the rest is drawn together
    middle = corners[chosen].mean(axis=0)
    corners[chosen] = middle + (corners[chosen] - middle) * SHRINK
    corners *= UNIT
    x, y = corners[:, 0], corners[:, 1]
    for from_x, to_x, from_y, to_y in regions:  # step 8
        keep &= ~((x > from_x) & (x < to_x) & (y > from_y) & (y < to_y))
    return corners[edges[keep[edges].all(axis=1)]]  # an edge stays if both its corners stay


# ------------------------------------------------------------------ The comparison


def pairs(some, others):
    """For each of some edges the places in the list of others whose edge lies at the same place:
    both ends within 2 levels, whichever end comes first."""
    both_ways = np.concatenate([others, others[:, ::-1]])
    by_red = np.argsort(both_ways[:, 0, 0])  # sorted by red, so that few need be looked at
    both_ways = both_ways[by_red]
    low = np.searchsorted(both_ways[:, 0, 0], some[:, 0, 0] - 2)
    high = np.searchsorted(both_ways[:, 0, 0], some[:, 0, 0] + 2)
    for edge, a, b in zip(some, low, high):
        is_pair = (((both_ways[a:b] - edge) ** 2).sum(axis=2) < 4).all(axis=1)
        yield set((by_red[a + np.flatnonzero(is_pair)] % len(others)).tolist())


def in_order(sent, made):
    """Returns three shares. In order: the longest run of pairs that rises in both lists (the
    longest increasing subsequence), of the edges sent. Near: the edges sent that have any pair.
    Surplus: the calculated edges that are not in the run, of those between the places where it
    begins and ends. One pair in a hundred is left out at each end of the run, because a single
    chance pair there would move it."""
    last, chain, near = [], [], 0  # chain: (place, the chain before it) for each length of a run
    for places in pairs(sent, made):
        near += len(places) > 0
        for place in sorted(places, reverse=True):
            k = bisect.bisect_left(last, place)
            last[k : k + 1] = [place]
            chain[k : k + 1] = [(place, chain[k - 1] if k else None)]
    run, link = [], chain[-1]
    while link:
        run.append(link[0])
        link = link[1]
    cut = len(run) // 100
    stretch = run[cut] - run[-1 - cut] + 1
    surplus = 1 - (len(run) - 2 * cut) / stretch
    return len(run) / len(sent), near / len(sent), surplus


if sys.argv[1:2] == ["start"] and len(sys.argv) == 3:
    calculated = random_start(sys.argv[2])
    print(*(f"seed {seed}: {start}" for seed, start in calculated.items()), sep="\n")
    print("The same as in this program." if calculated == RANDOM_START else "NOT the same.")
    sys.exit()

CUBE = "breadth_cube.txt"
if not os.path.isfile(CUBE):  # before a long download
    sys.exit(f"{CUBE} is not in this folder. It is on the same page as this program.")
video = sys.argv[1] if len(sys.argv) > 1 else download()
if not os.path.isfile(video):
    sys.exit(f"There is no file {video!r} in this folder. Run the program with -h for help.")
cube = read_cube(CUBE)
numbers = random_numbers(1, len(cube[0]))
print(f"{len(numbers)} corners in the cube. Seed 1 keeps {(numbers >= 0.5).sum()}, corner {EXTRA} "
      f"among them (random number {numbers[EXTRA]:.3f}), which is taken out")
colours = frame_colours(video)
print(len(colours), "frames", flush=True)
sent = edges_sent(colours)

table_row = "{:34}{:>18}{:>11}{:>15}{:>10}".format
print("\n" + table_row("seeds of steps 2, 6 and 7", "edges calculated", "in order", "near any edge", "surplus"))


def compare(name, made, edges=sent):
    in_line, near, surplus = in_order(edges, made)
    print(table_row(name, len(made), f"{in_line:.1%}", f"{near:.1%}", f"{surplus:.1%}"), flush=True)
    return in_line


right = edges_made(cube, 1, 2, 4)
found = compare("1, 2 and 4", right)
# The regions were fitted to edges that end about 1,530 edges after the beginning of BREADTH 1
compare("the same, edges not fitted to", right, sent[1600:])
controls = {
    "CONTROL, list shuffled": right[np.random.default_rng(0).permutation(len(right))],
    f"CONTROL, corner {EXTRA} kept": edges_made(cube, 1, 2, 4, extra=None),
    "CONTROL, step 8 left out": edges_made(cube, 1, 2, 4, regions=[]),
}
for name, made in controls.items():
    compare(name, made)
for place, step in enumerate((2, 6, 7)):
    others = []
    for seed in range(1, 9):
        seeds = [1, 2, 4]
        if seed != seeds[place]:
            seeds[place] = seed
            others.append(compare("CONTROL, {}, {} and {}".format(*seeds), edges_made(cube, *seeds)))
    print(f"   step {step}: seed {(1, 2, 4)[place]} gives {found:.1%}, the seven others "
          f"{min(others):.1%} to {max(others):.1%}")
