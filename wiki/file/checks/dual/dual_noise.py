"""Shows that the loud noise in DUAL is one sentence, played fast and in a loop. Written to be read.

    python3 dual_noise.py "DUAL 5-yRm1LNID5sc.mp4"

The sentence is THERE IS ALWAYS MORE. dual_sentence.py reads it, without the spaces, in the quiet
parts of the same sound, where every letter is held for two seconds.

HOW. 1. The slow part of the wave, below 9 swings a second, is kept; it is too low to be heard.
2. The program looks for the time after which the noise repeats, between 0.9 and 1.5 seconds.
3. The noise of the first two minutes is cut into such rounds, and the rounds are averaged. 4. The
program calculates the wave that the sentence would give: each of the 21 characters, with the
spaces, has its number in the computer's alphabet (T is 84, a space 32) as a height, and is held for
one part in 21 of the round. The steps are rounded off by an average over a short time, because the
sound was slowed and smoothed; the length of this time is the only free number. 5. The two waves
are laid on each other at every place of the round. The likeness is 1 for the same wave.

GIVEN. The sentence. The noise is not read letter by letter, because neighboring characters
flow into each other.

CONTROLS. The same 21 characters in 2,000 random orders, each at its own best place and with its own
best rounding; the sentence backward; the same words in other orders.

EXPECTED. A round of 1.1905 seconds. The sentence fits at 0.98, with the steps rounded over 2.5
characters. Random orders reach 0.92 at most, and 0.55 in the middle case.

Needs Python 3, numpy and ffmpeg, and video_steps.py in the same folder. The MP4 copy is needed.
"""
import sys

import numpy as np

from video_steps import check_files, sound

RATE = 1000
FIRST, LAST = 5, 125                              # seconds of noise that are read
SENTENCE = "THERE IS ALWAYS MORE "
OTHERS = ["THERE ALWAYS IS MORE ", "MORE IS ALWAYS THERE ", "ALWAYS THERE IS MORE "]
FINE = 1050                                       # places in a round, 50 for each character
ROUNDINGS = [1, 50, 75, 100, 125, 150]            # places over which the steps are averaged


def slow_part(heights, highest=9.0):
    spectrum = np.fft.rfft(heights)
    spectrum[np.fft.rfftfreq(len(heights), 1 / RATE) > highest] = 0
    return np.fft.irfft(spectrum, len(heights))


def length_of_round(heights):
    """The time after which the wave repeats, in places, with a fraction."""
    heights = heights - heights.mean()
    size = 2 ** int(np.ceil(np.log2(2 * len(heights))))
    products = np.fft.irfft(np.abs(np.fft.rfft(heights, size)) ** 2, size)
    length = 900 + int(products[900:1500].argmax())
    # The place 80 rounds later gives the length 80 times as exactly
    for rounds in (4, 20, 80):
        near = round(length * rounds)
        length = (near - 25 + int(products[near - 25:near + 26].argmax())) / rounds
    return length


def standard(wave):
    wave = wave - wave.mean()
    return wave / np.sqrt((wave ** 2).sum())


def best_likeness(characters, spectrum):
    """The highest likeness of the wave of these characters with the noise, over all places and
    all roundings, and the rounding."""
    steps = np.fft.rfft(np.repeat([float(ord(c)) for c in characters], FINE // len(characters)))
    results = []
    for width in ROUNDINGS:
        average = np.fft.rfft(np.r_[np.ones(width) / width, np.zeros(FINE - width)])
        made = standard(np.fft.irfft(steps * average, FINE))
        fits = np.fft.irfft(spectrum * np.conj(np.fft.rfft(made)), FINE)
        results.append((fits.max(), width / 50))
    return max(results)


def main(video):
    heights = slow_part(sound(video, RATE, 0, seconds=LAST + 5))[FIRST * RATE:LAST * RATE]
    length = length_of_round(heights)
    print(f"the noise repeats after {length / RATE:.4f} seconds, or {len(SENTENCE)} characters at "
          f"{len(SENTENCE) * RATE / length:.2f} a second")
    places = (np.arange(len(heights)) % length / length * FINE).astype(int)
    average = np.bincount(places, heights, FINE) / np.bincount(places, minlength=FINE)
    spectrum = np.fft.rfft(standard(average))
    fit, width = best_likeness(SENTENCE, spectrum)
    print(f"|{SENTENCE}|  likeness {fit:.4f}, steps rounded over {width:.1f} characters")
    chance = np.random.default_rng(1)
    random = sorted(best_likeness(chance.permutation(list(SENTENCE)), spectrum)[0]
                    for _ in range(2000))
    print(f"CONTROL, 2,000 random orders: middle {random[1000]:.3f}, highest {random[-1]:.3f}")
    for text in (SENTENCE[::-1], *OTHERS):
        print(f"CONTROL, |{text}|  {best_likeness(text, spectrum)[0]:.3f}")


if __name__ == "__main__":
    check_files(sys.argv[1:2], __doc__)
    main(sys.argv[1])
