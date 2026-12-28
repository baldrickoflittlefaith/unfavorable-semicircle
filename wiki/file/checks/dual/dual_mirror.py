"""Shows that the surface of DUAL has no mirror plane. Written to be read.

    python3 dual_mirror.py DUAL.obj

DUAL.obj is written by dual_shape.py from the ten videos.

HOW. A symmetrical object, such as a face or a car, falls on itself when it is mirrored in the
right plane. The program takes 5,000 points of the surface, mirrors them in 2,000 planes of all
directions through the middle of the shape, and counts the share that lands on the surface again,
to within 2.5% of the shape's longest side. The best ten planes are then turned and moved in small
random steps, 400 times each, and a step is kept if the share grows.

CONTROL. A symmetrical shape made here from DUAL itself: one half of it, and the mirror image of
this half. The search is not told the plane and must find it.

EXPECTED. DUAL: 67% in the best plane, 38% in the middle case. The control: 100% and 50%.

NOT SHOWN. The page gives 48% for the shared volume, which is another measure and needs the inside
of the solid. The comparison with 4,183 free models is not repeated: they belong to other makers.

Needs Python 3 and numpy.
"""
import os
import sys

import numpy as np

CELLS = 160                                        # cells along the longest side
REACH = 4                                          # cells: 2.5% of the longest side
POINTS, PLANES, BEST, STEPS = 5000, 2000, 10, 400


def read_points(name):
    """All different corners of the triangles."""
    with open(name) as file:
        corners = [line.split()[1:4] for line in file if line.startswith("v ")]
    return np.unique(np.array(corners, float), axis=0)


def cells_near(points):
    """A block of cells around the shape: true where the surface is within reach."""
    size = CELLS * 2                               # room for points that are mirrored outside
    near = np.zeros((size,) * 3, bool)
    near[tuple(np.round(points + CELLS).astype(int).T)] = True
    grown = near.copy()
    steps = range(-REACH, REACH + 1)
    for x in steps:
        for y in steps:
            for z in steps:
                if 0 < x * x + y * y + z * z <= REACH ** 2:
                    grown |= np.roll(near, (x, y, z), axis=(0, 1, 2))
    return grown


def share_on_surface(points, near, direction, place):
    """The share of the points that are on the surface again after mirroring."""
    direction = direction / np.linalg.norm(direction)
    mirrored = points - 2 * ((points @ direction) - place)[:, None] * direction
    cells = np.round(mirrored + CELLS).astype(int)
    inside = ((cells >= 0) & (cells < len(near))).all(axis=1)
    return near[tuple(cells[inside].T)].sum() / len(points)


def best_mirror(points, random):
    points = points - points.mean(axis=0)
    points = points * CELLS / np.ptp(points, axis=0).max()
    near = cells_near(points)
    some = points[random.choice(len(points), POINTS, replace=False)]
    planes = [(share_on_surface(some, near, direction, 0), direction, 0.0)
              for direction in random.normal(size=(PLANES, 3))]
    planes = [(share, direction / np.linalg.norm(direction), place)
              for share, direction, place in planes]
    middle = np.median([share for share, _, _ in planes])
    planes.sort(key=lambda plane: -plane[0])
    improved = []
    for share, direction, place in planes[:BEST]:
        for step in range(STEPS):
            size = 0.2 * 0.99 ** step              # steps become smaller
            other = direction + random.normal(0, size, 3)
            other /= np.linalg.norm(other)
            moved = place + random.normal(0, size * 40)
            value = share_on_surface(some, near, other, moved)
            if value > share:
                share, direction, place = value, other, moved
        improved.append(share)
    return max(improved), middle


def main(name):
    points = read_points(name)
    random = np.random.default_rng(1)
    share, middle = best_mirror(points, random)
    print(f"DUAL: {share:.0%} of the points lie on the surface again in the best plane, "
          f"{middle:.0%} in the middle case")
    direction = np.array([0.36, 0.48, 0.80])       # any plane; the search is not told
    side = (points - points.mean(axis=0)) @ direction
    half = points[side > 0]
    image = half - 2 * side[side > 0][:, None] * direction
    share, middle = best_mirror(np.concatenate([half, image]), random)
    print(f"CONTROL, half of DUAL and its mirror image: {share:.0%} in the best plane, "
          f"{middle:.0%} in the middle case")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    if not os.path.isfile(sys.argv[1]):
        sys.exit(f"There is no file {sys.argv[1]!r}. DUAL.obj is written by dual_shape.py.")
    main(sys.argv[1])
