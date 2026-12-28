"""Tests whether the shades of GOLDEN's panels can be estimated better than by plain averaging.
Written to be read.

    python3 hidden_dots.py june_22_GOLDEN_version.png

WHY. GOLDEN consists of lit and dark dots. Where more dots are lit, the picture under them was
brighter, so an average over the neighborhood estimates its shade. A round average also blurs
edges. An average that is long and thin, and turned to lie along an edge, might not.

HOW. 1. A fifth of the places is hidden at random. 2. The share of lit dots at each hidden place is
foretold from the others, in two ways: by round averages of seven widths, and by a mixture of round
and long, thin averages in 12 directions, in which those count most that foretell the dots nearby
that are not hidden. 3. The forecasts are compared with the hidden dots. The score is the mean
logarithm of the chance given to what was really there, in thousandths: higher is better. This is
done five times.

CONTROL. The round average is given an advantage: its best width is chosen after the hidden dots
are seen.

EXPECTED. Top left: -516.5 against -521.3, a gain of 4.8, and at least 4.2 in each trial. Bottom
left: -258.7 against -258.0, a loss of 0.7. The estimate is better in the top left panel only.

NOT SHOWN. What the panels show. A better forecast of the dots does not prove that every detail of
the estimate was in the picture.

Needs Python 3, numpy and Pillow. The picture is in the community's wiki.
"""
import os
import sys

import numpy as np
from PIL import Image

ROUND = (1, 1.4, 2, 2.8, 4, 5.6, 8)                # widths in pixels
THIN, DIRECTIONS = (0.8, 1.4, 2.4), 12             # widths; the length is three times as much
# In the top left panel every second pixel of every second row belongs to another picture
PANELS = {"top left": (slice(0, 376), slice(0, 384), True),
          "bottom left": (slice(386, 674), slice(0, 384), False)}


def weights(length, width, angle):
    """The weights of an average that falls off as a bell curve, and sum to 1."""
    reach = int(3 * max(length, width)) + 1
    y, x = np.mgrid[-reach:reach + 1, -reach:reach + 1]
    along = x * np.cos(angle) + y * np.sin(angle)
    across = -x * np.sin(angle) + y * np.cos(angle)
    bell = np.exp(-(along / length) ** 2 / 2 - (across / width) ** 2 / 2)
    return bell / bell.sum()


def average(picture, bell):
    """The weighted sum around every place, by the Fourier transform."""
    reach = len(bell) // 2
    size = [side + 2 * reach for side in picture.shape]
    product = np.fft.irfft2(np.fft.rfft2(picture, size) * np.fft.rfft2(bell, size), size)
    return product[reach:reach + picture.shape[0], reach:reach + picture.shape[1]]


def score(chance, lit):
    chance = np.clip(chance, 0.002, 0.998)
    return lit * np.log(chance) + (1 - lit) * np.log(1 - chance)


def one_trial(lit, usable, bells, random):
    """The scores of the round averages and of the mixture at the hidden places."""
    hidden = (random.random(lit.shape) < 0.2) & usable
    kept = (usable & ~hidden).astype(float)
    usual = (lit * kept).sum() / kept.sum()
    wide = weights(6, 6, 0)
    around = average(kept, wide) + 1e-9
    forecasts, errors = [], []
    for bell in bells:
        own = bell[len(bell) // 2, len(bell) // 2]
        light, places = average(lit * kept, bell), average(kept, bell)
        forecasts.append((light + 0.02 * usual) / (np.maximum(places, 0) + 0.02))
        # How well it foretells the kept dots nearby, each left out of its own average
        without = ((light - own * lit * kept + 0.02 * usual)
                   / (np.maximum(places - own * kept, 0) + 0.02))
        errors.append(average(-score(without, lit) * kept, wide) / around)
    forecasts, errors = np.array(forecasts), np.array(errors)
    trust = np.exp(-60 * (errors - errors.min(axis=0)))
    mixture = (trust * forecasts).sum(axis=0) / trust.sum(axis=0)
    plain = [score(forecast, lit)[hidden].mean() for forecast in forecasts[:len(ROUND)]]
    return plain, score(mixture, lit)[hidden].mean()


def main(name):
    picture = np.asarray(Image.open(name).convert("RGB")).astype(int)
    bells = [weights(width, width, 0) for width in ROUND]
    bells += [weights(3 * width, width, turn * np.pi / DIRECTIONS)
              for width in THIN for turn in range(DIRECTIONS)]
    for title, (rows, columns, woven) in PANELS.items():
        lit = (picture[rows, columns].max(axis=2) > 40).astype(float)
        usable = np.ones(lit.shape, bool)
        if woven:
            usable[1::2, 1::2] = False
        trials = [one_trial(lit, usable, bells, np.random.default_rng(seed)) for seed in range(5)]
        plain = 1000 * np.array([trial[0] for trial in trials])
        mixed = 1000 * np.array([trial[1] for trial in trials])
        best = plain.mean(axis=0).argmax()
        gain = mixed - plain[:, best]
        print(f"{title}: best round average, width {ROUND[best]}: {plain[:, best].mean():.1f}; "
              f"with directions: {mixed.mean():.1f}")
        print(f"   gain {gain.mean():+.1f}, from {gain.min():+.1f} to {gain.max():+.1f} in the "
              "five trials", flush=True)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    if not os.path.isfile(sys.argv[1]):
        sys.exit(f"There is no file {sys.argv[1]!r} in this folder.")
    main(sys.argv[1])
