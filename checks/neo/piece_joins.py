"""Finds how often a new piece begins in a sound that was made longer by repeating short pieces.
Written to be read.

    python3 piece_joins.py ♐NEO.mp4
    python3 piece_joins.py "♐FORM 0.mp4"

WHY. A program that plays a sound more slowly without lowering its pitch cuts it into short pieces
and lays them down again, further apart and overlapping. A strongly stretched sound therefore
repeats itself, and at each join the distance of the repeat changes. SoundTouch 1.4 to 1.9.2, the
method in Audacity 2.0.6 to 3.2.0, uses pieces of 125 milliseconds that overlap by 8. In whole
samples this gives one join in
    6,000 - 384 = 5,616 samples at 48,000 samples a second: 8.547009 joins a second
    5,512 - 352 = 5,160 samples at 44,100 samples a second: 8.546512 joins a second

HOW. 1. For every 20 milliseconds the program finds the distance, 63 to 134 milliseconds back, at
which the sound repeats what came before. 2. It notes the moments at which this distance changes.
3. It looks for a steady beat in these moments, from 8.5440 to 8.5500 a second. The strength is 1
if all moments lie on the beat and near 0 if they are spread evenly.

GIVEN. The range in which the beat is looked for. The two rules above are not used in the search.
Only the first 20 minutes of the sound are read.

CONTROL. The same number of moments scattered at random.

EXPECTED. NEO: 8.54701 a second, strength 0.67, the rule at 48,000. FORM 0: 8.54649, strength 0.70,
the rule at 44,100. Scattered moments: 0.02 at most.

NOT SHOWN. Any program that contains this version of SoundTouch gives the same lengths, so that the
method is shown and not the program. GOLDEN, whose pitch was raised, needs another program
(analysis/piece-lengths/golden_rate.py).

Needs Python 3, numpy and ffmpeg, and video_steps.py in the same folder.
"""
import sys

import numpy as np

from video_steps import check_files, sound

RATE = 11025                                       # samples a second
WINDOW, FORWARD = 220, 55                          # 20 and 5 milliseconds
NEAREST, FURTHEST = 700, 1480                      # samples back
RULES = {"SoundTouch at 48,000": 48000 / 5616, "SoundTouch at 44,100": 44100 / 5160}
SECONDS = 1200                                     # NEO lasts eight hours; a part is enough
BEATS = np.arange(8.5440, 8.5500, 0.00001)


def distances_of_repeats(wave):
    """For each window: how far back the sound was most alike, and how alike it was."""
    size = 2048                                    # holds the window and all distances
    starts = np.arange(FURTHEST, len(wave) - WINDOW, FORWARD)
    ones = np.conj(np.fft.rfft(np.ones(WINDOW), size))
    lags, likes = [], []
    for part in np.array_split(starts, len(starts) // 4000 + 1):
        own = wave[part[:, None] + np.arange(WINDOW)]
        own = own - own.mean(axis=1, keepdims=True)
        past = wave[part[:, None] - FURTHEST + np.arange(FURTHEST - NEAREST + WINDOW)]
        count = FURTHEST - NEAREST + 1
        # All distances at once, by the Fourier transform; then each is divided by its loudness
        spectrum = np.fft.rfft(past, size)
        product = np.fft.irfft(spectrum * np.conj(np.fft.rfft(own, size)), size)[:, :count]
        total = np.fft.irfft(spectrum * ones, size)[:, :count]
        square = np.fft.irfft(np.fft.rfft(past ** 2, size) * ones, size)[:, :count]
        spread = np.maximum(square - total ** 2 / WINDOW, 1e-9)
        power = np.maximum((own ** 2).sum(axis=1, keepdims=True), 1e-9)
        alike = product / np.sqrt(spread * power)
        best = alike.argmax(axis=1)
        lags.append(FURTHEST - best)
        likes.append(alike[np.arange(len(part)), best])
    return starts, np.concatenate(lags), np.concatenate(likes)


def strength_of_beats(moments):
    """Each moment is the hand of a clock that goes around once a beat; the hands are averaged."""
    return np.array([abs(np.exp(-2j * np.pi * beat * moments).mean()) for beat in BEATS])


def main(video):
    wave = sound(video, RATE, seconds=SECONDS)
    starts, lags, likes = distances_of_repeats(wave)
    clear = likes > 0.8
    changes = np.flatnonzero(clear[1:] & clear[:-1] & (np.abs(np.diff(lags)) > 3))
    moments = (starts[changes] + FORWARD + WINDOW / 2) / RATE
    print(f"{video}: {clear.mean():.0%} of the windows repeat what came before. The distance "
          f"changes {len(moments):,} times")
    strength = strength_of_beats(moments)
    best = strength.argmax()
    print(f"   strongest beat: {BEATS[best]:.5f} a second, strength {strength[best]:.2f}")
    for name, beat in RULES.items():
        print(f"   {name}: {beat:.5f} a second, strength "
              f"{strength[np.abs(BEATS - beat).argmin()]:.2f}")
    random = np.random.default_rng(3).uniform(0, len(wave) / RATE, len(moments))
    print(f"   CONTROL, moments scattered at random: {strength_of_beats(random).max():.2f} at most")


if __name__ == "__main__":
    check_files(sys.argv[1:], __doc__)
    for name in sys.argv[1:]:
        main(name)
