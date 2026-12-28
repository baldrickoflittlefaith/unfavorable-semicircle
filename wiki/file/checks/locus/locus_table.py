"""Shows that the sound of LOCUS 6 plays a table of 256 numbers that can be calculated.
No copy of any file is needed. Written to be read.

    python3 locus_table.py "♐LOCUS 6-npzdVfviGQI.webm"

Many programs hold the table CRC-32, a means to detect errors in a file. It follows
from a published formula: 1,024 bytes, four for each number, the lowest first.

HOW. LOCUS plays each byte of a file as one height, by the telephone format A-law
(locus_library.py explains this). 1. The first 192 bytes of the table are laid on every place of
ten minutes of the sound. 2. If the table is there, the other 832 bytes must follow at once. Their
likeness is measured at the one place where they must stand, and also at every other place.

GIVEN. 180 bytes a second, and the ten minutes: from 2:03:00 on.

CONTROLS. The table backward, and the other common form of the table, in which the bits stand in
the other order (04C11DB7 in place of EDB88320).

EXPECTED. The first 192 bytes stand at 2:07:27, at 0.977; the best other place has 0.458. The
other 832 bytes follow at 0.977; the best other place has 0.491. Backward the table reaches
0.371 at most, and with its bits in the other order 0.147.

Needs Python 3, numpy and ffmpeg, and video_steps.py and locus_library.py in the same folder.
"""
import sys

import numpy as np

from locus_library import HELD, a_law, remove_slow_changes
from video_steps import check_files, sound

RATE, A_SECOND = 8640, 180                         # heights and bytes a second
BYTE = RATE // A_SECOND                            # heights in the time of one byte
START, SECONDS = 7380, 600
KNOWN = 192                                        # bytes used to find the table


def table(formula, low_first=True):
    """The table CRC-32 as bytes."""
    numbers = []
    for number in range(256):
        value = number if low_first else number << 24
        for _ in range(8):
            if low_first:
                value = value >> 1 ^ (formula if value & 1 else 0)
            else:
                value = (value << 1 ^ (formula if value >> 31 else 0)) & 0xFFFFFFFF
        numbers.append(value)
    return np.array(numbers, "<u4").view(np.uint8)


def heights(data):
    """The heights that are heard for these bytes, without slow changes."""
    law = np.array([a_law(byte ^ 128) for byte in range(256)], np.float32)
    return remove_slow_changes(law[data])


def laid_on(piece, wave):
    """The likeness of a piece with every place of the wave."""
    windows = np.lib.stride_tricks.sliding_window_view(wave, len(piece))
    piece = piece - piece.mean()
    spread = windows.std(axis=1) * np.sqrt(len(piece) * (piece @ piece))
    return windows @ piece / np.maximum(spread, 1e-9)


def main(video):
    wave = sound(video, RATE, 0, START, SECONDS + 1)
    # A byte's own height lasts for the first half of its time. Where in the sound a byte
    # begins is not known; the right moment is the one at which the heights differ most
    sums = np.r_[0, np.cumsum(wave)]
    held = max(1, round(HELD * BYTE))
    count = SECONDS * A_SECOND
    readings = [(sums[at + held:][:count * BYTE:BYTE] - sums[at:][:count * BYTE:BYTE]) / held
                for at in range(BYTE)]
    moment = int(np.argmax([reading.std() for reading in readings]))
    heard = remove_slow_changes(readings[moment].astype(np.float32))

    right = table(0xEDB88320)
    edge = 4                                       # remove_slow_changes leaves the ends empty
    first = heights(right)[edge:KNOWN]
    rest = heights(right)[KNOWN:-edge]
    found = laid_on(first, heard)
    place = int(found.argmax()) - edge
    seconds = START + place / A_SECOND + moment / RATE
    print(f"1. The first {KNOWN} bytes fit best at {seconds:.3f} s, "
          f"{int(seconds) // 3600}:{int(seconds) // 60 % 60:02d}:{int(seconds) % 60:02d}, "
          f"likeness {found.max():.3f}")
    others = np.delete(found, slice(max(0, place + edge - 5), place + edge + 6))
    print(f"   the best other place in ten minutes: {others.max():.3f}")
    follow = laid_on(rest, heard)
    print(f"2. The other {1024 - KNOWN} bytes, calculated, at the place where they must follow: "
          f"{follow[place + KNOWN]:.3f}")
    others = np.delete(follow, slice(place + KNOWN - 5, place + KNOWN + 6))
    print(f"   the best other place in ten minutes: {others.max():.3f}")
    print("CONTROLS, whole tables, the best place in ten minutes")
    for words, data in (("the table itself", right), ("backwards", right[::-1]),
                        ("the other order of bits", table(0x04C11DB7, False))):
        print(f"   {words}: {laid_on(heights(data)[edge:-edge], heard).max():.3f}")


if __name__ == "__main__":
    check_files(sys.argv[1:2], __doc__)
    main(sys.argv[1])
