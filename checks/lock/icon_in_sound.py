"""Shows that the left side of LOCK's sound holds the icon of the game Hearthstone. Written to be read.

    python3 icon_in_sound.py ♐LOCK.mkv hearthstone-heroes-warcraft-2015-04-27.png

THE QUESTION. The height of the wave is taken as a row of numbers, and the numbers as the colors of
a picture, 256 pixels to a row, four numbers to a pixel (see-through, red, green, blue), 32 samples
of the sound to a number. Is the picture the icon of Hearthstone?

COMPARED WITH the icon of the game's edition for telephones, saved on April 27, 2015, by a site that
keeps old icons. The game's file for Windows, which the sound plays, is not needed. The two drawings
are not identical in every point, and the telephone's icon has no transparent edge. So only rows 52
to 141 are used, 0:36 to 1:37, where no voice is heard, and columns 21 to 236. The icon may be
moved by up to 6 pixels.

GIVEN. The start of the picture, at 1.218 seconds, was found with the help of the real icon. The
likeness is therefore not a prediction: it had the free choice of the start. The control with
other starts shows how little such a choice gains. The 256 pixels to a row do not need the icon,
and step 1 measures them from the sound alone.

CONTROLS. The icon mirrored, upside down, and with red and blue exchanged; other lengths of a row;
200 other starts.

The program writes icon_in_sound.png: the picture from the sound, and the icon beside it.
Needs Python 3, numpy, Pillow and ffmpeg.
"""
import os
import shutil
import subprocess
import sys

import numpy as np
from PIL import Image

RATE, NUMBER = 48000, 32           # samples a second; samples to one number
PIXEL = 4 * NUMBER
START, SIZE = 58480, 256           # the first sample of the picture: 1.218 seconds
ROWS, COLUMNS, MOVE = slice(51, 141), slice(20, 236), 6


def left_side(video):
    command = ["ffmpeg", "-nostdin", "-v", "error", "-i", video, "-t", "372", "-map", "0:a:0",
               "-af", "pan=mono|c0=c0", "-ar", str(RATE), "-f", "f32le", "-"]
    return np.frombuffer(subprocess.run(command, stdout=subprocess.PIPE).stdout, "<f4").astype(float)


def colors(sound, start, width=SIZE):
    """Red, green and blue of 256 rows. The see-through number is 255 nearly everywhere in an icon,
    so each color is measured from it. The rows run from right to left and are turned."""
    numbers = sound[start:start + width * SIZE * PIXEL].reshape(SIZE, width, 4, NUMBER).mean(axis=3)
    picture = (numbers[..., 1:] - numbers[..., :1])[:, ::-1]
    if width < SIZE:
        picture = np.pad(picture, ((0, 0), (0, SIZE - width), (0, 0)))
    return picture[:, :SIZE]


def likeness(icon, picture, moves=range(-MOVE, MOVE + 1, 2)):
    """The mean of the three colors, at the best small move of the icon."""
    best = -1.0
    part = picture[ROWS, COLUMNS]
    for down in moves:
        for across in moves:
            moved = np.roll(icon, (down, across), axis=(0, 1))[ROWS, COLUMNS]
            best = max(best, np.mean([np.corrcoef(moved[..., k].ravel(), part[..., k].ravel())[0, 1]
                                      for k in range(3)]))
    return best


def row_length(sound):
    """The number of pixels after which the see-through number repeats best, without the icon."""
    numbers = sound[START:START + SIZE * SIZE * PIXEL].reshape(-1, 4, NUMBER).mean(axis=2)
    numbers = numbers[ROWS.start * SIZE:ROWS.stop * SIZE]
    clear = numbers[:, 0] - numbers.mean(axis=1)
    found = {n: np.corrcoef(clear[n:], clear[:-n])[0, 1] for n in range(60, 400)}
    best = max(found, key=found.get)
    other = max(value for n, value in found.items() if abs(n - best) > 10)
    return best, found[best], other


def main(video, icon_name):
    sound = left_side(video)
    if len(sound) < 370 * RATE:
        sys.exit("This video has no sound of six minutes. The program needs LOCK.")
    if sound[START:START + SIZE * SIZE * PIXEL].std() == 0:
        sys.exit("The left side is silent. The program needs LOCK.")
    icon = Image.open(icon_name).convert("RGB").resize((SIZE, SIZE), Image.BICUBIC)
    icon = np.asarray(icon).astype(float)

    best, value, other = row_length(sound)
    print(f"1. pixels to a row, measured without the icon, from 60 to 399: {best}, at {value:.2f}; "
          f"any other length more than ten away {other:.2f} at most")
    picture = colors(sound, START)
    print(f"2. likeness of the picture in the sound with the icon: {likeness(icon, picture):.3f}")
    print(f"   CONTROL, the icon mirrored {likeness(icon[:, ::-1], picture):.3f}, "
          f"upside down {likeness(icon[::-1], picture):.3f}, "
          f"red and blue exchanged {likeness(icon[..., ::-1], picture):.3f}")
    widths = (240, 254, 255, 257, 258, 272)
    print("   CONTROL, other lengths of a row:",
          ", ".join(f"{n} {likeness(icon, colors(sound, START, n)):.3f}" for n in widths))
    chance = np.random.default_rng(0)
    starts = chance.integers(0, len(sound) - SIZE * SIZE * PIXEL, 200)
    others = [likeness(icon, colors(sound, int(start)), moves=(0,)) for start in starts
              if abs(start - START) > PIXEL * 8]
    print(f"   CONTROL, {len(others)} other starts: {max(others):.3f} at most")

    low, high = np.percentile(picture, (4, 96))
    shown = np.clip((picture - low) / (high - low), 0, 1) * 255
    Image.fromarray(np.hstack([shown, icon]).astype(np.uint8)).save("icon_in_sound.png")
    print("icon_in_sound.png shows the picture from the sound, and the icon beside it")


if __name__ == "__main__":
    if len(sys.argv) != 3 or not all(os.path.isfile(name) for name in sys.argv[1:]):
        sys.exit(__doc__)
    if not shutil.which("ffmpeg"):
        sys.exit("This program needs ffmpeg, a free program that decodes videos: https://ffmpeg.org")
    main(*sys.argv[1:])
