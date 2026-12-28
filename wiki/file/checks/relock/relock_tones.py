"""Shows that the sound of RELOCK, once its silences are taken out, has level tones that fit tables in a
computer file. Written to be read.

    python3 relock_tones.py RELOCK-9pV9mwnaeVA.webm

THE IDEA. If a file is played as sound at a fixed number of values a second, a table in it, a list whose
entries all have the same number of values, makes a level tone, because every entry begins in the same
way. Entries of 8 values make a tone of 1/8 of the rate and its multiples, 2/8 and 3/8; entries of 3
values make one of 1/3. The rate is not known, but tables of both kinds must lead to the SAME rate.

HOW. 1. The silences are cut out and the pieces joined (relock_breaks.py finds them). 2. The rest is
divided into sections of 10 seconds. In each, on both sides, the program looks for the tone between 250
and 1,100 hertz that stands highest above its surroundings, and lists it if it is 20 times as strong.
3. For every rate from 2,000 to 4,000 values a second it counts how many of the listed tones lie within
0.4% of 1/8, 2/8, 3/8 or 1/3 of the rate.

CONTROLS. All other rates, and the listed tones replaced by random ones, 1,000 times.

EXPECTED. 20.9 minutes of sound remain. 36 tones are listed. The best rate is 2,775 to 2,776 values
a second, which 28 of the 36 fit; a rate more than 2% away fits 14 at most. The tones near 1/8,
2/8, 3/8 and 1/3 of it, each by itself, give 2,774 to 2,776. Of random tones 4 fit in the middle
case, and 8 at most.
WHAT THIS DOES NOT SHOW. Which file it is, or that no other kind of sound has such tones. The wiki grades
it as very likely.
Needs Python 3, numpy and ffmpeg, and video_steps.py and relock_breaks.py in the same folder.
"""
import sys

import numpy as np

from relock_breaks import RATE, sounding_rounds
from video_steps import check_files

SECTION, SIZE = 10 * RATE, 2 ** 15
PARTS = np.array([1 / 8, 2 / 8, 3 / 8, 1 / 3])
RATES = np.arange(2000, 4001)


def strongest_tone(wave):
    """The tone that stands highest above its surroundings, and how many times."""
    windows = np.lib.stride_tricks.sliding_window_view(wave, SIZE)[::SIZE // 4] * np.hanning(SIZE)
    power = (np.abs(np.fft.rfft(windows, 4 * SIZE, axis=1)) ** 2).mean(axis=0)
    hertz = np.fft.rfftfreq(4 * SIZE, 1 / RATE)
    use = (hertz > 250) & (hertz < 1100)
    power, hertz = power[use], hertz[use]
    around = np.array([np.median(power[max(0, k - 240):k + 240]) for k in range(len(power))])
    best = int((power / around).argmax())
    return hertz[best], (power / around)[best]


def fitting(tones):
    """For each rate, the number of tones that lie at one of the four parts of it."""
    ideal = RATES[:, None] * PARTS
    return (np.abs(tones[None, :, None] / ideal[:, None] - 1) < 0.004).any(axis=2).sum(axis=1)


def main(video):
    heights, begins, ends, silent = sounding_rounds(video)
    whole = np.concatenate([heights[a:b] for a, b, quiet in zip(begins, ends, silent) if not quiet])
    print(f"{len(whole) / RATE / 60:.1f} minutes of sound without the silences")
    tones = []
    for start in range(0, len(whole) - SECTION, SECTION):
        for side, name in ((0, "left"), (1, "right")):
            tone, times = strongest_tone(whole[start:start + SECTION, side].astype(float))
            if times >= 20:
                tones.append(tone)
                print(f"   {start // RATE // 60:2}:{start // RATE % 60:02} {name:5} {tone:7.1f} hertz, "
                      f"{times:.0f} times its surroundings")
    tones = np.array(tones)
    count = fitting(tones)
    best = RATES[count == count.max()]
    print(f"{len(tones)} tones. Best rate {best.min():,} to {best.max():,} values a second: "
          f"{count.max()} tones fit")
    far = np.abs(RATES / best.mean() - 1) > 0.02
    print(f"   CONTROL, best rate more than 2% away: {count[far].max()}")
    for part, name in zip(PARTS, ("1/8", "2/8", "3/8", "1/3")):
        near = np.abs(tones / (best.mean() * part) - 1) < 0.01
        if near.any():
            print(f"   {name}: {near.sum()} tones, middle {np.median(tones[near]):.1f} hertz, "
                  f"so the rate is {np.median(tones[near]) / part:,.0f}")
    chance = np.random.default_rng(0)
    mixed = [fitting(chance.uniform(250, 1100, len(tones))).max() for _ in range(1000)]
    print(f"   CONTROL, random tones: {np.median(mixed):.0f} fit in the middle case, {max(mixed)} at most")


if __name__ == "__main__":
    check_files(sys.argv[1:2], __doc__)
    main(sys.argv[1])
