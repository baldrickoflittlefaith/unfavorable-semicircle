"""Shows that the colours of the series POINT are the corners of a 3D model, and makes the model.

    python3 point_shape.py FOLDER point-positions.csv POINT_composite.full.png

FOLDER holds the clips. The list says which number each clip has. The picture, made by the
community, has the colours of the clips that are lost.

WHAT IT SHOWS. Every clip shows 44 colours, one after the other. A colour has three values, which
are taken as a place: red is across, green is up, blue is depth. All colours of the series are one
list of places, and a flat face with four corners takes six of them: 1, 2, 3, 3, 4, 1.

HOW. TEST 1 cuts the list into sixes and counts how many repeat the 3rd as the 4th and the 1st as
the 6th. CONTROL: the same with the cuts one to five places later.
TEST 2 measures the step from each face to the next. After every 16th face it should be larger, if
16 small faces make a larger one. COMPARISON: the steps at the 15 other places.
TEST 3 gives every face the corners in the order found, and writes the faces as POINT.obj, which
Blender and other 3D programs open, and a shaded view as POINT.png.

That the shape is a body, and what it may be, is judged by eye and not by this program.

NEEDED. Python 3, numpy, Pillow, ffmpeg and the clips (98 MB), which the wiki's page "Downloading
the videos" explains: python3 get_files.py clips.tsv point. Nothing is downloaded here.

EXPECTED. Test 1: 99.0%, against 4 to 14% with other cuts. Test 2: 11.8 after the 16th, 1.8 to 4.2
after the others. Test 3: 42,554 faces with all their colours, 118 without.
"""
import csv
import os
import subprocess
import sys

import numpy as np
from PIL import Image

NUMBERS = 5819                                  # the clips are numbered 0 to 5818
COLOURS = 44                                    # in each clip, each for three frames


