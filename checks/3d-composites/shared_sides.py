r"""Turns videos of plain colours into 3D shapes, and tests that they are shapes. Written to be
read.

    python3 shared_sides.py VIDEO [VIDEO ...]    tests videos that are in the folder
    python3 shared_sides.py download NAME        fetches a video first. NAME is DIAGONAL (5 MB),
                                                 SLIM (four videos, 36 MB), BREADTH (62 MB) or
                                                 CULLET (236 MB)
    python3 shared_sides.py POINT_composite.full.png
                                                 POINT, from the community's picture of its colours

THE IDEA. A colour is three numbers: red, green and blue. Three numbers are also a place in space.
So a video of plain colours is a list of places. In some videos three frames are the three corners
of a triangle, and all triangles together are the surface of a solid thing.

THE TEST. On the surface of a solid, all triangles are listed the same way round, say clockwise.
Then two neighbours pass along the side they share in OPPOSITE directions:

         B
       / | \         the left triangle   A B C   goes from B to C,
      A  |  D        the right triangle  C B D   goes from C to B.
       \ | /
         C

A flat picture or a slow change of colour has no reason to obey this rule. There, both directions
are equally frequent: 50%.

THE CONTROL. The same count, with the groups of three begun one and two frames too late. The
colours and their order are the same, only the triangles are wrong. The rule must then fail.

EXPECTED, share of opposite directions, and the two controls:
    CULLET 97%, 14%, 33%     SLIM 96%, 38%, 38%       BREADTH 1 85%, 23%, 39%
    POINT  98%, 44%, 16%     DIAGONAL 81%, 44%, 47%   LOCK, a flat picture: 49%, 51%, 46%
A control far below 50% is no fault: wrongly cut triangles can repeat a side in the same direction.
The rule fails there too.

LIMITS. The sides must be longer than the errors of the video. The squares of STEM are too small:
it gives 65%, 56%, 61%, which shows nothing. The program shape.py tests STEM in another way.

GIVEN, because the wiki found it by other tests: in CULLET, POINT, STEM and BREADTH two triangles
in a row are the two halves of one four-cornered face, so their common side is not counted.
BREADTH left out 12 of every 102 places of its list. SLIM has two frames too many at the start of
each video. CHOSEN, once for all videos and after a few trials: the numbers EQUAL, LONG and WIDE
below.

WRITES for each list NAME.obj, the triangles, for Blender and other 3D programs, and NAME.png, a
picture. Needs Python 3, numpy and ffmpeg.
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
LONG = 3.0  # a side counts if it is longer than this
WIDE = 1.5  # and if the third corner is at least this far away from it
REACH = 64  # each triangle is compared with the next 64 of the list

ADDRESS = "https://archive.org/download/unfavorablesemicircle_201912/"
DOWNLOADS = {  # path at the Internet Archive, and the checksum (SHA-1) that it states
    "DIAGONAL": [
        ("youtube2/\u2650DIAGONAL-9m3XuGbURi4.webm", "b623fa7541adc0552612c5d6395807ab02ace170")
    ],
    "SLIM": [
        ("youtube2/\u2650SLIM 0-TZzDa-e1nJs.webm", "ac5bc1bc2d264914b276870ec25b95897146f323"),
        ("youtube2/\u2650SLIM 1-7aTUD2s0lDA.webm", "16ed954714d646ae9dcf92a0ec425adbddca971e"),
        ("youtube2/\u2650SLIM 2-lIx4kwmklU4.webm", "e4ec49d0f6a001da9cb5798d1f18075b23fd6288"),
        ("youtube2/\u2650SLIM 3-DezMGw0g5W0.webm", "40d9c00c16f99a6f589de6eba13bee0390cc1d35"),
    ],
    "BREADTH": [
        ("youtube2/\u2650BREADTH 1-YjNPCIEXtEU.webm", "9522833cf65f081026941ba166df130b883452df")
    ],
    "CULLET": [("other/\u2650\u2650CULLET.mp4", "b249089549110e02c22bde0154951cce45cacd2f")],
}


# ------------------------------------------------ From a video to a list of places


def fetch(name):
    """Downloads the videos of one name and returns the names of the files."""
    files = []
    for path, sha1 in DOWNLOADS[name]:
        file_name = os.path.basename(path)
        if not os.path.exists(file_name):
            address = ADDRESS + urllib.parse.quote(path)
            print("downloading", address, flush=True)
            try:
                urllib.request.urlretrieve(address, file_name + ".part")
            except OSError as error:
                sys.exit(
                    f"The download failed: {error}\nThe file can be saved by hand from there."
                )
            os.rename(file_name + ".part", file_name)
        with open(file_name, "rb") as file:
            if hashlib.file_digest(file, "sha1").hexdigest() != sha1:
                sys.exit(f"{file_name} is not the file expected. Delete it and try again.")
        files.append(file_name)
    return files


def frame_colours(video):
    """One colour for each frame, the average of the whole picture. That makes the small stray
    dots and the errors of the video compression small."""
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
    a clip. Where a clip is missing the picture is transparent, and the places are marked as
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
    places = pixels[:, :3].astype(np.float32)
    places[pixels[:, 3] == 0] = np.nan
    return places


def put_back_the_gaps(colours):
    """BREADTH sends 90 of every 102 places of its list. This gives each frame its number in the
    full list, by the rule on the wiki. Places that were not sent are unknown (NaN)."""
    number = (102 * np.arange(len(colours)) + 414) // 90
    places = np.full((number[-1] + 1, 3), np.nan, np.float32)
    places[number] = colours
    return places


def read_lists(files):
    """Returns for each list its name, its places and the number of triangles in one face. The
    videos of SLIM continue one another, so they are joined."""
    lists, slim = [], []
    for file in files:
        name = os.path.splitext(os.path.basename(file))[0].strip("\u2650")
        if file.lower().endswith(".png"):
            lists.append(("POINT", picture_colours(file), 2))
            continue
        colours = frame_colours(file)
        if "SLIM" in name:
            slim.append((name, colours[2:]))
        elif "BREADTH" in name:
            lists.append((name, put_back_the_gaps(colours), 2))
        else:
            two_halves = any(word in name for word in ("CULLET", "STEM", "POINT"))
            lists.append((name, colours, 2 if two_halves else 1))
    if slim:
        lists.append(("SLIM", np.concatenate([colours for _, colours in sorted(slim)]), 1))
    return lists


# ------------------------------------------------ The test


def cut_into_triangles(places, begin):
    places = places[begin:]
    return places[: len(places) // 3 * 3].reshape(-1, 3, 3)


def count_shared_sides(triangles, triangles_in_a_face):
    """Counts the sides that two triangles share: passed in opposite directions, and in the same
    one."""
    start = triangles  # side 0 goes from corner 0 to corner 1, and so on
    end = np.roll(triangles, -1, axis=1)
    side = end - start
    length = np.linalg.norm(side, axis=2)
    twice_the_area = np.linalg.norm(np.cross(side[:, 0], side[:, 1]), axis=1)[:, None]
    width = twice_the_area / np.maximum(length, 1e-6)
    usable = (length > LONG) & (width > WIDE)  # false for unknown places
    face = np.arange(len(triangles)) // triangles_in_a_face

    def equal(a, b):
        return np.linalg.norm(a - b, axis=1) < EQUAL

    opposite = same = 0
    for later in range(1, REACH + 1):
        other_face = face[:-later] != face[later:]
        for i in range(3):
            for j in range(3):
                pair = np.flatnonzero(usable[:-later, i] & usable[later:, j] & other_face)
                from_1, to_1 = start[pair, i], end[pair, i]
                from_2, to_2 = start[pair + later, j], end[pair + later, j]
                opposite += np.count_nonzero(equal(from_1, to_2) & equal(to_1, from_2))
                same += np.count_nonzero(equal(from_1, from_2) & equal(to_1, to_2))
    return opposite, same


def test(name, places, triangles_in_a_face):
    print(f"\n{name}: {len(places):,} places")
    for begin, words in enumerate(
        (
            "groups of three as sent",
            "CONTROL, begun one place late",
            "CONTROL, begun two places late",
        )
    ):
        opposite, same = count_shared_sides(cut_into_triangles(places, begin), triangles_in_a_face)
        if opposite + same < 20:
            print(f"   {words:31} only {opposite + same} shared sides found: too few to judge")
        else:
            print(
                f"   {words:31} {opposite + same:6,} shared sides, "
                f"{opposite / (opposite + same):4.0%} of them in opposite directions",
                flush=True,
            )


# ------------------------------------------------ The shape as a file and as a picture


def write_obj(triangles, name):
    """A text file that 3D programs open: a line for each corner, then one for each triangle."""
    with open(name, "w") as file:
        file.writelines(
            "v %.1f %.1f %.1f\n" % tuple(corner) for corner in triangles.reshape(-1, 3)
        )
        file.writelines(
            "f %d %d %d\n" % (i, i + 1, i + 2) for i in range(1, 3 * len(triangles), 3)
        )


def write_picture(triangles, name, size=800):
    """Looks at the shape from the side and a little from above. Every triangle is filled with 20
    dots. The farthest dots are drawn first, so that near parts cover them. A triangle is bright
    if it faces the light."""
    turn, tilt = np.radians(-35), np.radians(24)
    across = np.array([np.cos(turn), 0, np.sin(turn)])
    away = np.array([np.sin(turn) * np.cos(tilt), -np.sin(tilt), -np.cos(turn) * np.cos(tilt)])
    view = np.stack([across, np.cross(across, away), away], axis=1).astype(np.float32)
    triangles = triangles[:200000]
    corners = triangles @ view
    low, high = np.percentile(
        corners.reshape(-1, 3), (0.3, 99.7), axis=0
    )  # a few lone dots may be cut off
    corners = (corners - (low + high) / 2) * 0.9 * size / (high - low)[:2].max()
    slope = np.cross(corners[:, 1] - corners[:, 0], corners[:, 2] - corners[:, 0])
    slope /= np.linalg.norm(slope, axis=1, keepdims=True) + 1e-9
    light = (35 + 215 * np.abs(slope @ [0.48, 0.64, 0.6])).astype(np.uint8)
    share = (
        np.random.default_rng(0).dirichlet([1, 1, 1], 20).astype(np.float32)
    )  # places in a triangle
    dots = np.einsum("dc,tcx->tdx", share, corners).reshape(-1, 3)
    order = np.argsort(-dots[:, 2])
    column = (size / 2 + dots[order, 0]).astype(int)
    row = (size / 2 - dots[order, 1]).astype(int)
    seen = (column >= 0) & (column < size) & (row >= 0) & (row < size)
    picture = np.full((size, size), 12, np.uint8)
    picture[row[seen], column[seen]] = np.repeat(light, 20)[order][seen]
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
            "gray",
            "-s",
            f"{size}x{size}",
            "-i",
            "-",
            "-frames:v",
            "1",
            "file:" + name,
        ],
        input=picture.tobytes(),
        check=True,
    )


def main(files):
    lists = read_lists(files)
    for name, places, triangles_in_a_face in lists:
        test(name, places, triangles_in_a_face)
        triangles = cut_into_triangles(places, 0)
        triangles = triangles[~np.isnan(triangles).any(axis=(1, 2))]
        write_obj(triangles, name + ".obj")
        write_picture(triangles, name + ".png")
        print(f"   wrote {name}.obj, {len(triangles):,} triangles, and {name}.png")
    print(
        "\nA surface: most shared sides are passed in opposite directions, "
        "and only if the groups of three"
        "\nbegin at the right place. About 50%, or nothing found: "
        "no surface is shown by this test."
    )
    if any(name == "SLIM" for name, _, _ in lists):
        print(
            "SLIM: the triangles are right, but the picture shows only a cloud. "
            "Its colours tell WHICH"
            "\ncorners are the same and not WHERE they are. slim_surface.py goes on from here."
        )


if __name__ == "__main__":
    words = sys.argv[1:]
    if not words or words[0] in ("-h", "--help"):
        sys.exit(print(__doc__))
    if not shutil.which("ffmpeg"):
        sys.exit(
            "This program needs ffmpeg, a free program that decodes videos: https://ffmpeg.org"
        )
    if words[0] == "download":
        if len(words) != 2 or words[1] not in DOWNLOADS:
            sys.exit(
                "After the word download one of these names is needed: " + ", ".join(DOWNLOADS)
            )
        words = fetch(words[1])
    for word in words:
        if not os.path.isfile(word):
            sys.exit(
                f"There is no file {word!r} here. Run the program without words for help."
            )
    main(words)
