"""Shows that the repeats in ⊕BELT were laid out in whole samples and then stretched by 1/0.92.
Written to be read.

    python3 belt_factor.py "⊕BELT 0.mp4" "⊕BELT 1.mp4" ...

HOW. A sound file holds 44,100 heights a second, called samples. A program that repeats a note
puts the repeat a whole number of samples later. If the finished sound is then stretched, the
distances are whole numbers no longer, but they become whole again when they are multiplied by the
right factor.

STEP 1. The program takes one second of the left side every 1.5 seconds, without the pitches below
300 hertz, and lays it on the 20 seconds that follow. Where the wave returns with a likeness of 0.95
or more, it notes the distance, to about a hundredth of a sample: a parabola through the three
highest values gives the fraction. Equal distances count once. At most 60 are used.

STEP 2. Every distance is multiplied by a factor. AGREEMENT is 1 if all products lie equally far
from a whole number, and about 0 if they are scattered. The program tries five million factors from
0.3 to 1.3 and prints the agreement at 0.92, the best factor of all, and how far the products at
0.92 lie from whole numbers. Nothing in the program favors 0.92 in the search.

EXPECTED. In 0, 1, 5, 14, 15 and 20 the best of the five million is 0.92 itself. In 6 and 16 it ties
with its simple fractions (a half, a third, two thirds), because all distances share a common step.
In 2 and 9 other factors fit better, and in 19 several fit.

CONTROL. The best factor that is not 0.92 or a simple fraction of it, and the agreement at 1, that
is, of the distances as posted. Factors like 0.92 plus or minus one step of the distances reach 0.8
to 0.9, because many distances are multiples of one another.

GIVEN. The factor 0.92 was first noticed in twenty distances measured by another program, and then
tested in this way.

Needs Python 3, numpy, ffmpeg and video_steps.py in the same folder. About a minute for each video.
"""
import sys

import numpy as np

from video_steps import check_files, sound

RATE = 44100
AHEAD = 21 * RATE                                  # heights in which a repeat is looked for
NEAREST = 4000                                     # shorter distances are not used
FACTORS = np.arange(0.3, 1.3, 2e-7)
FRACTIONS = [0.92 * a / b for a, b in ((1, 1), (1, 2), (1, 3), (2, 3), (1, 4), (3, 4), (4, 3), (5, 4),
                                       (2, 5), (3, 5), (4, 5), (6, 5), (5, 6), (7, 6))]


def without_deep(heights):
    """The sound without the pitches below 300 hertz."""
    parts = np.fft.rfft(heights)
    hertz = np.fft.rfftfreq(len(heights), 1 / RATE)
    parts /= np.sqrt(1 + (300 / np.maximum(hertz, 1e-3)) ** 8)
    return np.fft.irfft(parts, len(heights))


def repeats_of(piece, later):
    """The likeness of the piece with every place of the sound that follows."""
    size = 2 ** int(np.ceil(np.log2(len(later) + len(piece))))
    products = np.fft.irfft(np.fft.rfft(later, size) * np.conj(np.fft.rfft(piece, size)), size)
    energy = np.r_[0, np.cumsum(later ** 2)]
    energy = energy[len(piece):] - energy[:-len(piece)]
    return products[:len(energy)] / np.sqrt(np.maximum(energy, 1e-6 * energy.max())
                                            * (piece @ piece) + 1e-12)


def distances(heights):
    """All different distances at which a second of the sound returns, in samples."""
    found = []
    for start in range(0, len(heights) - AHEAD - RATE, int(1.5 * RATE)):
        piece = heights[start:start + RATE]
        if piece.std() < 1e-3:
            continue
        alike = repeats_of(piece, heights[start + NEAREST:start + AHEAD])
        while (top := int(alike[1:-1].argmax()) + 1) and alike[top] >= 0.95:
            before, here, after = alike[top - 1:top + 2].copy()
            found.append(NEAREST + top + 0.5 * (before - after) / (before - 2 * here + after))
            alike[max(0, top - 2000):top + 2000] = -1
    groups = []
    for distance in sorted(found):
        if groups and distance - groups[-1][-1] < 5:
            groups[-1].append(distance)
        else:
            groups.append([distance])
    return np.array([np.median(group) for group in groups])


def agreement(factors, lengths):
    parts = [np.abs(np.exp(2j * np.pi * np.outer(some, lengths)).mean(axis=1))
             for some in np.array_split(factors, len(factors) // 20000 + 1)]
    return np.concatenate(parts)


def main(videos):
    for video in videos:
        lengths = distances(without_deep(sound(video, RATE, 0)))
        if len(lengths) < 8:
            print(f"{video}: only {len(lengths)} different distances, too few", flush=True)
            continue
        if len(lengths) > 60:
            lengths = lengths[np.linspace(0, len(lengths) - 1, 60).astype(int)]
        fits = agreement(FACTORS, lengths)
        ours, as_posted = agreement(np.array([0.92, 1.0]), lengths)
        best = int(fits.argmax())
        other = np.min([np.abs(FACTORS - f) for f in FRACTIONS], axis=0) > 1e-4
        rival = int(np.where(other, fits, 0).argmax())
        products = 0.92 * lengths
        off = np.median(np.abs(products - np.round(products)))
        print(f"{video}: {len(lengths)} distances\n"
              f"   agreement at 0.92: {ours:.3f}; the products lie {off:.3f} of a sample from whole "
              f"numbers (by chance 0.25)\n"
              f"   best of all factors: {FACTORS[best]:.6f} with {fits[best]:.3f}\n"
              f"   CONTROL: best other factor {FACTORS[rival]:.6f} with {fits[rival]:.3f}; "
              f"as posted {as_posted:.3f}", flush=True)


if __name__ == "__main__":
    check_files(sys.argv[1:], __doc__)
    main(sys.argv[1:])
