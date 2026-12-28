"""Looks in STEM for a square that was rounded in the 3D program Blender, by the order in which
its small faces are listed. Written to be read.

    python3 stem_discs.py          reads STEM-one-round.obj, which shape.py writes, from the same
    folder

Needs Python 3 and numpy. Nothing is downloaded, and Blender is not needed: the square is
calculated here.

The idea: a square cut into four faces, five times over, and smoothed each time, becomes a nearly
round disc of 1,024 small faces. This is Catmull-Clark subdivision, and every 3D program gives the
same places. The ORDER in which the 1,024 faces are listed depends on the program.

ASSUMED, from the source code of Blender 2.78: a quarter of the square at a time, each quarter in
16 rows of 16, from the middle out. The square is laid on every stretch of 1,024 faces in STEM.
Only a turn, one scale and one move are allowed.

EXPECTED: seven discs, with 90.5% to 99.4% of the places explained. CONTROL: elsewhere 36.7% at
most.
"""

import os
import sys

import numpy as np

if "-h" in sys.argv or "--help" in sys.argv:
    sys.exit(print(__doc__))

DISC = 1024  # faces in a square that was cut five times: 4 x 4 x 4 x 4 x 4


def mean_of_four(net):
    return (net[1:, 1:] + net[1:, :-1] + net[:-1, 1:] + net[:-1, :-1]) / 4


def subdivide(old):
    """One step of Catmull-Clark subdivision on a flat net of n x n points. Each point of the new
    net is an old point, the middle of an edge or the middle of a face, moved a little toward its
    neighbors."""
    n = len(old)
    new = np.zeros((2 * n - 1, 2 * n - 1, 2))
    face = mean_of_four(old)
    down, across = (
        (old[1:] + old[:-1]) / 2,
        (old[:, 1:] + old[:, :-1]) / 2,
    )  # the middles of the edges
    new[1::2, 1::2] = face
    new[1::2, ::2] = down
    new[::2, 1::2] = across
    # An edge inside the net: half its own middle, half the middles of its two faces
    new[1::2, 2:-1:2] = (down[:, 1:-1] + (face[:, 1:] + face[:, :-1]) / 2) / 2
    new[2:-1:2, 1::2] = (across[1:-1] + (face[1:] + face[:-1]) / 2) / 2
    # An old point inside the net: (its faces + twice its edges + itself) / 4
    if n > 2:
        edges = (down[1:, 1:-1] + down[:-1, 1:-1] + across[1:-1, 1:] + across[1:-1, :-1]) / 4
        new[2:-1:2, 2:-1:2] = (mean_of_four(face) + 2 * edges + old[1:-1, 1:-1]) / 4
    # An old point on the outline: 3/4 itself and 1/8 each of its two neighbours on the outline
    last = n - 1
    ring = (
        [(0, k) for k in range(last)]
        + [(k, last) for k in range(last)]
        + [(last, k) for k in range(last, 0, -1)]
        + [(k, 0) for k in range(last, 0, -1)]
    )
    outline = np.array([old[place] for place in ring])
    moved = 0.75 * outline + 0.125 * (np.roll(outline, 1, axis=0) + np.roll(outline, -1, axis=0))
    for (row, column), point in zip(ring, moved):
        new[2 * row, 2 * column] = point
    return new


def rounded_square():
    """The middles of the 32 x 32 faces, row by row."""
    net = np.array([[[x, y] for y in (-1.0, 1.0)] for x in (-1.0, 1.0)])
    for _ in range(5):
        net = subdivide(net)
    return mean_of_four(net).reshape(-1, 2)


def blender_order():
    """The numbers of the 32 x 32 faces, a quarter at a time: 16 rows of 16, from the middle of
    the square."""
    net = np.arange(DISC).reshape(32, 32)
    return np.concatenate([np.rot90(net, k)[16:, 16:].T.ravel() for k in range(4)])


def explained(shape, points):
    """For every start in the list: the share of the positions of 1,024 points that the shape
    explains after the best turn, scale and move (the Procrustes method, at all starts at once by
    the Fourier transform)."""
    count = len(points) - DISC + 1
    shape, points = shape - shape.mean(axis=0), points - points.mean(axis=0)
    size = 2**17
    points_f, shape_f = np.fft.rfft(points, size, axis=0), np.fft.rfft(shape, size, axis=0)
    products = np.stack(
        [
            np.fft.irfft(points_f[:, a] * np.conj(shape_f[:, b]), size)[:count]
            for a in range(3)
            for b in range(2)
        ],
        axis=1,
    ).reshape(-1, 3, 2)

    def sum_of_each_stretch(values):
        sums = np.r_[0, np.cumsum(values)]
        return sums[DISC : DISC + count] - sums[:count]

    spread = sum_of_each_stretch((points**2).sum(axis=1))
    spread = spread - sum(sum_of_each_stretch(points[:, a]) ** 2 for a in range(3)) / DISC
    strengths = np.linalg.svd(products, compute_uv=False)
    return strengths.sum(axis=1) ** 2 / (shape**2).sum() / spread


model = sys.argv[1] if len(sys.argv) > 1 else "STEM-one-round.obj"
if not os.path.exists(model):
    sys.exit(f"{model} is not in this folder. shape.py writes it, so run that program first.")
if not model.lower().endswith(".obj"):
    sys.exit(f"{model} is not a shape. This program reads the .obj file that shape.py writes from the video.")
if not model.endswith("one-round.obj"):
    sys.exit(f"{model} holds all rounds. This program reads the file of one round, ...-one-round.obj.")
with open(model) as file:
    corners = np.array([line.split()[1:] for line in file if line.startswith("v ")], float)
points = corners.reshape(-1, 4, 3).mean(axis=1)  # the middle of each face
square, order = rounded_square(), blender_order()
score = explained(square[order], points)
print(f"{len(points)} faces. The rounded square in Blender 2.78's order fits at")
print("(add 7 for the numbers on the wiki, which count the seven large squares):")
left = score.copy()
while left.max() > 0.8:
    k = int(left.argmax())
    # A start that is a whole quarter later fits nearly as well, so the first good start nearby is
    # taken
    nearby = np.arange(max(0, k - DISC - 6), k + 1)
    k = int(nearby[score[nearby] > score[k] - 0.02][0])
    print(f"   face {k:6}   explains {score[k]:.1%} of the positions")
    left[max(0, k - DISC) : k + 2176] = 0
print(f"   anywhere else, at best    {left.max():.1%}")

quarters = order.reshape(4, 16, 16)
rivals = {
    "as 32 plain rows of 32": np.arange(DISC),
    "each quarter in columns for rows": quarters.transpose(0, 2, 1).ravel(),
    "quarters in another order": quarters[[0, 2, 1, 3]].ravel(),
    "shuffled": np.random.default_rng(1).permutation(DISC),
}
print("rivals: the same places in another order, best start of each:")
for name, other in rivals.items():
    print(f"   {name:36} {explained(square[other], points).max():.1%}")
