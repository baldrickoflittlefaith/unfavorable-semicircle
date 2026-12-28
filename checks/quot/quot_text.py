"""Reads the text in the sound of the video QUOT and finds the shape of its frames.
Written to be read.

    python3 quot_text.py            downloads QUOT (0.2 MB)
    python3 quot_text.py FILE       uses another copy of QUOT

PART 1, THE FRAMES. The video has 121 frames, each nearly one color. If they are the pixels of a
picture, a pixel usually resembles the one above it. Every width from 4 to 40 is tried.
   CONTROL: the frames in random order, 2,000 times.

PART 2, THE SOUND plays numbers, 100 a second, which are the codes of letters (A is 65, B is 66
...). The text is "Estab Discon", again and again. Only every fourth character is heard. This is
what remains when a text file is played as 32-bit sound, or as 16-bit stereo of which one side is
kept.
   1. The coder of the sound (Opus) takes out the lowest pitches. Its two filters are undone, with
      the constants that its makers published.
   2. One height is read 100 times a second, from the first moment on.
   3. From 7.45 seconds almost to the end the lines alternate: two copies, one copy, one copy. This
      text is written out, reduced to every fourth character, and laid along the heights at every
      possible start.
   4. Each height is turned into the nearest code of the 13 characters that occur in the text. The
      share that gives the character expected is counted, at the best start.
   CONTROLS: every, every second, third and fifth character; the letters of "Estab Discon" in 200
   random orders; the text backward.
   The likeness (correlation) is printed as well, but proves nothing: the ends of the lines have
   codes far below those of the letters, so any text with ends of lines at the same places reaches
   nearly 1.

GIVEN. The text and its order of lines, which the wiki found; the program tests them and does not
find them.
Needs Python 3, numpy and ffmpeg.

EXPECTED. Part 1: width 11, 0.86; random orders 0.4 at most. Part 2: 98% of the characters as
expected with every fourth character. Other steps 15% at most, the text backward 30%, random
orders 50%.
"""
import os
import shutil
import subprocess
import sys
import urllib.parse
import urllib.request
import zlib

import numpy as np

ARCHIVE = ("https://archive.org/download/unfavorable-semicircle-archive/"
           "Unfavorable%20Semicircle%20Archive.rar/")
FIRST_CHANNEL = "Unfavorable Semicircle Archive/First Youtube/"
QUOT = ("", "\u2650QUOT.mkv", "668db5c6")
RATE = 48000
TEXT = "Estab Discon"
START, END = 7.45, 10.08          # seconds: the part in which the lines alternate without a break


def fetch(folder, name, checksum):
    """
    Download one video, unless it is here already, and compare its checksum with the archive's.
    """
    if not os.path.exists(name):
        address = ARCHIVE + urllib.parse.quote(FIRST_CHANNEL + folder + name, safe="")
        print("downloading", name, flush=True)
        try:
            urllib.request.urlretrieve(address, name + ".part")
        except OSError as error:
            sys.exit(f"The download failed: {error}\nThe video is at {address}\n"
                     f"It can also be saved in this folder under the name {name}")
        os.rename(name + ".part", name)
    with open(name, "rb") as file:
        if f"{zlib.crc32(file.read()):08x}" != checksum:
            sys.exit(f"{name} is not the file expected. Delete it and try again.")
    return name


def read_frames(video, size):
    """All frames as numbers: frame, row, column, and red, green or blue."""
    raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", video, "-map", "0:v:0",
                          "-fps_mode",
                          "passthrough", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                         stdout=subprocess.PIPE).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, size, size, 3)


# ------------------------------------------------------------ Part 1

def row_likeness(brightness, width):
    """The likeness of each frame with the one a row earlier."""
    return np.corrcoef(brightness[width:], brightness[:-width])[0, 1]


def test_frames(video):
    brightness = read_frames(video, 50).astype(float).mean(axis=(1, 2, 3))
    widths = range(4, 41)
    alike = [row_likeness(brightness, width) for width in widths]
    order = np.argsort(alike)[::-1][:3]
    print(f"1. THE FRAMES: {len(brightness)}, which is 11 x 11")
    print("   likeness of neighboring rows, best widths:",
          ", ".join(f"{widths[i]}: {alike[i]:.2f}" for i in order))
    chance = np.random.default_rng(1)
    random = [row_likeness(chance.permutation(brightness), 11) for _ in range(2000)]
    print(f"   CONTROL, 2,000 random orders at a width of 11: {max(random):.2f} at most")
    if len(brightness) == 121:
        square = brightness.reshape(11, 11)
        print(f"   average brightness of the two outer rings "
              f"{(square.sum() - square[2:-2, 2:-2].sum()) / (121 - 49):.1f}, of the middle nine "
              "pixels "
              f"{square[4:7, 4:7].mean():.1f}")