def read_clip(clip):
    """The 44 colours of a clip: the average of the middle of every second frame of three."""
    command = ["ffmpeg", "-v", "error", "-threads", "1", "-i", clip, "-vf",
               "crop=iw/2:ih/2,scale=1:1:flags=area,format=rgb24", "-f", "rawvideo", "-"]
    raw = subprocess.run(command, stdout=subprocess.PIPE, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(3 * COLOURS, 3)[1::3].astype(float)


def read_clips(folder, positions):
    colours = np.full((NUMBERS, COLOURS, 3), np.nan)
    with open(positions, encoding="utf-8", newline="") as file:
        rows = list(csv.DictReader(file))
    for row in rows:
        colours[int(row["position"])] = read_clip(os.path.join(folder, row["file"]))
    print(f"{len(rows):,} clips read")
    return colours


def fill_from_picture(colours, picture):
    """The picture lost less to compression than the clips, so it is preferred where it has a
    colour. Where a clip and the picture both exist, they are compared first.
    """
    pixels = np.asarray(Image.open(picture).convert("RGBA")).reshape(-1, 4)[:NUMBERS * COLOURS]
    pixels = pixels.reshape(NUMBERS, COLOURS, 4)
    known = pixels[:, :, 3].min(axis=1) > 0
    both = known & ~np.isnan(colours[:, 0, 0])
    apart = np.abs(colours[both] - pixels[both][:, :, :3]).max(axis=2)
    print(f"clips and picture differ by one level at most in {100 * (apart <= 1).mean():.1f}% of "
          f"{apart.size:,} colours")
    print("numbers in neither clips nor picture:",
          *np.flatnonzero(~known & np.isnan(colours[:, 0, 0])))
    colours[known] = pixels[known][:, :, :3]
    return colours


def share_of_faces(places, begin):
    """In how many sixes from this place on is the 3rd equal to the 4th and the 1st to the 6th?"""
    six = places[begin:begin + (len(places) - begin) // 6 * 6].reshape(-1, 6, 3)
    six = six[~np.isnan(six).any(axis=(1, 2))]
    third = np.abs(six[:, 2] - six[:, 3]).max(axis=1) <= 1
    first = np.abs(six[:, 0] - six[:, 5]).max(axis=1) <= 1
    return 100 * (third & first).mean()


def steps_between(faces):
    """For each of 16 places the usual step from the face there to the next."""
    step = np.linalg.norm(np.diff(faces.mean(axis=1), axis=0), axis=1)
    return [float(np.nanmedian(step[k::16])) for k in range(16)]


def write_model(faces, whole):
    with open("POINT.obj", "w") as file:
        file.writelines("v %.0f %.0f %.0f\n" % tuple(corner)
                        for corner in faces[whole].reshape(-1, 3))
        file.writelines("f %d %d %d %d\n" % (k, k + 1, k + 2, k + 3)
                        for k in range(1, 4 * int(whole.sum()), 4))


def write_view(faces, whole):
    """The model turned by 35 degrees and tilted by 24. Every face is filled with 12 x 12 dots, and
    the nearest dots are drawn last. The 16 small faces of a larger one share a shade.
    """
    turn, tilt = np.radians(-35), np.radians(24)
    across = np.array([np.cos(turn), 0, np.sin(turn)])
    away = np.array([np.sin(turn) * np.cos(tilt), -np.sin(tilt), -np.cos(turn) * np.cos(tilt)])
    corners = (faces[whole] - [122, 112, 95]) @ np.stack(
        [across, np.cross(across, away), away], axis=1)
    slope = np.cross(corners[:, 2] - corners[:, 0], corners[:, 3] - corners[:, 1])
    slope /= np.linalg.norm(slope, axis=1, keepdims=True) + 1e-9
    larger = np.flatnonzero(whole) // 16
    slope = np.stack([np.bincount(larger, slope[:, k]) for k in range(3)], axis=1)[larger]
    shade = np.abs(slope @ [0.48, 0.64, 0.6]) / (np.linalg.norm(slope, axis=1) + 1e-9)
    s, t = (np.mgrid[0:12, 0:12].reshape(2, 1, -1, 1) + 0.5) / 12
    a, b, c, d = corners.transpose(1, 0, 2)[:, :, None]
    dots = ((a * (1 - s) + d * s) * (1 - t) + (b * (1 - s) + c * s) * t).reshape(-1, 3)
    order = np.argsort(-dots[:, 2])
    column = (400 + 3.2 * dots[order, 0]).astype(int)
    line = (380 - 3.2 * dots[order, 1]).astype(int)
    inside = (column >= 0) & (column < 800) & (line >= 0) & (line < 760)
    picture = np.full((760, 800), 12, np.uint8)
    picture[line[inside], column[inside]] = np.repeat(35 + 220 * shade, 144)[order][inside]
    Image.fromarray(picture).save("POINT.png")


def main(folder, positions, picture):
    colours = fill_from_picture(read_clips(folder, positions), picture)
    places = colours.reshape(-1, 3)
    print("\n1. SIXES in which the 3rd equals the 4th and the 1st the 6th")
    print(f"   from the first place on: {share_of_faces(places, 0):.1f}%")
    others = ", ".join(f"{share_of_faces(places, begin):.1f}%" for begin in range(1, 6))
    print(f"   CONTROL, cuts 1 to 5 places later: {others}")
    faces = places[:len(places) // 6 * 6].reshape(-1, 6, 3)[:, [0, 1, 2, 4]]
    *steps, last = steps_between(faces)
    print("\n2. THE STEP to the next face, in levels of colour")
    print(f"   after every 16th face {last:.1f}; COMPARISON, after the 15 others {min(steps):.1f} "
          f"to {max(steps):.1f}")
    whole = ~np.isnan(faces).any(axis=(1, 2))
    print(f"\n3. THE MODEL. {whole.sum():,} faces with all their colours, {(~whole).sum()} without")
    write_model(faces, whole)
    write_view(faces, whole)
    print("   wrote POINT.obj and POINT.png")


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit(print(__doc__))
    for path in sys.argv[1:]:
        if not os.path.exists(path):
            sys.exit(f"There is no {path!r}. Without arguments the program prints help.")
    main(*sys.argv[1:])
