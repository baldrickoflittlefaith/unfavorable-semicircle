"""Turns a video whose colours are points in space into a 3D model, and tests how the points are
joined. Written to be read.

    python3 shape.py               downloads STEM (73 MB), writes STEM.obj and tests its order
    python3 shape.py CULLET        the same for CULLET (236 MB)
    python3 shape.py FILE          the same for another video of the kind, such as one of LOCUS

Needs Python 3, numpy and ffmpeg. The .obj file opens in Blender, MeshLab and most 3D programs.
For STEM one more file, STEM-one-round.png, shows the shape as a picture.

ASSUMED: red, green and blue are the three positions of a point, and the frames come in groups of
six that draw one four-cornered face as two triangles, corners 1 2 3 and 3 4 1. Tests 1 and 2
check the groups of six. Tests 3 and 4 look at the order of the faces. One thing is taken from the
wiki and not found here: the first seven faces of STEM are not part of the shape that is sent
again, and are left out of the average.

EXPECTED for STEM: the shape comes back 49,032 squares later with a likeness of 0.974 to 0.976.
CONTROL: at other places 0.683 at most. For CULLET: the faces join in fours, 100.0, 99.9, 100.0
and 0.1%.
"""

import hashlib
import os
import shutil
import socket
import subprocess
import sys
import urllib.parse
import urllib.request

import numpy as np

if "-h" in sys.argv or "--help" in sys.argv:
    sys.exit(print(__doc__))

socket.setdefaulttimeout(120)  # a download that is silent for this many seconds is given up
if not shutil.which("ffmpeg"):
    sys.exit("This program needs ffmpeg, a free program that decodes videos: https://ffmpeg.org")