# ------------------------------------------------------------ Part 2

def undo_coder_filter(sound):
    """
    Opus takes the lowest pitches out twice, each time keeping a running level. This adds it again.
    """
    share = 4 * 3 / RATE                             # the coder's constant for 3 hertz
    for _ in range(2):
        sound = sound + share * np.r_[0, np.cumsum(sound)[:-1]]
    return sound


def without_drift(values, width):
    """
    The level still wanders slowly. The average of `width` neighbors is taken away. The text
    repeats after 27 heights, so with that width its letters are not touched.
    """
    padded = np.pad(values, width // 2, mode="edge")
    return values - np.convolve(padded, np.ones(width) / width, "valid")[:len(values)]


def every(text, step, length):
    """
    Every `step`-th character of the text repeated without end, at every start: one row for each.
    """
    codes = np.array([ord(character) for character in text], float)
    starts = np.arange(len(codes))[:, None]
    return codes[(starts + step * np.arange(length)) % len(codes)]


def best_fit(heights, text, step):
    """
    The start at which most characters come out as expected: the share, the likeness, and what is
    read.
    """
    results = []
    for codes in every(text, step, len(heights)):
        level = without_drift(codes, 27)
        if level.std() > 0:
            share, read = share_read(heights, codes, level)
            results.append((share, np.corrcoef(level, heights)[0, 1], read))
    return max(results, key=lambda result: result[0])


def lines(word):
    return word + word + "\r\n" + word + "\r\n" + word + "\r\n"


def share_read(heights, codes, level):
    """
    Turns heights into characters. `codes` are those expected and `level` the same without their
    slow part. The scale is fitted once. The slow part, which the sound has lost, is taken from the
    text expected: a help that every control gets as well.
    """
    kinds = np.unique([ord(character) for character in lines(TEXT)])
    read = heights * (heights @ level) / (heights @ heights) + codes - level
    nearest = kinds[np.argmin(np.abs(read[:, None] - kinds), axis=1)]
    return np.mean(nearest == codes), nearest


def test_sound(video):
    raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", video, "-map", "0:a:0", "-ac",
                          "1",
                          "-ar", str(RATE), "-f", "f32le", "-"], stdout=subprocess.PIPE).stdout
    sound = undo_coder_filter(np.frombuffer(raw, "<f4").astype(float))
    heights = sound[::RATE // 100][int(START * 100):int(END * 100)]
    heights = without_drift(heights, 27)
    print(f"\n2. THE SOUND from {START} to {END} s: {len(heights)} heights, against {TEXT!r} in "
          "lines of "
          "two, one and one")
    read = None
    for step in (4, 1, 2, 3, 5):
        share, alike, characters = best_fit(heights, lines(TEXT), step)
        read = characters if read is None else read
        title = "every 4th character" if step == 4 else f"CONTROL, step of {step}"
        print(f"   {title:32} {share:4.0%} of the characters as expected   (likeness {alike:.2f})")
    share, alike, _ = best_fit(heights, lines(TEXT)[::-1], 4)
    print(f"   {'CONTROL, the text backward':32} {share:4.0%}   (likeness {alike:.2f})")
    chance = np.random.default_rng(1)
    orders = ["".join(chance.permutation(list(TEXT))) for _ in range(200)]
    random = [best_fit(heights, lines(order), 4)[:2] for order in orders]
    print(f"   {'CONTROL, letters in random order':32} {max(random)[0]:4.0%} at most in 200 orders"
          f"   (likeness {max(alike for _, alike in random):.2f} at most)")
    shown = "".join(chr(code) for code in read[:54]).replace("\r", "<CR>").replace("\n", "<LF>")
    print(f"   the first two rounds as read: {shown}")
    print("   (every fourth letter of the text: Ebs, tDo, ain, s c, and the ends of lines)")


def main(arguments):
    if len(arguments) > 1 or "-h" in arguments or "--help" in arguments:
        sys.exit(print(__doc__))
    if arguments and not os.path.isfile(arguments[0]):
        sys.exit(f"There is no file {arguments[0]!r} here. Run the program with -h for help.")
    if not shutil.which("ffmpeg"):
        sys.exit("This program needs ffmpeg, a free program that decodes videos: "
                 "https://ffmpeg.org")
    video = arguments[0] if arguments else fetch(*QUOT)
    test_frames(video)
    test_sound(video)

if __name__ == "__main__":
    main(sys.argv[1:])
