"""Reads the sound of CULLET as a text and compares the text with the picture. Written to be read.

    python3 cullet_sound.py VIDEO        the video CULLET, if it is in the folder
    python3 cullet_sound.py download     fetches it (236 MB) from the Internet Archive first

WHAT IT SHOWS. The picture of CULLET is one plain colour for each frame. The sound is a hum. The
hum is a text: a computer stores every character as a number (the digit 1 is 49, the comma is 44),
and here these numbers are the heights of the sound wave, 300 a second. Each line of the text is
three numbers, and they are the red, green and blue of one frame: line 1 is frame 1, line 2 is
frame 2, and so on through the whole video.

HOW IT IS READ
  1. A character lasts 147 samples of the sound. One height is taken for each, at the same moment
     of every character. The best moment is the one at which the heights lie nearest to numbers
     that may occur.
  2. A line ends with the two characters 13 and 10. They lie far below all others, so no line is
     missed.
  3. Between two line ends stand digits (48 to 57) and two commas (44). All places for the commas
     are tried, and the one that fits the heights best is taken. Then each digit is the nearest
     number.

THE TESTS
  A. Line n is compared with frame n: are all three numbers within 3 of each other?
     EXPECTED: 51% of the lines. CONTROL, the lines in random order: 0.4%.
  B. Is line n as long as the text of the colour of frame n would be? Lengths are read almost
     without error, because the line ends are so clear.
     EXPECTED: 99%. CONTROL, the lines in random order: 44%.
  C. Six frames draw one four-cornered face: corners 1, 2, 3, 3, 4, 1. So in every six lines the
     4th must repeat the 3rd exactly, and the 6th the 1st.
     EXPECTED: 37% and 29%. CONTROL, other neighbours: 9 to 10%.

WHY NOT 100%. YouTube compressed the sound. That blurs the wave, and neighbouring digits differ by
only 1 of 256, so a good half of the lines have one digit wrong. A longer program of this project,
which takes the blur back, reaches 96% in test A and 87% in test C. Here the simple reading is
enough: chance gives almost nothing.
Needs Python 3, numpy and ffmpeg, and 1 GB of memory.
"""

import hashlib
import os
import shutil
import subprocess
import sys
import urllib.parse
import urllib.request

import numpy as np

SAMPLES = 147  # 44,100 samples a second, 300 characters a second
MAY_OCCUR = np.array([10, 13, 44] + list(range(48, 58)))  # line end, comma, digits
ADDRESS = "https://archive.org/download/unfavorablesemicircle_201912/other/"
CULLET = "\u2650\u2650CULLET.mp4"
SHA1 = "b249089549110e02c22bde0154951cce45cacd2f"  # the checksum that the Internet Archive states


# ------------------------------------------------ The two halves of the video


def frame_colours(video):
    """The picture: one colour for each frame, the average of the whole picture, rounded."""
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
    return np.concatenate(colours).round().astype(int)


