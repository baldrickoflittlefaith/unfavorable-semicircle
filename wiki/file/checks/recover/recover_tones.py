"""Shows that each of RECOVER's two tones is one short wave, repeated 401 and 817 times a second,
and that the two waves are very likely the same. Written to be read.

    python3 recover_tones.py RECOVER-On5s_K6u104.webm

HOW. 1. Each tone is laid on itself, displaced by every number of heights from 10 to 2,000. The
shortest displacement at which it agrees with itself is the length of one wave. 2. All its waves
are laid over each other and averaged. 3. The averaged wave of the first tone is squeezed to the
length of the second and laid on it at every turn. The measure is the likeness (correlation).

GIVEN. Where the tones stand on the right side of the sound: at 0.06 to 0.48 and at 5.26 to 5.77
seconds.

CONTROLS. The displacements between two whole waves. For the comparison of the two waves: the
second one upside down, backward, and 10,000 waves with the same overtones, each as loud as in
the second tone but moved by chance.

EXPECTED. The first tone repeats a wave of 110 heights, 400.9 times a second, at 0.9997; between
whole waves 0.840 at most. The second repeats one of 54 heights, 816.7 times a second, at 0.9999;
between whole waves 0.845. The two waves agree at 0.924, against 0.414 upside down, 0.477
backward and 0.881 at most by chance.

Needs Python 3, numpy and ffmpeg, and video_steps.py in the same folder.
"""
import sys

import numpy as np

from video_steps import check_files, likeness, sound

RATE = 44100
TONES = {"first tone": (2600, 21000), "second tone": (232000, 254500)}     # heights


def one_wave(tone):
    """The length of one wave, its likeness with the next, the best displacement between whole
    waves, and the averaged wave."""
    count = len(tone) - 2000
    scores = np.array([likeness(tone[:count], tone[k:k + count]) if k >= 10 else -1.0
                       for k in range(2000)])
    good = scores >= 0.99 * scores.max()
    length = next(k for k in range(10, 1999)
                  if good[k] and scores[k] >= max(scores[k - 1], scores[k + 1]))
    between = max(scores[k] for k in range(10, 2000) if k % length)
    waves = tone[:len(tone) // length * length].reshape(-1, length)
    return length, scores[length], between, waves.mean(axis=0)


def squeezed(wave, length):
    """The wave with another number of heights: its overtones stay, the highest fall away."""
    overtones = np.fft.rfft(wave)[:length // 2 + 1]
    return np.fft.irfft(overtones, length)


def best_turn(one, other):
    """The highest likeness of two waves over all turns of the second."""
    return max(likeness(one, np.roll(other, k)) for k in range(len(other)))


def main(video):
    wave = sound(video, RATE, 1)
    found = []
    for name, (start, end) in TONES.items():
        length, score, between, averaged = one_wave(wave[start:end])
        found.append(averaged)
        print(f"{name}: one wave has {length} heights, so {RATE / length:.1f} waves a second; "
              f"likeness with the next {score:.4f}")
        print(f"   CONTROL, the best displacement that is not a whole number of waves: "
              f"{between:.3f}")
    first, second = squeezed(found[0], len(found[1])), found[1]
    print(f"The two waves, at the same length: likeness {best_turn(first, second):.3f}")
    print(f"   CONTROLS: upside down {best_turn(first, -second):.3f}, backward "
          f"{best_turn(first, second[::-1]):.3f}")
    chance = np.random.default_rng(3)
    overtones = np.abs(np.fft.rfft(second - second.mean()))
    # All turns of 10,000 such waves at once, by Fourier transforms
    angles = chance.random((10000, len(overtones)))
    others = np.fft.irfft(overtones * np.exp(2j * np.pi * angles), len(second))
    others = (others - others.mean(axis=1, keepdims=True)) / others.std(axis=1, keepdims=True)
    plain = (first - first.mean()) / first.std() / len(first)
    turns = np.fft.irfft(np.fft.rfft(others) * np.conj(np.fft.rfft(plain)), len(second))
    highest = turns.max(axis=1)
    print(f"   10,000 waves with the same overtones, moved by chance: middle "
          f"{np.median(highest):.3f}, highest {highest.max():.3f}")


if __name__ == "__main__":
    check_files(sys.argv[1:2], __doc__)
    main(sys.argv[1])
