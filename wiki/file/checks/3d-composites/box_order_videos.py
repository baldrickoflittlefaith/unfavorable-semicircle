"""Tests whether the small faces of DUAL and LOCUS are listed box by box, as the tool "Remesh" of
the 3D program Blender lists them. Written to be read.

    python3 box_order_videos.py LOCUS LOCUS-0.webm LOCUS-1.webm
    python3 box_order_videos.py DUAL DUAL-0.webm DUAL-1.webm ... DUAL-9.webm

with the names that the files have, in the order of their numbers.

THE IDEA AND THE TEST are explained at the top of box_order.py, whose steps are used here: a cube
round the object is halved in all directions, again and again, and the boxes are sent one after the
other. Every color is a place in space. LOCUS sends six colors for one square, after one frame
that stands alone; LOCUS 0 and 1 together hold the shape once. DUAL sends every color twice and
three colors for one triangle.

GIVEN. The middle of the cube, its width and its directions, in steps of a color. This project
fitted them on parts of the lists; the picture that comes out is only as good as they are. For
LOCUS the cube is tilted. Faces nearer than about 1.5 levels to a cut are left out, because an error
of the video could put them on the wrong side.

CONTROLS. The same faces in random order, and the cube moved by 3/32 of its width, so that
no cut of the first four halvings stays where it was.

EXPECTED. LOCUS: at four halvings the boxes are counted in the same way, with 96 to 99.7% of the
pairs in this order. 90% of the last 3% of the faces lie at the first cuts, and 7% of the others.
DUAL: 92 to 99% at four halvings, but at the second another way of counting does as well, and only
19% of the last faces lie at the first cuts (6% of the others). Random order: 50 to 51%. Cube
moved: 70 to 81% for LOCUS, 74 to 87% for DUAL.

WHAT IT MEANS. The order is that of Remesh. Any program with the same method gives it. DUAL has
three-cornered faces, which Remesh does not make, so another step must have followed.

Needs Python 3, numpy, ffmpeg, and box_order.py and video_steps.py in the same folder.
"""
import sys

import numpy as np

from box_order import CUBE, test_the_order
from video_steps import check_files, colours

# name: (videos, frames before the list, frames for one face, middle, width, directions). Each line
# of the directions is one colour (red, green, blue), each column one direction of the cube.
SHAPES = {
    "LOCUS": (2, 1, 6, (76.4, 135.6, 103.1), 158.8,
              ((0.37260, 0.91629, 0.14694), (-0.92799, 0.36796, 0.05863),
               (-0.00035, -0.15820, 0.98741))),
    "DUAL": (10, 0, 6, (124.05, 127.8, 60.8), 251.3, ((1, 0, 0), (0, 1, 0), (0, 0, 1))),
}
UNSURE = 1.5                                           # levels


def middles_of_faces(videos, skipped, frames):
    """The average color of each face. A face with a black frame, an error of the video, is left
    out: its place would be wrong."""
    parts = []
    for video in videos:
        points = colours(video)[skipped:]
        points[points.sum(axis=1) < 60] = np.nan
        parts.append(points[:len(points) // frames * frames].reshape(-1, frames, 3).mean(axis=1))
    faces = np.concatenate(parts)
    whole = np.isfinite(faces[:, 0])
    print(f"{len(faces):,} faces, {(~whole).sum():,} of them left out for a black frame")
    return faces[whole]


def main(name, videos):
    count, skipped, frames, middle, width, directions = SHAPES[name]
    if len(videos) != count:
        sys.exit(f"{name} needs {count} videos, in the order of their numbers.")
    faces = middles_of_faces(videos, skipped, frames)
    unsure = UNSURE / width * CUBE

    def in_the_cube(points, moved=0.0):
        return ((points - np.array(middle)) @ np.array(directions) / width + 0.5 + moved) * CUBE

    print(name)
    places = in_the_cube(faces)
    test_the_order(places, unsure)
    near = (np.abs(places - CUBE / 2) < unsure).any(axis=1)
    last = round(0.03 * len(places))
    print(f"   {near[-last:].mean():.1%} of the last {last:,} faces of the list lie within {UNSURE} "
          f"levels of the first cuts, and {near[:-last].mean():.1%} of the others")
    print("CONTROL, the same faces in random order")
    test_the_order(np.random.default_rng(1).permutation(places), unsure)
    print("CONTROL, the cube moved by 3/32 of its width")
    test_the_order(np.clip(in_the_cube(faces, 3 / 32), 0, CUBE - 0.001), unsure)


if __name__ == "__main__":
    if len(sys.argv) < 3 or sys.argv[1] not in SHAPES:
        sys.exit(__doc__)
    check_files(sys.argv[2:])
    main(sys.argv[1], sys.argv[2:])
