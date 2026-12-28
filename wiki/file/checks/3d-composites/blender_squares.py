"""Tests whether the small faces of CULLET and POINT stand in the order in which the 3D program
Blender lists them when it cuts a face into smaller ones. Written to be read.

    python3 blender_squares.py VIDEO        CULLET, if the video is in the folder
    python3 blender_squares.py download     fetches CULLET (236 MB) from the Internet Archive first
    python3 blender_squares.py POINT_composite.full.png
                                            POINT, from the community's picture of its colours

THE IDEA. Red, green and blue of a frame are the place of a point in space. Six colours are one
small face: its corners 1, 2, 3, 3, 4, 1. The faces come in groups: 64 of them (CULLET) or 16
(POINT) are one larger face that was halved three times or twice in both directions. A 3D program
that halves faces writes the small ones in an order of its own. Blender 2.76 to 2.79 does it like
this:

    - It takes the four quarters of the larger face one after another, one at each corner.
    - In a quarter it begins at the middle of the larger face and goes outwards, row by row.
    - Each small face begins with the corner that is nearest to the middle of the larger face.

THE TEST. The rule says for each group which corners of which small faces are one and the same
point: 322 pairs in a group of 64, 66 pairs in a group of 16. These must have the same colour.
Nothing is fitted, and nothing is assumed about the form of the thing that is shown.

THE CONTROLS. Other rules for the same small faces: plain rows across the whole face, another
corner first, the other way round, quarters in another order, no order. And Blender's rule on
groups that begin at a wrong place of the list.

Other rules name partly the same pairs as Blender's. So of their pairs only those are counted that
Blender's rule does not name.

EXPECTED: with Blender's rule 90% of the pairs are equal in CULLET and 99% in POINT; of the pairs
that only another rule names, at most 15% and 5%. Groups begun one face late give 63% in CULLET.
That control does not fall far, because most pairs are neighbours in a short row, and stay
neighbours if all groups are moved. CULLET does not reach 100%, because the video has errors, and
because a few larger faces have not four corners but 5, 6 or 32. Another program that copied
Blender's rule would give the same result.

Needs Python 3, numpy and ffmpeg. Blender is not needed.
"""

import hashlib
import os
import shutil
import subprocess
import sys
import urllib.parse
import urllib.request

import numpy as np

EQUAL = 1.0  # two corners are the same if they are nearer than this, in steps of a colour
ADDRESS = "https://archive.org/download/unfavorablesemicircle_201912/other/"
CULLET = "\u2650\u2650CULLET.mp4"
SHA1 = "b249089549110e02c22bde0154951cce45cacd2f"  # the checksum that the Internet Archive states


# ------------------------------------------------ The rule of Blender


def blender_rule(halvings):
    """Returns the small faces in Blender's order. A face is written as its four corners, and a
    corner as its place (across, down) on a larger face that is `size` steps wide."""
    size = 2**halvings
    half = size // 2
    corners = [(0, 0), (size, 0), (size, size), (0, size)]
    faces = []
    for quarter in range(4):
        corner = np.array(corners[quarter])
        # One step from the middle towards the middle of the next side, and one towards that of
        # the side before
        towards_next = ((corner + corners[(quarter + 1) % 4]) // 2 - half) // half
        towards_last = ((corner + corners[quarter - 1]) // 2 - half) // half

        def point(a, b):
            return tuple((half + a * towards_next + b * towards_last).tolist())

        for row in range(half):
            for place in range(half):
                faces.append(
                    [
                        point(place, row),
                        point(place, row + 1),
                        point(place + 1, row + 1),
                        point(place + 1, row),
                    ]
                )
    return faces


def other_rules(faces):
    """The same small faces in other orders. Each could be the rule of some other program."""
    quarter = len(faces) // 4
    shuffled = [faces[k] for k in np.random.default_rng(0).permutation(len(faces))]
    return {
        "plain rows across the whole face": sorted(
            faces, key=lambda f: (min(y for x, y in f), min(x for x, y in f))
        ),
        "each face begun one corner later": [f[1:] + f[:1] for f in faces],
        "each face the other way round": [[f[0], f[3], f[2], f[1]] for f in faces],
        "quarters 1, 3, 2, 4": faces[:quarter]
        + faces[2 * quarter : 3 * quarter]
        + faces[quarter : 2 * quarter]
        + faces[3 * quarter :],
        "small faces shuffled": shuffled,
    }


def pairs_of_one_point(faces):
    """All pairs of corners that are the same point by the rule. Corners are counted through the
    group."""
    points = [corner for face in faces for corner in face]
    return np.array(
        [(i, j) for i in range(len(points)) for j in range(i) if points[i] == points[j]]
    )


# ------------------------------------------------ The colours


def video_colours(video):
    """One colour for each frame, the average of the whole picture."""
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
            "scale=8:8:flags=area+accurate_rnd+full_chroma_int",
            "-pix_fmt",
            "rgb24",
            "-f",
            "rawvideo",
            "-",
        ],
        stdout=subprocess.PIPE,
    )
    colours = []
    while block := ffmpeg.stdout.read(8 * 8 * 3 * 4000):  # 4,000 frames at a time
        colours.append(
            np.frombuffer(block, np.uint8).reshape(-1, 64, 3).mean(axis=1, dtype=np.float32)
        )
    if ffmpeg.wait() or not colours:
        sys.exit(f"ffmpeg could not read {video!r}.")
    return np.concatenate(colours)


