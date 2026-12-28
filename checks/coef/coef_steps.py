"""Shows that the tones of COEF move in 25 equal steps to the octave from 3:37 to 4:00.
Written to be read.

    python3 coef_steps.py ♐COEF.mp4

HOW. An octave is a doubling of the pitch, and a piano divides it into 12 equal steps. 1. About 43
times a second the program takes the strongest tone between 1,600 and 3,200 hertz. 2. For every
number of equal steps from 5 to 60 it measures how well all these tones gather on the steps: 1 if
every tone lies on a step, 0 if they are spread evenly between them. Where the steps begin is left
free.

GIVEN. The stretch from 3:37 to 4:00 and the range of the pitches.

CONTROLS. All other numbers of steps; the two halves of the stretch, each by itself; and five other
stretches of the video.

EXPECTED. 25 is the best of the 56 numbers in both halves, at 0.56 and 0.64. Its double, 50, holds
the same steps and comes second. No other number passes 0.39. In the five other stretches 25 is
only the 13th to 43rd best.

Needs Python 3, numpy and ffmpeg, and video_steps.py in the same folder.
"""
import sys

import numpy as np

from video_steps import check_files, sound

RATE = 44100
PIECE, FORWARD = 4096, 1024                        # samples in a piece, and from one to the next
LOWEST, HIGHEST = 1600, 3200                       # hertz
NUMBERS = np.arange(5, 61)                         # the numbers of steps that are tried
STRETCHES = [("3:37 to 3:48", 217, 228), ("3:48 to 4:00", 228, 240), ("0:00 to 1:00", 0, 60),
             ("1:00 to 2:00", 60, 120), ("2:00 to 3:00", 120, 180), ("3:00 to 3:37", 180, 217),
             ("4:00 to 4:12", 240, 252)]


def strongest_tones(wave):
    """The strongest tone of each short piece, in hertz, finer than the steps of the analysis."""
    size = 4 * PIECE
    low, high = int(LOWEST * size / RATE), int(HIGHEST * size / RATE)
    tones = []
    for begin in range(0, len(wave) - PIECE, FORWARD):
        piece = wave[begin:begin + PIECE] * np.hanning(PIECE)
        strength = np.log(np.abs(np.fft.rfft(piece, size)) + 1e-9)
        top = low + strength[low:high].argmax()
        if low < top < high - 1:                   # a curve through three points gives the top
            left, middle, right = strength[top - 1:top + 2]
            top = top + (left - right) / 2 / (left - 2 * middle + right)
            tones.append(top * RATE / size)
    return np.array(tones)


def gathering(tones):
    """For each number of steps: how closely the tones lie at one place between two steps. Each
    tone is a hand on a clock that goes around once from step to step; the hands are averaged."""
    octaves = np.log2(tones / 1000)
    return np.array([abs(np.exp(2j * np.pi * number * octaves).mean()) for number in NUMBERS])


def main(video):
    wave = sound(video, RATE, 0)
    print("stretch          tones   steps to the octave that fit best        25 steps")
    for name, first, last in STRETCHES:
        tones = strongest_tones(wave[first * RATE:last * RATE])
        fits = gathering(tones)
        best = ", ".join(f"{NUMBERS[place]} ({fits[place]:.2f})" for place in fits.argsort()[:-5:-1])
        own = fits[NUMBERS == 25][0]
        print(f"{name}     {len(tones):5,}   {best:38s}   {own:.2f}, place {(fits > own).sum() + 1} "
              f"of {len(NUMBERS)}")


if __name__ == "__main__":
    check_files(sys.argv[1:], __doc__)
    main(sys.argv[1])
