"""Shows that the tone of WINGSET was once stored at 2,400 values a second. Written to be read.

    python3 wingset_values.py WINGSET-AFsdkATR-Jk.webm

BACKGROUND. A sound is stored as a row of values. If a tone of 215 hertz is stored with few values a
second and a program later draws straight lines between them, faint further tones appear: one 215
hertz below and one 215 hertz above every multiple of the number of values a second. They show at
what rate the tone had been stored.

HOW. 1. In seven pauses of the noise the tone stands nearly alone. The strength of every pitch is
measured there, and averaged. 2. For every rate from 1,000 to 4,000 values a second, in steps of
one, the ten pitches are looked up that belong to its first five multiples. The score is how many
decibels they lie above the usual strength of the pitches around them, on average.

GIVEN. The pauses, and the tone, 215 hertz, which is measured again. The rate is not given.

CONTROLS. All other rates. The same steps for a tone made by this program at 2,400 values a second,
which shows what is expected.

EXPECTED. The best rate lies within 3 of 2,400, which is as exact as the short pauses allow, and
scores 28 against 16 for the best rate elsewhere. Each of the ten pitches stands out by itself.

Needs Python 3, numpy and ffmpeg, and video_steps.py in the same folder.
"""
import sys

import numpy as np

from video_steps import check_files, sound

RATE = 44100
SIZE = 2 ** 18                                            # of the Fourier transform
PAUSES = [(47.87, 47.98), (49.76, 49.90), (50.34, 50.49), (51.63, 51.78), (52.18, 52.35),
          (53.57, 53.68), (54.12, 54.27)]                 # seconds
A_HERTZ = SIZE / RATE                                     # rows of the result for one hertz


def strengths(wave):
    """The strength of every pitch in the pauses, in decibels."""
    power = 0
    for start, end in PAUSES:
        piece = wave[round(start * RATE):round(end * RATE)]
        window = np.blackman(len(piece))
        power = power + np.abs(np.fft.rfft(piece * window, SIZE) / window.sum()) ** 2
    return 10 * np.log10(power / len(PAUSES) + 1e-20)


def stands_out(level):
    """For every whole hertz: the highest strength within 12 hertz, above the middle strength of
    the 600 hertz around."""
    result = np.zeros(int(len(level) / A_HERTZ))
    for hertz in range(300, len(result) - 300):
        near = level[int((hertz - 12) * A_HERTZ):int((hertz + 12) * A_HERTZ)]
        around = level[int((hertz - 300) * A_HERTZ):int((hertz + 300) * A_HERTZ):7]
        result[hertz] = near.max() - np.median(around)
    return result


def main(video):
    seconds = np.arange(60 * RATE) / RATE
    values = np.arange(60 * 2400 + 2) / 2400
    made = np.interp(seconds, values, np.sin(2 * np.pi * 215.2 * values))
    made += np.random.default_rng(1).normal(0, 0.001, len(made))        # a little noise
    for name, wave in (("WINGSET", sound(video, RATE, 0).astype(float)),
                       ("CONTROL, a tone made at 2,400 values a second", made)):
        level = strengths(wave)
        low, high = int(150 * A_HERTZ), int(300 * A_HERTZ)
        tone = (low + level[low:high].argmax()) / A_HERTZ
        above = stands_out(level)
        rates = np.arange(1000, 4001)
        signs = np.array([[k * rate + side * tone for k in range(1, 6) for side in (-1, 1)]
                          for rate in rates]).round().astype(int)
        scores = above[signs].mean(axis=1)
        best = rates[scores.argmax()]
        far = np.abs(rates - best) > 20
        print(f"{name}: the tone is {tone:.0f} Hz")
        print(f"   best rate {best:,} values a second, score {scores.max():.1f} decibels. "
              f"CONTROL, the other rates: middle {np.median(scores):.1f}, highest "
              f"{scores[far].max():.1f} at {rates[far][scores[far].argmax()]:,}")
        print(f"   at 2,400: score {scores[1400]:.1f}. Its ten pitches: "
              + ", ".join(f"{hertz:,} Hz +{above[hertz]:.0f}" for hertz in signs[1400]))


if __name__ == "__main__":
    check_files(sys.argv[1:2], __doc__)
    main(sys.argv[1])
