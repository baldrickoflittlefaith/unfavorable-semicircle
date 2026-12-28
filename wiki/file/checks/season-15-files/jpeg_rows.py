"""Shows that six noises of season 15 are JPEG pictures played as sound. Written to be read.

    python3 jpeg_rows.py NOISE.mp4 [NOISE.mp4 ...]

HOW. jpeg_labels.py explains the labels that a JPEG file has before each layer of its picture. One
kind of layer holds a single bit for each block of 8 x 8 points and each of three colors. A picture
of 128 x 128 blocks then has rows of 48 bytes, 6,144 bytes in all, directly after a label of 14 bytes
that the standard fixes.
SMALL PICTURES, about 13,000 bytes. The five labels before that layer, 184 bytes, are turned into
sound and laid on every place of the noise. The likeness (correlation) is 1 for equal waves.
   CONTROL: the 184 bytes in random order, 20 times, each at its best place.
LARGE PICTURES, over 100,000 bytes. There other labels stand before the layer, so it is found by its
rows. The program reads only the highest bit of each byte (is the height above the middle?) and
counts, for every stretch of 6,144 bytes, how many bits equal the one 48 bytes later. For unrelated
bits this is one half. Then it looks for the label of 14 bytes near the beginning of the best stretch.
DISTANCE is the mean difference between the wave and the heights expected, on a scale from -1 to 1.
   CONTROLS: the best stretch elsewhere, and the label with its bytes in 1,000 random orders. The
   label alone would not decide, because 14 bytes fit by chance somewhere in a long noise.

GIVEN. The rule by which each noise turned bytes into heights, which number_formats.py shows.

EXPECTED. Small pictures (970558, 192733, 958540, 86016): a likeness of 0.72 to 0.85, and 0.46 at
most in random order; 88 to 98% of the bits equal those 48 bytes later, and 66 to 78% those 47 or
49 later. Large pictures (657683 and 183263): 74% and 66%, against 55% and 52% elsewhere; the label
lies at a distance of 0.09 and 0.10, and 2 and 1 of 1,000 random orders do as well.
What the pictures show is unknown.
Needs Python 3, numpy and ffmpeg, and video_steps.py, jpeg_labels.py and number_formats.py in the
same folder.
"""
import re
import sys

import numpy as np

from jpeg_labels import all_labels, slide
from number_formats import ONE_BYTE, RATE, as_heard
from video_steps import check_files, sound

RULES = {"970558": "unsigned 8 bit", "192733": "unsigned 8 bit", "958540": "A-law", "86016": "A-law",
         "183263": "mu-law", "657683": "mu-law"}
LAYER = 128 * 128 * 3 // 8                                      # bytes


def distance(noise, content, table):
    """The mean difference between the noise and these bytes as sound, at every place."""
    piece = as_heard(np.r_[np.zeros(12), table[content], np.zeros(12)])[12:-12]
    windows = np.lib.stride_tricks.sliding_window_view(noise, len(piece))
    return np.abs(windows - piece)[:, 1:-1].mean(axis=1)


def small(noise, table, chance):
    labels = np.array(all_labels())
    wave = lambda content: as_heard(table[content]) - as_heard(table[content]).mean()
    fits = slide(noise, wave(labels))
    end = int(fits.argmax()) + len(labels)
    mixed = [slide(noise, wave(chance.permutation(labels))).max() for _ in range(20)]
    high = noise[end:end + LAYER] > 0
    alike = {k: np.mean(high[k:] == high[:-k]) for k in (47, 48, 49)}
    print(f"   five labels, 184 bytes: likeness {fits.max():.2f}. CONTROL, 20 random orders: "
          f"{max(mixed):.2f} at most")
    print(f"   behind them {alike[48]:.0%} of the bits equal the one 48 bytes later. CONTROL, 47 "
          f"and 49 bytes: {alike[47]:.0%} and {alike[49]:.0%}")


def large(noise, table, chance):
    high = noise > 0
    same = np.r_[0, np.cumsum(high[48:] == high[:-48])]
    alike = (same[LAYER - 48:] - same[:-(LAYER - 48)]) / (LAYER - 48)
    start = int(alike.argmax())
    far = np.abs(np.arange(len(alike)) - start) > LAYER
    print(f"   best stretch of rows of 48: {alike[start]:.0%} equal. CONTROL, the best stretch "
          f"elsewhere: {alike[far].max():.0%}")
    label = all_labels()[-14:]
    part = slice(start - 134, start + 120)
    apart = distance(noise[part], np.array(label), table)
    mixed = [distance(noise[part], chance.permutation(label), table).min() for _ in range(1000)]
    print(f"   label within 120 bytes of its beginning: distance {apart.min():.2f}. CONTROL, 1,000 "
          f"random orders: {np.median(mixed):.2f} in the middle; {np.mean(mixed <= apart.min()):.1%} "
          "do as well")


def main(videos):
    chance = np.random.default_rng(0)
    for video in videos:
        number = re.search(r"(\d+)-", video)[1]
        if number not in RULES:
            sys.exit(f"{video} is not one of the noises {', '.join(RULES)}.")
        noise = sound(video, RATE)
        noise = noise[1600:np.flatnonzero(np.abs(noise) > 0.02)[-1]]
        print(f"{number}, {len(noise):,} bytes, {RULES[number]}")
        (small if len(noise) < 20000 else large)(noise, ONE_BYTE[RULES[number]], chance)


if __name__ == "__main__":
    check_files(sys.argv[1:], __doc__)
    main(sys.argv[1:])
