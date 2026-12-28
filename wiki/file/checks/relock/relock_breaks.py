"""Shows that RELOCK has longer breaks which grow at a steady rate, and that the sound goes on after
them where it stopped. Written to be read.

    python3 relock_breaks.py RELOCK-9pV9mwnaeVA.webm

HOW. The sound is switched off 61 times a second (relock_silences.py shows this). Here it is divided
into rounds of 1/61 second, and a round counts as silent if both sides are quiet all through it.
1. A BREAK is a single sounding round between silent ones that has a neighbor of the same kind at the
usual distance, counted in sounding rounds. The program counts the silent rounds in each and lays a
straight line through the counts.
   CONTROL: the same silent rounds in random order. How many breaks would arise so?
2. DOES THE SOUND GO ON? A wave moves further the longer one waits. The program measures how far it
moves over known gaps inside the sound. Then it measures the step from the last height before a run of
silent rounds to the first height after it, and looks up which gap this equals. Four places on each
side are left out, because compression blurs them, so that 8 is the least that can be found. If the
sound had run on under the silence, over 800 places would be missing.
   CONTROL: the step from the same last height to a sounding round 20 rounds later.

GIVEN. The rate of 61 a second, the length of a cut (120 places of 723), and the limit for silence,
a loudness of 0.026, which lies in the gap between silent and sounding rounds. The stretch from
15:00 to 17:30 is left out of part 2: the sound there is nearly empty.

EXPECTED. 1: 9,116 of 100,650 rounds are silent. 222 single sounding rounds are found, 219 of them
at the usual distance; in random order 778, and none at this distance. The silent rounds in a break
grow by 1.49 a minute, and their likeness with the straight line is 0.905. 2: on both sides the
step equals that over a gap of 8 places, the least that can be found; in the control it is larger
than over 550 places. A stricter reading, which leaves out breaks with a wrong count, gives 1.7 a
minute and 0.988 (page on RELOCK).
Needs Python 3, numpy and ffmpeg, and video_steps.py in the same folder.
"""
import sys

import numpy as np

from video_steps import check_files, decode, likeness

RATE, ROUND = 44100, 44100 / 61
HALF_CUT, BLUR, SHORT = 60, 4, 12           # places
GAPS = np.r_[np.arange(0, 129, 8), 200, 300, 400, 550]


def breaks_in(silent):
    """The round of each burst, and the silent rounds before and after it."""
    run_starts = np.flatnonzero(np.r_[True, silent[1:] != silent[:-1]])
    lengths = np.diff(np.r_[run_starts, len(silent)])
    k = np.arange(1, len(lengths) - 1)
    k = k[~silent[run_starts[k]] & (lengths[k] == 1)]
    return run_starts[k], lengths[k - 1], lengths[k + 1]


def at_even_distance(burst, silent, step=None):
    """Which bursts have a neighbor at the usual number of sounding rounds, and this number."""
    apart = np.diff(np.cumsum(~silent)[burst])
    step = np.median(apart) if step is None else step
    good = np.abs(apart - step) <= 5
    return np.r_[False, good] | np.r_[good, False], step


def sounding_rounds(video):
    """The wave of both sides, the first and last place of the sounding part of each round, and which
    rounds are silent."""
    heights = np.frombuffer(decode(video, "-map", "0:a:0", "-ar", str(RATE), "-f", "s16le"),
                            "<i2").reshape(-1, 2)
    # The cut is the quietest sixth of the round, averaged over the first minute and a half
    first = np.abs(heights[:90 * RATE, 0].astype(int))
    loud = np.bincount((np.arange(len(first)) % ROUND / ROUND * 48).astype(int), first, 48)
    middle = (sum(np.roll(loud, k) for k in range(-2, 3)).argmin() + 0.5) / 48 * ROUND
    cuts = middle + ROUND * np.arange(int((len(heights) - middle) / ROUND))
    begins = np.round(cuts[:-1] + HALF_CUT).astype(int)          # of the sounding part of each round
    ends = np.round(cuts[1:] - HALF_CUT).astype(int)
    silent = np.array([np.abs(heights[a:b].astype(int)).mean(axis=0).max() < 0.026 * 32768
                       for a, b in zip(begins, ends)])
    return heights, begins, ends, silent


def main(video):
    heights, begins, ends, silent = sounding_rounds(video)
    burst, before, after = breaks_in(silent)
    print(f"1. {len(silent):,} rounds, {silent.sum():,} of them silent; {len(burst)} single "
          "sounding rounds between silent ones")
    even, middle_step = at_even_distance(burst, silent)
    print(f"   {even.sum()} of them follow or precede another after {middle_step:.0f} sounding "
          "rounds, give or take 5: the breaks")
    burst, total = burst[even], (before + after)[even]
    slope, start = np.polyfit(burst / 61 / 60, total, 1)
    print(f"   silent rounds in a break = {start:.1f} + {slope:.2f} x minutes; likeness with a "
          f"straight line {likeness(burst, total):.3f}")
    minutes = burst / 61 / 60
    for a in range(0, 30, 5):
        here = (minutes >= a) & (minutes < a + 5)
        print(f"   {a:2} to {a + 5:2} minutes: {np.median(total[here]) / 61:.2f} seconds silent")
    mixed = np.random.default_rng(0).permutation(silent)
    chance_burst = breaks_in(mixed)[0]
    print(f"   CONTROL, silent rounds in random order: {len(chance_burst)} single sounding rounds, "
          f"{at_even_distance(chance_burst, mixed, middle_step)[0].sum()} at this distance")

    print("2. which gap inside the sound equals the step across silent rounds?")
    runs = np.flatnonzero(~silent[:-1] & silent[1:])             # the last sounding round before
    nexts = np.array([k + 1 + np.argmin(silent[k + 1:]) for k in runs if not silent[k + 1:].all()])
    runs = runs[:len(nexts)]
    use = (runs / 61 < 900) | (runs / 61 > 1050)
    runs, nexts = runs[use], nexts[use]
    for side, name in ((0, "left"), (1, "right")):
        height = lambda place: heights[place[:, None] + np.arange(SHORT), side].mean(axis=1) / 32768
        stop, go = ends[runs] - BLUR - SHORT, begins[nexts] + BLUR
        inside = begins[nexts] + 4
        curve = np.array([np.median(np.abs(height(inside + SHORT + gap) - height(inside)))
                          for gap in GAPS])
        step = np.median(np.abs(height(go) - height(stop)))
        wrong = np.median(np.abs(height(begins[np.minimum(nexts + 20, len(begins) - 1)] + BLUR)
                                 - height(stop)))
        print(f"   {name}: {len(runs):,} runs of silent rounds, step {step:.4f}: a gap of "
              f"{GAPS[np.abs(curve - step).argmin()]} places. Steps over 8, 128 and 550 places: "
              f"{curve[1]:.4f}, {curve[16]:.4f}, {curve[-1]:.4f}")
        print(f"      CONTROL, to a round 20 later: {wrong:.4f}")


if __name__ == "__main__":
    check_files(sys.argv[1:2], __doc__)
    main(sys.argv[1])