def picture_colours(picture):
    """POINT is 5,819 short clips. The community put their colours into one picture, 44 pixels for
    a clip. Where a clip is missing the picture is transparent, and the colours are marked as
    unknown (NaN)."""
    pixels = subprocess.run(
        [
            "ffmpeg",
            "-nostdin",
            "-v",
            "error",
            "-i",
            picture,
            "-pix_fmt",
            "rgba",
            "-f",
            "rawvideo",
            "-",
        ],
        stdout=subprocess.PIPE,
        check=True,
    ).stdout
    pixels = np.frombuffer(pixels, np.uint8).reshape(-1, 4)[: 5819 * 44]
    colours = pixels[:, :3].astype(np.float32)
    colours[pixels[:, 3] == 0] = np.nan
    return colours


def cut_into_groups(colours, small_faces, begin=0):
    """Returns groups x corners x 3. Of the six colours of a face, the 4th and 6th repeat the 3rd
    and 1st."""
    colours = colours[6 * begin :]
    length = 6 * small_faces
    groups = colours[: len(colours) // length * length].reshape(-1, small_faces, 6, 3)
    return groups[:, :, [0, 1, 2, 4]].reshape(len(groups), -1, 3)


# ------------------------------------------------ The test


def share_of_equal_pairs(groups, pairs):
    apart = np.linalg.norm(groups[:, pairs[:, 0]] - groups[:, pairs[:, 1]], axis=2)
    known = ~np.isnan(apart)
    return np.mean(apart[known] < EQUAL)


def test(name, colours, halvings):
    faces = blender_rule(halvings)
    groups = cut_into_groups(colours, len(faces))
    pairs = pairs_of_one_point(faces)
    known = set(map(tuple, pairs.tolist()))
    print(
        f"\n{name}: {len(groups):,} groups of {len(faces)} small faces; "
        f"{len(pairs)} pairs of corners in a "
        "group must be equal"
    )
    print(f"   {'Blender':42}{share_of_equal_pairs(groups, pairs):6.1%} are equal")
    for rule, others in other_rules(faces).items():
        only_here = [
            pair for pair in pairs_of_one_point(others).tolist() if tuple(pair) not in known
        ]
        share = share_of_equal_pairs(groups, np.array(only_here))
        print(
            f"   {'CONTROL, ' + rule:42}{share:6.1%} of {len(only_here)} pairs "
            "that only this rule names"
        )
    moved = cut_into_groups(colours, len(faces), begin=1)
    print(
        f"   {'CONTROL, groups begun one face late':42}{share_of_equal_pairs(moved, pairs):6.1%}"
    )


def download():
    if not os.path.exists(CULLET):
        address = ADDRESS + urllib.parse.quote(CULLET)
        print("downloading", address, flush=True)
        try:
            urllib.request.urlretrieve(address, CULLET + ".part")
        except OSError as error:
            sys.exit(f"The download failed: {error}\nThe file can be saved by hand from there.")
        os.rename(CULLET + ".part", CULLET)
    with open(CULLET, "rb") as file:
        if hashlib.file_digest(file, "sha1").hexdigest() != SHA1:
            sys.exit(f"{CULLET} is not the file expected. Delete it and try again.")
    return CULLET


if __name__ == "__main__":
    words = sys.argv[1:]
    if not words or words[0] in ("-h", "--help"):
        sys.exit(print(__doc__))
    if not shutil.which("ffmpeg"):
        sys.exit(
            "This program needs ffmpeg, a free program that decodes videos: https://ffmpeg.org"
        )
    for word in [download()] if words == ["download"] else words:
        if not os.path.isfile(word):
            sys.exit(
                f"There is no file {word!r} here. Run the program without words for help."
            )
        if word.lower().endswith(".png"):
            test("POINT", picture_colours(word), halvings=2)
        else:
            test("CULLET", video_colours(word), halvings=3)
    print(
        "\nIf Blender's rule is right, nearly all pairs it names are equal, "
        "up to the errors of the video."
        "\nThe pairs that only another rule names are then hardly ever equal."
    )
