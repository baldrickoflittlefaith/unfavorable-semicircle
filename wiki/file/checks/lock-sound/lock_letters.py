"""Shows that LOCK plays the table from which Doom 3 draws letters, at 25:20. Written to be read.

    python3 lock_letters.py DOOM3.exe LOCK.mkv

lock_doom3.py shows that the left side of LOCK's sound is this program file, played backward, and
says where the file is lawfully found. This program looks at one part of it.

THE TABLE. It describes 95 signs, from the space to ~, in the order of the computer's code. Each
takes 448 bytes, which are 112 numbers of four bytes: the number of points, the width of the sign,
and then the points that a pen would visit, two numbers each. -1, -1 means that the pen is lifted.
The program finds the table by its beginning, a space of width 16 without points, and draws three
letters from it into letters.png, so that the reader sees what it is.

HOW. The bytes of the table are taken in reversed order and laid on every place of the left side.
A video does not keep slow changes of a sound, so each byte and each height is replaced by its
difference from the average of the nine around it. The likeness (correlation) is 1 for the same
wave and 0 for unrelated ones.

GIVEN. One byte lasts 32.698 of LOCK's 48,000 samples a second. The place is not given. It is also
calculated from the line of the whole file, whose last byte is heard at 2.64 seconds.

CONTROLS. The table played forward. The same 95 signs in a random order: they have the same kind of
bytes and the same rows of 448, so a match that came only from this rhythm would score as well.

EXPECTED. The best place is 25:19.9, as calculated, with a likeness of 0.59. Elsewhere 0.22 at most,
forward 0.08, in a random order 0.18.

Needs Python 3, numpy, Pillow and ffmpeg, and video_steps.py in the same folder. The file DOOM3.exe is
only read as a list of numbers and never run.
"""
import struct
import sys

import numpy as np
from PIL import Image, ImageDraw

from video_steps import check_files, sound

RATE, BYTE = 48000, 32.698
LAST_BYTE_AT = 2.64                                      # seconds
SIGNS, NUMBERS = 95, 112
SIZE = SIGNS * NUMBERS * 4


def find_table(data):
    """The place of the first sign, the space, that is followed by the sign ! with 8 points."""
    space, place = struct.pack("<6i", 0, 16, -1, -1, -1, -1), -1
    while (place := data.find(space, place + 1)) >= 0:
        if struct.unpack_from("<2i", data, place + 448) == (8, 10):
            return place
    sys.exit("The table is not in this file. It should be DOOM3.exe of patch 1.3.1.")


def draw(table, letters):
    image = Image.new("L", (300 * len(letters), 330), 255)
    pen = ImageDraw.Draw(image)
    for number, letter in enumerate(letters):
        count, _, *points = table[ord(letter) - 32]
        last = None
        for x, y in zip(points[:2 * count:2], points[1:2 * count:2]):
            here = None if (x, y) == (-1, -1) else (300 * number + 20 + 10 * x, 270 - 10 * y)
            if last and here:
                pen.line([last, here], fill=0, width=6)
            last = here
    image.save("letters.png")


def without_slow_changes(numbers):
    numbers = numbers.astype(float)
    return numbers - np.convolve(numbers, np.ones(9) / 9, "same")


def slide(piece, whole):
    """The likeness of a piece with every place of a longer row of numbers."""
    count, size = len(piece), len(whole) + len(piece)
    piece = piece - piece.mean()
    products = np.fft.irfft(np.fft.rfft(whole, size) * np.conj(np.fft.rfft(piece, size)), size)
    sums, squares = np.r_[0, np.cumsum(whole)], np.r_[0, np.cumsum(whole ** 2)]
    power = squares[count:] - squares[:-count] - (sums[count:] - sums[:-count]) ** 2 / count
    return products[:len(power)] / np.sqrt(np.maximum(power, 1e-9) * max(piece @ piece, 1e-9))


def clock(second):
    return f"{int(second // 60)}:{second % 60:05.2f}"


def main(program, video):
    with open(program, "rb") as file:
        data = file.read()
    place = find_table(data)
    part = np.frombuffer(data[place:place + SIZE], np.uint8)
    draw(np.frombuffer(part.tobytes(), "<i4").reshape(SIGNS, NUMBERS), "ABC")
    calculated = LAST_BYTE_AT + (len(data) - place - SIZE) * BYTE / RATE
    print(f"the table begins at byte {place:,}; three of its letters are in letters.png\n"
          f"calculated place in the sound: {clock(calculated)}")

    heights = np.convolve(sound(video, RATE, 0), np.ones(33) / 33, "same")
    middles = (np.arange(int(len(heights) / BYTE)) + 0.5) * BYTE
    heard = without_slow_changes(np.interp(middles, np.arange(len(heights)), heights))
    order = np.random.default_rng(1).permutation(SIGNS)
    mixed = part.reshape(SIGNS, 448)[order].ravel()
    for title, numbers in (("played backward", part[::-1]), ("CONTROL, forward", part),
                           ("CONTROL, signs in a random order", mixed[::-1])):
        likeness = slide(without_slow_changes(numbers)[8:-8], heard)
        best = int(likeness.argmax())
        highest = likeness[best]
        likeness[max(0, best - 40):best + 40] = 0
        print(f"{title:33} best {highest:.2f} at {clock((best - 8) * BYTE / RATE)}; elsewhere "
              f"{likeness.max():.2f} at most")


if __name__ == "__main__":
    check_files(sys.argv[1:], __doc__, 2)
    main(*sys.argv[1:3])
