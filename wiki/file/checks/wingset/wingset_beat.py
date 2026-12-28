"""Shows that the noise of WINGSET pauses in one beat from the beginning to the end.
Written to be read.

    python3 wingset_beat.py WINGSET-AFsdkATR-Jk.webm

HOW. 1. The loudness between 300 and 3,000 hertz is measured 50 times a second, and its slow
changes are taken off. 2. For every beat from 1.5 to 2.4 seconds, in steps of a thousandth, the
loudness is folded: all moments that lie at the same place of the beat are averaged. If the sound
keeps this beat, the averages differ strongly from place to place; otherwise they are all alike.
The score is the spread of the averages, as a share of the spread of the loudness itself.

GIVEN. The range of beats. The beat is not given.

CONTROLS. All other beats, and the three parts of the sound read apart, before and after the
passage from 0:46 to 1:01, which has a tone instead of the noise.

EXPECTED. The best beat of the whole sound is 1.911 seconds, at 0.34; of the other beats half stay
under 0.01. The three parts give 1.903 to 1.913.

Needs Python 3, numpy and ffmpeg, and video_steps.py in the same folder.
"""
import sys

import numpy as np

from video_steps import check_files, decode

A_SECOND = 50
BEATS = np.arange(1.5, 2.4, 0.001)
PARTS = [(2, 46), (75, 122), (122, None), (0, None)]       # seconds


def loudness(video):
    """The logarithm of the loudness, less its average over four seconds."""
    heights = np.frombuffer(decode(video, "-map", "0:a:0", "-ac", "1", "-ar", "44100", "-af",
                                   "highpass=f=300,highpass=f=300,lowpass=f=3000,lowpass=f=3000",
                                   "-f", "f32le"), "<f4").astype(float)
    size = 44100 // A_SECOND
    rows = heights[:len(heights) // size * size].reshape(-1, size)
    level = np.log10(np.sqrt((rows ** 2).mean(axis=1)) + 1e-5)
    slow = np.convolve(np.pad(level, 100, "edge"), np.ones(201) / 201, "valid")
    return level - slow


def score(level, times, beat):
    """How much the loudness depends on the place in the beat, 0 to 1."""
    place = (times % beat / beat * 24).astype(int)
    count = np.maximum(np.bincount(place, minlength=24), 1)
    return (np.bincount(place, level, 24) / count).var() / level.var()


def main(video):
    level = loudness(video)
    times = (np.arange(len(level)) + 0.5) / A_SECOND
    for start, end in PARTS:
        inside = (times >= start) & (times < (end or times[-1]))
        scores = np.array([score(level[inside], times[inside], beat) for beat in BEATS])
        best = BEATS[scores.argmax()]
        far = np.abs(BEATS - best) > 0.03
        print(f"{start:4} to {end or times[-1]:5.0f} s: best beat {best:.3f} s, score "
              f"{scores.max():.2f}. CONTROL, the other beats: middle {np.median(scores):.3f}, "
              f"highest {scores[far].max():.2f}")


if __name__ == "__main__":
    check_files(sys.argv[1:2], __doc__)
    main(sys.argv[1])