def heights_of_the_wave(video):
    """The sound: for each character 21 heights, taken at 21 moments. A sound program shows
    heights from -1 to +1; here they are counted from 0 to 255, as the bytes of a file."""
    ffmpeg = subprocess.Popen(
        [
            "ffmpeg",
            "-nostdin",
            "-v",
            "error",
            "-i",
            video,
            "-vn",
            "-ac",
            "1",
            "-ar",
            "44100",
            "-f",
            "s16le",
            "-",
        ],
        stdout=subprocess.PIPE,
    )
    parts = []
    while block := ffmpeg.stdout.read(2 * SAMPLES * 20000):
        wave = np.frombuffer(block, "<i2")
        wave = wave[: len(wave) // SAMPLES * SAMPLES].reshape(-1, SAMPLES)
        parts.append(wave[:, ::7].astype(np.float32) / 256 + 128)
    return np.concatenate(parts)


# ------------------------------------------------ From the wave to the text


def best_moment(heights):
    """At which of the 21 moments do the heights lie nearest to numbers that may occur?"""
    trial = heights[100000:120000]
    nearest = np.abs(trial[:, :, None] - MAY_OCCUR).min(axis=2)
    errors = np.sqrt((nearest**2).mean(axis=0))
    print(
        f"   best moment: sample {7 * errors.argmin()} of {SAMPLES}; "
        f"heights lie {errors.min():.2f} from a "
        f"number that may occur, at the worst moment {errors.max():.1f}"
    )
    return heights[:, errors.argmin()]


def find_lines(heights):
    """Returns where each line begins and how many characters it has. The silence before and after
    the text has the height 128. Two low characters in a row, 13 and 10, end a line."""
    first = np.flatnonzero(heights < 100)[0]
    low = heights < 30
    ends = np.flatnonzero(low[:-1] & low[1:])
    begins = np.concatenate([[first], ends[:-1] + 2])
    return begins, ends - begins


def read_lines(heights, begins, lengths):
    """Returns three numbers for each line, or -999 where no layout is possible."""
    numbers = np.full((len(begins), 3), -999)
    for length in np.unique(lengths):
        rows = np.flatnonzero(lengths == length)
        wave = heights[begins[rows][:, None] + np.arange(length)]
        least = np.full(len(rows), np.inf)
        for red in (1, 2, 3):  # how many digits each number has
            for green in (1, 2, 3):
                blue = length - 2 - red - green
                if blue not in (1, 2, 3):
                    continue
                commas = [red, red + 1 + green]
                places = [k for k in range(length) if k not in commas]
                digits = np.clip(np.round(wave[:, places]), 48, 57)
                error = ((wave[:, places] - digits) ** 2).sum(axis=1)
                error += ((wave[:, commas] - 44) ** 2).sum(axis=1)
                values = as_numbers(digits.astype(int) - 48, (red, green, blue))
                better = (error < least) & (values.max(axis=1) <= 255)
                least[better] = error[better]
                numbers[rows[better]] = values[better]
    return numbers


def as_numbers(digits, how_many):
    """The digits 1 8 1 1 1 4 6 with how_many = (3, 2, 2) are the numbers 181, 11 and 46."""
    values, at = [], 0
    for count in how_many:
        value = np.zeros(len(digits), int)
        for place in range(at, at + count):
            value = 10 * value + digits[:, place]
        values.append(value)
        at += count
    return np.stack(values, axis=1)


# ------------------------------------------------ The tests


def compare(lines, lengths, colours):
    colours = colours[: len(lines)]
    lengths_of_colours = np.array([len("%d,%d,%d" % tuple(colour)) for colour in colours.tolist()])
    shuffled = np.random.default_rng(0).permutation(len(lines))

    def near(order):
        return np.mean(np.abs(lines[order] - colours).max(axis=1) <= 3)

    def same_length(order):
        return np.mean(lengths[order] == lengths_of_colours)

    in_order = np.arange(len(lines))
    print(
        f"A. line n within 3 of frame n:              {near(in_order):6.1%}   "
        f"CONTROL, lines in random order {near(shuffled):.1%}"
    )
    print(
        "   the same in ten parts of the video:     ",
        *[
            f"{np.mean(np.abs(part - other).max(axis=1) <= 3):.0%}"
            for part, other in zip(np.array_split(lines, 10), np.array_split(colours, 10))
        ],
    )
    print(
        f"B. line n as long as the text of frame n:   {same_length(in_order):6.1%}   "
        f"CONTROL, lines in random order {same_length(shuffled):.1%}"
    )

    six = lines[: len(lines) // 6 * 6].reshape(-1, 6, 3)
    equal = [np.mean((six[:, k] == six[:, (k + 1) % 6]).all(axis=1)) for k in range(6)]
    print("C. exactly equal lines in a group of six:")
    print(
        f"   lines 3 and 4 {equal[2]:.1%}, lines 6 and 1 {equal[5]:.1%}   "
        "CONTROL, other neighbours "
        + ", ".join(f"{equal[k]:.1%}" for k in (0, 1, 3, 4))
    )


def main(video):
    print("reading the sound", flush=True)
    heights = best_moment(heights_of_the_wave(video))
    begins, lengths = find_lines(heights)
    print(f"   {len(lengths):,} lines, {lengths.min()} to {lengths.max()} characters long")
    lines = read_lines(heights, begins, lengths)
    print("reading the picture", flush=True)
    colours = frame_colours(video)
    print(f"   {len(colours):,} frames\n")
    print("lines 1 to 6 of the text:  ", "  ".join("%d,%d,%d" % tuple(line) for line in lines[:6]))
    print(
        "frames 1 to 6 of the video:",
        "  ".join("%d,%d,%d" % tuple(line) for line in colours[:6]),
        "\n",
    )
    compare(lines, lengths, colours)
    print("\nIf the sound were not this list, A would be as low in order as in random order.")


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
    if len(words) != 1 or words[0] in ("-h", "--help"):
        sys.exit(print(__doc__))
    if not shutil.which("ffmpeg"):
        sys.exit(
            "This program needs ffmpeg, a free program that decodes videos: https://ffmpeg.org"
        )
    if words[0] != "download" and not os.path.isfile(words[0]):
        sys.exit(
            f"There is no file {words[0]!r} here. Run the program without words for help."
        )
    main(download() if words[0] == "download" else words[0])
