"""Calculates in which order the 3D program Blender lists the pieces of a grid that is cut up four
times, and compares this list with the frames of MOTH. Written to be read.

    python3 moth_order.py VIDEO [VIDEO ...]    tests the videos of MOTH that are in the folder
    python3 moth_order.py download             fetches MOTH 0 (93 MB) from the Internet Archive
    python3 moth_order.py download 55          fetches MOTH 0 and MOTH 55 (84 MB more)

WHAT IT SHOWS. MOTH reads a chart of 99 x 99 colors again and again, in a strange order: some
rows forward and slowly, all rows backward and fast, and so on. The program does not look at the
video to find that order. It cuts up a grid by four rules and gets a list of 2,509,056 small
squares. Each square stands for six frames. Then it asks whether a frame has the color of the
grid at the calculated place.

THE FOUR RULES, for a list in the memory of a computer:
  1. A square is cut into four. One quarter keeps the place of the square in the list, and three
     are new.
  2. The squares are cut from the last in the list to the first.
  3. A new piece goes to a free place, if there is one, and otherwise to the end of the list. The
     place that was freed last is used first.
  4. "Split" puts a copy of every square at the end, in order, and then deletes the originals from
     the first to the last. So it leaves free places at the start.
The steps are: cut, split, cut, cut, cut.

GIVEN. The grid has 99 x 99 squares, and a square is sent as six frames. The chart has no steps in
it: its color changes evenly along the rows and down the columns. How much it changes is measured
in one tenth of the frames of the first video, by least squares, and all other frames are
predicted.

THE CONTROLS. The same with split left out or made at another time, and with the list moved.

EXPECTED for MOTH 0: the calculated order misses by 1.3 levels on average (a level is one step of
a color, from 0 to 255). The controls miss by 50 or more. MOTH 55 is predicted as well as MOTH 0.
It lies 3 levels in front of it, because the fourth reading of the chart is sent on a sheet of its
own. The program knows the rules, not Blender itself. Another program with the same four rules
would do. mnat, a member of the community, published this explanation on December 25, 2026.

Writes moth-chart.png, the colors of the first video put at their calculated places.
Needs Python 3, numpy and ffmpeg.
"""

import hashlib
import os
import re
import shutil
import subprocess
import sys
import urllib.parse
import urllib.request

import numpy as np

GRID = 99  # squares in a row and rows in the grid
FRAMES = 6  # frames for one small square
DELETED = -1  # marks a place in the list whose square was deleted
STEPS = ("cut", "split", "cut", "cut", "cut")
OTHER_STEPS = (
    ("cut", "cut", "cut", "cut"),
    ("split", "cut", "cut", "cut", "cut"),
    ("cut", "cut", "split", "cut", "cut"),
    ("cut", "cut", "cut", "split", "cut"),
)
ADDRESS = "https://archive.org/download/unfavorablesemicircle_201912/youtube2/"
VIDEOS = {
    "0": ("\u2650MOTH 0-ajEWrLnaQfQ.webm", "b7ca2f1d03e061e4f1cf98572ce64095d94d18d0"),
    "55": ("\u2650MOTH 55-4J8WBi3Npwo.webm", "555ed5f13638b8488c23a3a498e5d71b19e7326f"),
}


# ------------------------------------------------ The list, from the four rules


def cut(squares, free):
    """Cuts every square into four. In the list a piece is written as the number of the large
    square of the grid that it comes from, because all pieces of a large square have almost the
    same color."""
    in_order = squares[squares != DELETED][::-1]  # rule 2: from the last to the first
    new = np.repeat(in_order, 3)  # rule 1: one keeps its place, three are new
    last_freed_first = free[::-1]  # rule 3
    into_free = min(len(new), len(free))
    squares = squares.copy()
    squares[last_freed_first[:into_free]] = new[:into_free]
    return np.concatenate([squares, new[into_free:]]), last_freed_first[into_free:][::-1]


def split(squares, free):
    """Rule 4: the copies go to the end, and the places of the originals become free."""
    if len(free):
        raise ValueError("the rules here cover a split only while no place is free")
    originals = np.arange(len(squares))
    return np.concatenate([np.full(len(squares), DELETED), squares]), originals


def calculated_list(steps):
    """Returns for every small square, in the order of the list, the large square that it belongs
    to."""
    squares, free = np.arange(GRID * GRID), np.arange(0)
    for step in steps:
        squares, free = (cut if step == "cut" else split)(squares, free)
    return squares[squares != DELETED]


# ------------------------------------------------ The videos


def frame_colours(video):
    """One color for each frame, the average of the whole picture."""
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


def number_of(video):
    found = re.search(r"MOTH[ _-]*(\d+)", os.path.basename(video))
    if not found:
        sys.exit(f"The name of {video!r} must contain MOTH and the number of the video.")
    return int(found.group(1))


def place_in_series(number):
    """The videos continue one another, a million frames each. MOTH 47 ends 1,668 frames early, so
    all later videos begin that much earlier. MOTH 46 was never posted, but its frames count."""
    return number * 1000000 - (1668 if number > 47 else 0)


def read(video):
    """Returns the number of the video, its colors, and the place of its first frame in the
    series."""
    colours, number = frame_colours(video), number_of(video)
    if len(colours) == 1000001:  # in some copies the first frame is shown twice
        colours = colours[1:]
    print(f"   read MOTH {number}, {len(colours):,} frames", flush=True)
    return number, colours, place_in_series(number)


