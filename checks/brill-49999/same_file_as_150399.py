"""Shows that the noise of the long BRILL 49999, of March 2017, begins with the computer file that
the short clip 150399 plays, of August 2015. Written to be read.

    python3 same_file_as_150399.py "BRILL 49999-D9X9r2QYFlc.webm" 150399-....mp4

HOW. The clip plays one byte of the file in every place of its sound, 44,100 a second, written in
A-law, a telephone format in which a published table gives each byte one height. BRILL 49999 plays
2,400 bytes a second. 1. The heights of the clip are turned back into bytes with the table. 2. The
right side of BRILL 49999 is read at 2,400 heights a second and cut into pieces of two seconds, up
to 2:20. 3. Each piece is laid on every place of the clip, and the best place is written down. If
both play one file, piece after piece lies 4,800 bytes further on, so the difference between the
place in the video and the place in the file is one constant. The program counts how many pieces
agree on one constant, within 3 bytes.

GIVEN. The two speeds. No place and no constant is given.

CONTROLS. The file backward; 2,376 and 2,424 bytes a second, 1% too slow and too fast.

EXPECTED. 22 of 53 pieces agree on one constant. In each control no more than 1, which is the
smallest number possible. A single piece would fall within 3 bytes of a line by luck once in
37,000 times. The other 31 pieces fail, because the clip was compressed when it was uploaded,
which removed much of the file.

Needs Python 3, numpy and ffmpeg, and video_steps.py in the same folder.
"""
import sys

import numpy as np

from video_steps import check_files, sound

RATE = 48000
SECONDS = 140                                      # of BRILL 49999 that are read
PIECE = 2                                          # seconds
NEAR = 3                                           # bytes


def a_law_heights():
    """The height that A-law (standard G.711) gives to each byte from 0 to 255."""
    heights = []
    for byte in range(256):
        byte ^= 0x55                               # every second bit is stored inverted
        size = (byte & 15) << 4                    # which of 16 steps within a range
        part = byte >> 4 & 7                       # which of eight ranges
        size = size + 8 if part == 0 else (size + 0x108) << (part - 1)
        heights.append(size if byte & 128 else -size)
    return np.array(heights) / 32768


def to_bytes(heights):
    """The byte whose height is nearest."""
    table = a_law_heights()
    order = np.argsort(table)
    middles = (table[order][1:] + table[order][:-1]) / 2
    return order[np.searchsorted(middles, heights)].astype(float)


def count_on_one_line(file_bytes, heights, a_second):
    """How many pieces agree on one constant, of how many, and the constant."""
    places = np.arange(0, len(heights) - 1, RATE / a_second)
    # Steps from one byte to the next are compared, because a video does not keep slow changes
    read = np.diff(np.interp(places, np.arange(len(heights)), heights))
    steps = np.diff(file_bytes)
    count = PIECE * a_second
    size = 2 ** int(np.ceil(np.log2(len(steps) + count)))
    spectrum = np.fft.rfft(steps, size)
    power = np.r_[0, np.cumsum(steps ** 2)]
    power = np.maximum(power[count:] - power[:-count], 1e-6 * power[-1])
    constants = []
    for start in range(0, SECONDS * a_second, count):
        if start == 0 or start + count > len(steps):
            continue
        piece = read[start:start + count]
        products = np.fft.irfft(spectrum * np.conj(np.fft.rfft(piece, size)), size)[:len(power)]
        constants.append(int((products / np.sqrt(power)).argmax()) - start)
    constants = np.array(constants)
    agree = [(np.abs(constants - constant) <= NEAR).sum() for constant in constants]
    return max(agree), len(constants), constants[int(np.argmax(agree))]


def main(long_video, clip):
    file_bytes = to_bytes(sound(clip, 44100, 0))
    print(f"{clip}: {len(file_bytes):,} bytes")
    heights = sound(long_video, RATE, 1, seconds=SECONDS + 5)
    for words, data, a_second in (("2,400 bytes a second", file_bytes, 2400),
                                  ("CONTROL, the file backward", file_bytes[::-1], 2400),
                                  ("CONTROL, 2,376 a second", file_bytes, 2376),
                                  ("CONTROL, 2,424 a second", file_bytes, 2424)):
        agree, of, constant = count_on_one_line(data, heights, a_second)
        print(f"   {words}: {agree} of {of} pieces on one line"
              + (f", byte = 2,400 x seconds {constant:+,}" if agree > 1 else ""))


if __name__ == "__main__":
    check_files(sys.argv[1:3], __doc__, least=2)
    main(sys.argv[1], sys.argv[2])