ITEM = "https://archive.org/download/unfavorablesemicircle_201912/"
VIDEOS = {  # name: (path, checksum SHA-1 stated by the archive, size)
    "STEM": (
        "youtube2/\u2650STEM-rlb7_ofpoSY.webm",
        "405856398598686530877c2f94aee8f8fcc38a30",
        "73 MB",
    ),
    "CULLET": (
        "other/\u2650\u2650CULLET.mp4",
        "b249089549110e02c22bde0154951cce45cacd2f",
        "236 MB",
    ),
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


def download(name):
    path, checksum, size = VIDEOS[name]
    file_name = name + os.path.splitext(path)[1]
    if not os.path.exists(file_name):
        print(f"downloading {file_name}, {size}", flush=True)
        fetch(ITEM + urllib.parse.quote(path), file_name)
    with open(file_name, "rb") as file:
        if hashlib.sha1(file.read()).hexdigest() != checksum:
            sys.exit(f"{file_name} is not the file expected. Delete it and try again.")
    return file_name


def frame_colours(video):
    """The mean colour of each frame. The frames are plain, and the mean removes some of the noise
    of the compression."""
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


def distance(a, b):
    return np.linalg.norm(a - b, axis=-1)


def groups_of_six(colours):
    """Test 1. If a face is sent as corners 1 2 3 3 4 1, then frames 3 and 4 of a group are the
    same point, and so are frames 1 and 6. Returns the four corners of each face."""
    count = len(colours) // 6
    group = colours[: count * 6].reshape(count, 6, 3)
    steps = [np.median(distance(group[:, i], group[:, i + 1])) for i in range(5)]
    steps.append(np.median(distance(group[:-1, 5], group[1:, 0])))
    print("1. typical distance from each frame of six to the next:", *[f"{s:.2f}" for s in steps])
    print(f"   from frame 6 back to frame 1: {np.median(distance(group[:, 0], group[:, 5])):.2f}")

    # Test 2. The same groups begun at another frame. Only one of the six beginnings should close
    # its faces
    sums = []
    for start in range(6):
        moved = colours[start : start + (len(colours) - start) // 6 * 6].reshape(-1, 6, 3)
        sums.append(
            (distance(moved[:, 2], moved[:, 3]) + distance(moved[:, 0], moved[:, 5])).mean()
        )
    print(
        "2. frame 3 to 4 plus frame 6 to 1, with the groups begun at frame 0 to 5:\n  ",
        *[f"{s:.2f}" for s in sums],
    )
    return np.stack(
        [
            (group[:, 0] + group[:, 5]) / 2,
            group[:, 1],
            (group[:, 2] + group[:, 3]) / 2,
            group[:, 4],
        ],
        axis=1,
    )


def write_obj(faces, name):
    with open(name, "w") as file:
        file.writelines("v %.2f %.2f %.2f\n" % tuple(point) for point in faces.reshape(-1, 3))
        for i in range(1, len(faces) * 4, 4):  # two triangles: corners 1 2 3 and 3 4 1
            file.write(f"f {i} {i + 1} {i + 2}\nf {i + 2} {i + 3} {i}\n")
    print(f"   wrote {name}: {len(faces)} faces, {2 * len(faces)} triangles")


def neighbours(faces):
    """Test 3. Does each face share a side with the next one in the list? A subdivided surface is
    listed in small rows, so the joins should stop at regular places. Only faces larger than the
    noise can be tested."""
    size = distance(faces, faces.mean(axis=1, keepdims=True)).mean(axis=1)
    large = np.flatnonzero((size[:-1] > 2) & (size[1:] > 2))
    if len(large) < 2000:
        print(f"3. only {len(large)} pairs of faces are large enough: not tested")
        return
    joined = (distance(faces[large, 3], faces[large + 1, 0]) < 3) & (
        distance(faces[large, 2], faces[large + 1, 1]) < 3
    )
    print(
        "3. share of faces that join the next one, by place in a row of four:\n  ",
        *[f"{joined[large % 4 == place].mean():.1%}" for place in range(4)],
    )
    print(
        "   the same in a row of five:",
        *[f"{joined[large % 5 == place].mean():.0%}" for place in range(5)],
    )


def find_rounds(faces):
    """Test 4. Is the same shape sent again, turned? A turn changes every colour but no distance
    between two points. So: take 100,000 pairs of faces, and compare their distances with those of
    the pairs `shift` faces later, for every shift in steps of 8. Returns the shift, or None."""
    middle = faces.mean(axis=1)
    count, part = len(middle), len(middle) // 5
    i, j = np.random.default_rng(0).integers(100, part, (2, 100000))
    first = distance(middle[i], middle[j])

    def agreement(shift, pairs=100000):
        later = distance(middle[i[:pairs] + shift], middle[j[:pairs] + shift])
        return np.corrcoef(first[:pairs], later)[0, 1]

    shifts = np.arange(part // 2, count - part, 8)
    rough = np.array([agreement(shift, 10000) for shift in shifts])
    near = int(
        shifts[np.flatnonzero(rough > rough.max() - 0.05)[0]]
    )  # the first of the best places
    shift = max(range(near - 8, near + 80), key=agreement)
    elsewhere = rough[np.minimum(shifts % shift, shift - shifts % shift) > 1000]
    print(
        f"4. the distances first agree {shift} faces later, at {agreement(shift):.3f}",
        *[
            f"\n   and again {k * shift} later, at {agreement(k * shift):.3f}"
            for k in range(2, (count - part) // shift + 1)
        ],
    )
    print(
        f"   more than 1,000 faces from there {elsewhere.max():.3f} at best, "
        f"{np.median(elsewhere):.3f} in the middle"
    )
    return shift if agreement(shift) > 0.95 else None


def average_rounds(faces, shift):
    """The later rounds are turned back onto the first (one turn, one scale and one move, chosen
    for the least squared error) and averaged, which lowers the noise."""
    skip = 7  # the first seven faces are sent once only
    rounds = [faces[:shift]]
    first = faces[:shift][skip:]
    first_middle = first.mean(axis=(0, 1))
    for k in range(1, len(faces) // shift):
        whole = faces[k * shift : (k + 1) * shift]
        later = whole[skip:]
        later_middle = later.mean(axis=(0, 1))
        a, b = (first - first_middle).reshape(-1, 3), (later - later_middle).reshape(-1, 3)
        u, strengths, vt = np.linalg.svd(b.T @ a)  # the best turn, by the Procrustes method
        turn, scale = u @ vt, strengths.sum() / (b**2).sum()
        fitted = (whole - later_middle) @ turn * scale + first_middle
        unexplained = ((fitted[skip:] - first) ** 2).sum() / (a**2).sum()
        angle = np.degrees(np.arccos((np.trace(turn) - 1) / 2))
        mirrored = " and MIRRORED" if np.linalg.det(turn) < 0 else ""
        print(
            f"   round {k + 1} is turned by {angle:.0f} degrees{mirrored}, scale {scale:.3f}, "
            f"explains {1 - unexplained:.1%} of positions"
        )
        rounds.append(fitted)
    return np.mean(rounds, axis=0)[skip:]


def write_picture(faces, name, side=800):
    """The faces as dots, seen from two sides, from dark violet (first in the list) to yellow
    (last)."""
    points = faces.mean(axis=1) - faces.mean(axis=(0, 1))
    points *= 0.46 * side / np.abs(points).max()
    age = np.linspace(0, 1, len(points))
    tints = np.stack([70 + 185 * age, 40 + 180 * age, 150 - 110 * age], axis=1)
    picture = np.full((side, 2 * side, 3), 12.0)
    for left, (across, up) in ((0, (0, 1)), (side, (2, 1))):
        x = (points[:, across] + side / 2).astype(int) + left
        y = (side / 2 - points[:, up]).astype(int)
        picture[y, x] = picture[y + 1, x] = picture[y, x + 1] = tints
    subprocess.run(
        [
            "ffmpeg",
            "-nostdin",
            "-v",
            "error",
            "-y",
            "-f",
            "rawvideo",
            "-pix_fmt",
            "rgb24",
            "-s",
            f"{2 * side}x{side}",
            "-i",
            "-",
            "-frames:v",
            "1",
            "file:" + name,
        ],
        input=picture.astype(np.uint8).tobytes(),
        check=True,
    )
    print("   wrote", name)


for wanted in sys.argv[1:] or ["STEM"]:
    if wanted not in VIDEOS and not os.path.isfile(wanted):
        sys.exit(
            f"There is no file {wanted!r} in this folder. "
            "The names STEM and CULLET are downloaded."
        )
    video = download(wanted) if wanted in VIDEOS else wanted
    name = os.path.splitext(os.path.basename(video))[0]
    colours = frame_colours(video)
    print(f"{name}: {len(colours)} frames, {len(colours) / 6:.2f} groups of six", flush=True)
    faces = groups_of_six(colours)
    write_obj(faces, name + ".obj")
    neighbours(faces)
    shift = find_rounds(faces)
    if shift:
        one_round = average_rounds(faces, shift)
        write_obj(one_round, name + "-one-round.obj")
        write_picture(one_round, name + "-one-round.png")
