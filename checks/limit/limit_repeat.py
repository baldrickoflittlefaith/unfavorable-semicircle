"""Shows that the first six sounds of LIMIT come back at its end, in the same order and at the same
distances. Written to be read.

    python3 limit_repeat.py LIMIT-lWOQ1qEzM0c.webm

LIMIT is silent for most of its hour, with 24 separate sounds of about 15 seconds.

HOW. 1. The left side is turned into a picture of its pitches: one row for every 0.05 seconds, with
the strength of each pitch from 23 to 4,100 hertz. 2. Each of the first six sounds is laid on every
place from 50:00 to the end. The likeness is 1 for the same picture and 0 for an unrelated one.
3. The distance between a sound and its best place is written down. If the whole passage returns,
all six distances are the same.

GIVEN. The times of the first six sounds, read from a drawing of the loudness. The distance is not
given.

CONTROL. The best place that is more than 2 seconds from the one found.

EXPECTED. All six distances are 2,317.20 seconds, with a likeness of 0.51 to 0.95. The control
reaches 0.27 to 0.65. The equal distances decide, not the likeness alone.

Needs Python 3, numpy and ffmpeg, and video_steps.py in the same folder.
"""
import sys

import numpy as np

from video_steps import check_files, sound

RATE = 12000
STEP = 600                                  # 0.05 seconds
WINDOW = 1024
SOUNDS = [(774.8, 790.2), (884.2, 899.4), (904.2, 922.4), (1051.1, 1066.5), (1073.5, 1090.6),
          (1251.4, 1266.0)]                 # seconds. The sixth is cut short: its copy ends the video
FROM = 3000                                 # seconds: where the search begins


def pitches(heights):
    """One row for every 0.05 seconds: the strength (logarithm) of the pitches, less their mean."""
    count = (len(heights) - WINDOW) // STEP
    rows = np.stack([heights[k * STEP:k * STEP + WINDOW] for k in range(count)])
    strength = np.abs(np.fft.rfft(rows * np.hanning(WINDOW), axis=1))[:, 2:350]
    return np.log10(strength + 1e-3)


def slide(piece, rows):
    """The likeness of a piece with every place. Each pitch is taken less its own mean."""
    piece = piece - piece.mean(axis=0)
    result = []
    for start in range(len(rows) - len(piece) + 1):
        part = rows[start:start + len(piece)]
        part = part - part.mean(axis=0)
        result.append((piece * part).sum() /
                      np.sqrt((piece ** 2).sum() * (part ** 2).sum() + 1e-9))
    return np.array(result)


def main(video):
    late = pitches(sound(video, RATE, 0, start=FROM))
    print("sound   begins at     found at     distance     likeness   best other place")
    distances = []
    for number, (start, end) in enumerate(SOUNDS, 1):
        piece = pitches(sound(video, RATE, 0, start=start, seconds=end - start + 0.1))
        fits = slide(piece, late)
        best = int(fits.argmax())
        other = fits[np.abs(np.arange(len(fits)) - best) > 40].max()
        distances.append(FROM + best * STEP / RATE - start)
        print(f"  {number}   {start:9.2f} s  {start + distances[-1]:9.2f} s  {distances[-1]:9.2f} s"
              f"      {fits[best]:.2f}        {other:.2f}")
    print(f"the six distances lie between {min(distances):,.2f} and {max(distances):,.2f} s")


if __name__ == "__main__":
    check_files(sys.argv[1:2], __doc__)
    main(sys.argv[1])