# ------------------------------------------------ The comparison


def squares_of_frames(small_squares, first_frame, count):
    """Which large square each frame shows, by the calculated list. After the last one it begins
    again."""
    return small_squares[(first_frame + np.arange(count)) // FRAMES % len(small_squares)]


def even_change(square):
    """What the color depends on: a constant, the row and the column. Least squares finds the
    amounts, and so also in which corner the counting begins and which way the rows run."""
    return np.stack([np.ones(len(square)), square // GRID, square % GRID], axis=1)


def measure_change(colours, squares):
    return np.linalg.lstsq(even_change(squares), colours, rcond=None)[0]


def usual_miss(colours, squares, change):
    """The largest of the three color errors of a frame, on average over the frames that are not
    black."""
    miss = np.abs(colours - even_change(squares) @ change)
    return miss[colours.max(axis=1) > 5].max(axis=1).mean()


def test_the_steps(colours, first_frame):
    """Every order gets its own amounts of change, from the same tenth of the frames."""
    tenth = np.random.default_rng(0).random(len(colours)) < 0.1
    print("\nsteps                           usual miss in the other nine tenths, in levels")
    for steps in (STEPS,) + OTHER_STEPS:
        squares = squares_of_frames(calculated_list(steps), first_frame, len(colours))
        change = measure_change(colours[tenth], squares[tenth])
        control = "" if steps == STEPS else "   CONTROL"
        print(
            f"{', '.join(steps):30s}"
            f"{usual_miss(colours[~tenth], squares[~tenth], change):6.1f}{control}"
        )
    squares = squares_of_frames(calculated_list(STEPS), first_frame, len(colours))
    return squares, measure_change(colours[tenth], squares[tenth])


def test_a_video(video, small_squares, change):
    """Another video, predicted with the amounts of the first. All its colors may lie on a sheet
    that is moved as a whole, so this distance is measured first and taken off."""
    _, colours, first_frame = read(video)
    across = np.cross(change[1], change[2])  # the direction at right angles to the sheet
    across /= np.linalg.norm(across)
    across *= np.sign(across.sum())
    for name, moved in (("at its place", 0), ("CONTROL, 200,000 frames later", 200000)):
        squares = squares_of_frames(small_squares, first_frame + moved, len(colours))
        apart = np.median((colours - even_change(squares) @ change) @ across)
        miss = usual_miss(colours - apart * across, squares, change)
        print(f"      {name:30s} usual miss {miss:5.1f}, distance of its sheet {apart:+.1f}")


def write_chart(colours, squares):
    """The average color of the frames of every large square, each drawn 6 x 6 pixels large."""
    frames = np.bincount(squares, minlength=GRID * GRID)
    chart = np.stack([np.bincount(squares, colours[:, i], GRID * GRID) for i in range(3)], axis=1)
    chart = (chart / np.maximum(frames, 1)[:, None]).round().clip(0, 255).astype(np.uint8)
    chart = chart.reshape(GRID, GRID, 3).repeat(6, axis=0).repeat(6, axis=1)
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
            f"{6 * GRID}x{6 * GRID}",
            "-i",
            "-",
            "-frames:v",
            "1",
            "moth-chart.png",
        ],
        input=chart.tobytes(),
        check=True,
    )


def main(videos):
    small_squares = calculated_list(STEPS)
    print(
        f"the four rules give a list of {len(small_squares):,} small squares, "
        f"{FRAMES * len(small_squares):,} frames"
    )
    _, colours, first_frame = read(videos[0])
    squares, change = test_the_steps(colours, first_frame)
    write_chart(colours, squares)
    print("wrote moth-chart.png")
    if videos[1:]:
        print("\nother videos, predicted with the chart of the first:")
    for video in videos[1:]:
        test_a_video(video, small_squares, change)
    print(
        "\nA miss of a few levels means that the frames show the squares in the "
        "calculated order. A miss of"
        "\n50 or more is what an order gives that has nothing to do with the video."
    )


def download(numbers):
    files = []
    for name, sha1 in (VIDEOS[number] for number in numbers):
        if not os.path.exists(name):
            address = ADDRESS + urllib.parse.quote(name)
            print("downloading", address, flush=True)
            try:
                urllib.request.urlretrieve(address, name + ".part")
            except OSError as error:
                sys.exit(
                    f"The download failed: {error}\nThe file can be saved by hand from there."
                )
            os.rename(name + ".part", name)
        with open(name, "rb") as file:
            if hashlib.file_digest(file, "sha1").hexdigest() != sha1:
                sys.exit(f"{name} is not the file expected. Delete it and try again.")
        files.append(name)
    return files


if __name__ == "__main__":
    words = sys.argv[1:]
    if not words or words[0] in ("-h", "--help"):
        sys.exit(print(__doc__))
    if not shutil.which("ffmpeg"):
        sys.exit(
            "This program needs ffmpeg, a free program that decodes videos: https://ffmpeg.org"
        )
    if words[0] == "download":
        if words[1:] not in ([], ["55"]):
            sys.exit(
                "After the word download only 55 can follow."
            )
        words = download(["0"] + words[1:])
    for word in words:
        if not os.path.isfile(word):
            sys.exit(
                f"There is no file {word!r} here. Run the program without words for help."
            )
    main(words)
