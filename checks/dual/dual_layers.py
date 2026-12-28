"""Shows that the surface of DUAL has flat sheets in one direction only. Written to be read.

    python3 dual_layers.py DUAL.obj

DUAL.obj is written by dual_shape.py from the ten videos.

HOW. A surface that is built in layers has many patches that face straight along one direction. The
program takes 6,000 points of the surface at random. For each it collects the points of the surface
within a ball that measures 3.5% of the longest side of the shape, and finds the direction in which
they are spread least. If the patch is clearly flat, this is the direction in which it faces. Then
the program counts the patches that face within 15 degrees of each of the three axes, and those
that stand upright to it, as the walls of a drawing that is simply given thickness would.

CONTROLS. The two other directions. A shape without a preferred direction has 3.4% of its patches
within 15 degrees of any axis, and 25.9% within 15 degrees of upright to it.

EXPECTED. 14.8% of the flat patches face along the depth, against 1.3 and 2.2% in the two other
directions: these are the flat sheets. 24.0% stand upright to the depth, no more than in a shape
without a preferred direction, so there are no straight walls.

NOT SHOWN. That the shape is closed, and where one layer ends (analysis/dual-raw). The numbers are
used as the videos hold them; a depth that was squeezed before would change both shares.

Needs Python 3 and numpy.
"""
import os
import sys

import numpy as np

AXES = ("across (red)", "up (green)", "depth (blue)")
PATCHES, WIDTH = 6000, 0.035
NEAR_AXIS = np.cos(np.radians(15))
UPRIGHT = np.sin(np.radians(15))


def read_points(name):
    """All different corners of the triangles."""
    with open(name) as file:
        corners = [line.split()[1:4] for line in file if line.startswith("v ")]
    return np.unique(np.array(corners, float), axis=0)


def directions(points, radius):
    """For each patch that is clearly flat: the direction in which it faces, without its sign."""
    # The numbers are whole or half. A small random move keeps this grid from making flat patches
    random = np.random.default_rng(1)
    points = points + random.uniform(-0.5, 0.5, points.shape)
    faces = []
    for middle in points[random.choice(len(points), PATCHES, replace=False)]:
        near = points[(np.abs(points - middle) <= radius).all(axis=1)]
        near = near[((near - middle) ** 2).sum(axis=1) <= radius ** 2]
        if len(near) < 25:
            continue
        spreads, axes = np.linalg.eigh(np.cov(near.T))       # from the smallest spread upwards
        if spreads[0] < spreads[1] / 4:
            faces.append(np.abs(axes[:, 0]))
    return np.array(faces)


def main(name):
    points = read_points(name)
    longest = np.ptp(points, axis=0).max()
    faces = directions(points, WIDTH * longest)
    print(f"{len(points):,} different points; {len(faces):,} of {PATCHES:,} patches are "
          "clearly flat")
    for axis, title in enumerate(AXES):
        print(f"   facing along {title:13s} {(faces[:, axis] > NEAR_AXIS).mean():6.1%}, "
              f"upright to it {(faces[:, axis] < UPRIGHT).mean():6.1%}")
    print(f"   a shape without a preferred direction: {1 - NEAR_AXIS:.1%} and {UPRIGHT:.1%}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    if not os.path.isfile(sys.argv[1]):
        sys.exit(f"There is no file {sys.argv[1]!r}. DUAL.obj is written by dual_shape.py.")
    main(sys.argv[1])
