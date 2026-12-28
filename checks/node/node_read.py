"""Makes the picture of NODE from the video, reads the two words in its corner, and compares its
first two sounds. Written to be read.

    python3 node_read.py ♐NODE.mp4

WHAT IT SHOWS. 1. The colors of NODE are one picture of 699 x 299 pixels. 2. Its rows 1 and 4 begin
with the words "help" and "song". 3. The sounds at 8:04 and 20:40 are one recording.

HOW. 1. Each frame becomes one color. One frame in six repeats the one before; the program counts
at which place this happens and leaves these out. The row of colors is then compared with itself,
moved by 12 to 2,100 places. 2. Eight black (0) or white (1) pixels are the number of one letter,
and a gray one follows. 3. Three seconds of the first sound are laid on every place of four seconds
around the second. The likeness (correlation) is 1 for the same picture or wave and 0 for unrelated
ones.

GIVEN. The rows of the words and the times of the sounds. The row length is not given.

CONTROLS. All other row lengths. In the words every pixel must be clearly black or white; one that
is not is printed as ?. The first sound played backward.

EXPECTED. 209,001 pixels, 699 x 299 exactly, with 699 as the best row length (0.334) and 0.005 at
the middle one. The words "help" and "song". The sounds agree at 0.95, and backward at 0.06.

WHAT IT DOES NOT SHOW. What the picture represents, which song is meant, or who made NODE.

WRITES NODE.ppm, the picture. Needs Python 3, numpy and ffmpeg, and video_steps.py in the same
folder.
"""
import sys

import numpy as np

from video_steps import check_files, decode, sound

COLUMNS = 699
RATE = 44100


def agreement(one, other):
    return (one * other).sum() / np.sqrt((one ** 2).sum() * (other ** 2).sum())


def read_pixels(video):
    data = decode(video, "-fps_mode", "passthrough", "-vf",
                  "scale=1:1:flags=area:in_color_matrix=bt601", "-pix_fmt", "rgb24", "-f", "rawvideo")
    colours = np.frombuffer(data, np.uint8).reshape(-1, 3).astype(int)
    same = np.abs(np.diff(colours, axis=0)).max(axis=1) <= 6
    place = np.arange(1, len(colours)) % 6
    share = [same[place == p].mean() for p in range(6)]
    print(f"{len(colours):,} frames. The same color as the frame before, at places 0 to 5 of six:",
          " ".join(f"{each:.1%}" for each in share))
    pixels = colours[np.arange(len(colours)) % 6 != np.argmax(share)]
    print(f"without the repeats {len(pixels):,} = {COLUMNS} x {len(pixels) / COLUMNS}")
    return pixels


def row_length(pixels):
    even = pixels - pixels.mean(axis=0)
    score = {d: agreement(even[:-d], even[d:]) for d in range(12, 2101)}
    best = sorted(score, key=score.get)[:-4:-1]
    print("best row lengths:", ", ".join(f"{d} ({score[d]:.3f})" for d in best),
          f"| CONTROL, the middle one of {len(score):,}: {np.median(list(score.values())):.3f}")


def words(picture):
    for row in (1, 4):
        signs = "".join("1" if p.min() > 200 else "0" if p.max() < 55 else "?"
                        for p in picture[row - 1, :36])
        groups = [signs[k:k + 8] for k in range(0, 36, 9)]
        text = "".join("?" if "?" in group else chr(int(group, 2)) for group in groups)
        print(f"row {row}: {' '.join(groups)} = {text}")


def two_sounds(video):
    first = sound(video, RATE, start=483.8, seconds=3)
    second = sound(video, RATE, start=1239.9, seconds=4)
    size = 2 ** 19
    for name, piece in (("the sound of 8:04 on that of 20:40", first),
                        ("CONTROL, the first backward", first[::-1])):
        products = np.fft.irfft(np.fft.rfft(second, size) * np.conj(np.fft.rfft(piece, size)), size)
        at = np.abs(products[:len(second) - len(piece) + 1]).argmax()
        print(f"{name}: likeness {abs(agreement(piece, second[at:at + len(piece)])):.2f}")


if __name__ == "__main__":
    check_files(sys.argv[1:2], __doc__)
    found = read_pixels(sys.argv[1])
    row_length(found)
    found = found[:len(found) // COLUMNS * COLUMNS].reshape(-1, COLUMNS, 3)
    with open("NODE.ppm", "wb") as file:
        file.write(b"P6 %d %d 255\n" % (COLUMNS, len(found)) + found.astype(np.uint8).tobytes())
    words(found)
    two_sounds(sys.argv[1])
