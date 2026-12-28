"""Shows that FEND's list of squares has a second layer, which its chart lacks. Written to be read.

    python3 fend_layer.py FOLDER         the folder holds the videos FEND 1 to 19

THE BACKGROUND. FEND draws one shape twice: as a chart of 100 x 100 points and as a long list of
small squares (fend_shape.py). The tool Remesh of the 3D program Blender makes such a list from a
chart. A chart is an open surface. Remesh closes open surfaces with a lid.

THE TEST. For every square of the list the distance to the nearest point of the chart's surface is
calculated, in steps of a color. A square more than 8 steps away does not belong to that
surface. If these squares are a lid, they must lie together near one flat sheet, on one side of the
surface. The sheet is fitted to them; to keep single strays out, the third that lies farthest is
left out and the sheet fitted again, three times.
CONTROL: a sheet fitted in the same way to as many squares of the surface that lie at the same
red and green, drawn at random.

EXPECTED. 2,474 squares lie farther than 8 steps from the surface, 99% of them on the side of
higher blue, where the surface is dark (blue 65, against 154 in the whole chart). They are 1.1
steps from one flat sheet in the middle case, and 97% lie within 5. CONTROL: 13.0 steps and 21%.

LIMIT. That the second layer is Remesh's lid follows from a list that Blender itself made from the
chart. It holds 85% of these squares to within 3 steps, and this program cannot show it.

Needs Python 3, numpy, ffmpeg, and fend_shape.py in the same folder.
"""
import os
import sys

import numpy as np

from fend_shape import (NET_BEGINS, NET_FRAMES, WIDTH, find_video, join_the_net, read_list)

FINER = 4                                              # points between two points of the chart
REACH = 16                                             # finer points to each side
FAR = 8                                                # steps of a colour


def finer_surface(net):
    """The chart with three points more between any two."""
    old, new = np.arange(WIDTH + 1), np.linspace(0, WIDTH, WIDTH * FINER + 1)
    blue = np.array([np.interp(new, old, row) for row in net[:, :, 2]])
    blue = np.array([np.interp(new, old, column) for column in blue.T]).T
    return blue, 255 / (WIDTH * FINER)


def distances(squares, blue, step):
    """How far each square is from the surface, and how much higher in blue than the point of the
    surface at the same red and green."""
    last = len(blue) - 1
    column, row = np.clip(np.round(squares[:, :2] / step), 0, last).astype(int).T
    nearest = np.full(len(squares), np.inf)
    for down in range(-REACH, REACH + 1):
        for right in range(-REACH, REACH + 1):
            y, x = np.clip(row + down, 0, last), np.clip(column + right, 0, last)
            apart = ((x * step - squares[:, 0]) ** 2 + (y * step - squares[:, 1]) ** 2
                     + (blue[y, x] - squares[:, 2]) ** 2)
            np.minimum(nearest, apart, out=nearest)
    return np.sqrt(nearest), squares[:, 2] - blue[row, column]


def spread_round_a_sheet(points):
    """The middle distance in blue from the best flat sheet."""
    table = np.c_[points[:, :2], np.ones(len(points))]
    kept = np.ones(len(points), bool)
    for _ in range(4):
        sheet = np.linalg.lstsq(table[kept], points[kept, 2], rcond=None)[0]
        away = np.abs(points[:, 2] - table @ sheet)
        kept = away <= np.quantile(away, 2 / 3)
    return np.median(away), (away <= 5).mean(), sheet


def main(folder):
    if not all(find_video(folder, number) for number in range(1, 20)):
        sys.exit(f"The videos FEND 1 to 19 are not all in the folder {folder!r}.")
    colours = read_list(folder, 19)
    net = join_the_net(colours[NET_BEGINS:NET_BEGINS + NET_FRAMES])
    rest = colours[NET_BEGINS + NET_FRAMES:]
    squares = rest[:len(rest) // 3 * 3].reshape(-1, 3, 3).mean(axis=1)
    away, above = distances(squares, *finer_surface(net))
    print(f"\n{len(squares):,} squares; distance from the surface of the chart {np.median(away):.1f} "
          f"in the middle case, 90% within {np.quantile(away, 0.9):.1f}")

    far = away > FAR
    points = squares[far]
    print(f"farther than {FAR}: {far.sum():,} squares, {np.mean(above[far] > 0):.0%} of them with a "
          "higher blue than the surface at the same place")
    print(f"   the surface there has a blue of {np.median((squares[:, 2] - above)[far]):.0f}, "
          f"and of {np.median(net[:, :, 2]):.0f} in the whole chart")
    middle, close, sheet = spread_round_a_sheet(points)
    print(f"   from one flat sheet they are {middle:.1f} away in the middle case; {close:.0%} lie "
          "within 5")
    print("   blue of the sheet at the four corners of the chart: "
          + ", ".join(f"{sheet @ (x, y, 1):.0f}" for y in (0, 255) for x in (0, 255)))

    # CONTROL: for each such square one of the surface's squares at the same red and green
    chance = np.random.default_rng(1)
    boxes = (squares[:, :2] // 8).astype(int) @ [1000, 1]
    on_surface = np.flatnonzero(away < 3)
    drawn = []
    for box in boxes[far]:
        same = on_surface[boxes[on_surface] == box]
        if len(same):
            drawn.append(chance.choice(same))
    middle, close, _ = spread_round_a_sheet(squares[drawn])
    print(f"   CONTROL, {len(drawn):,} squares of the surface at the same places: {middle:.1f} away; "
          f"{close:.0%} within 5")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    if not os.path.isdir(sys.argv[1]):
        sys.exit(f"There is no folder {sys.argv[1]!r} here.")
    main(sys.argv[1])
