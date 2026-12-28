"""Shows that the pictures of the video LANYARD run through a cycle of about 1.9 seconds, with five
faster swings in it. Written to be read.

    python3 lanyard_cycle.py LANYARD.mp4

with the name that the file has. It must be the copy from the archive of 2023; the older copy holds
many pictures too long.

HOW. The video has 15 frames a second, but only ten new pictures: every third frame, whose number
leaves 1 when divided by 3, repeats the one before (frame_rhythm.py shows this). The repeats and
the 14 black frames at the start are taken out. 291 pictures are left, a tenth of a second each.

  1. RETURN. How much do two pictures differ that lie so many pictures apart? If the film runs in a
     cycle, pictures a whole number of cycles apart are more alike than the others.
  2. SWINGS. Every point of the picture is a row of brightnesses in time. The program measures how
     strongly all points together swing with each period from 0.25 to 3 seconds (the Fourier
     transform). The strength 1 is the average over all periods.

GIVEN. The part from picture 98 to 257, 0:10.7 to 0:26.6, in which the cycle keeps its length. In
the first part it is a little shorter, in the last longer. No period is given.

CONTROLS. For the slow cycle: the same pictures in 500 random orders. For the fast swings a harder
one, because they might come from the slow cycle: only pictures within groups of four neighbors
change places, 500 times. This leaves the slow cycle and destroys the fast swings.

EXPECTED. 1: pictures 19, 38, 58 and 77 apart are more alike than those around them, 77 most of all.
2: a cycle of 1.93 seconds at strength 11.6 (random orders 2.0 at most) and swings of 0.384 seconds
at 5.3 (1.8 at most), so 5.0 swings in a cycle.

The program shows a regular change. It does not show whether the same pictures return, nor what
causes it. Needs Python 3, numpy, ffmpeg and video_steps.py in the same folder.
"""
import sys

import numpy as np

from video_steps import check_files, pictures

BLACK = 14                                             # frames at the start
PART = slice(98, 258)                                  # pictures in which the cycle is steady
PERIODS = 1 / np.linspace(1 / 30, 1 / 2.5, 1500)       # in pictures, 0.25 to 3 seconds
SLOW = PERIODS > 12
FAST = (PERIODS > 3) & (PERIODS < 5)


def swings(film):
    """The strength of all periods, for all points of the picture together."""
    change = film - film.mean(axis=0)
    times = np.arange(len(film))
    waves = np.exp(-2j * np.pi * times[None, :] / PERIODS[:, None])
    # The products of all pairs of pictures hold everything that is needed of the points
    pairs = change @ change.T
    power = np.einsum("pt,tu,pu->p", waves, pairs, waves.conj(), optimize=True).real
    return power / power.mean()


def show_return(film):
    print("\n1. HOW MUCH PICTURES DIFFER THAT LIE SO MANY APART (levels of 255)")
    apart = {k: np.abs(film[k:] - film[:-k]).mean() for k in range(5, 91)}
    # The usual difference near this distance, to which each is compared
    lower = {k: apart[k] - np.median([apart[j] for j in range(max(5, k - 9), min(90, k + 9) + 1)])
             for k in range(10, 86)}
    lows = [k for k in range(11, 85) if lower[k] < -0.5
            and lower[k] == min(lower[j] for j in range(max(10, k - 6), min(85, k + 6) + 1))]
    print("   more alike than those around them: "
          + ", ".join(f"{k} apart ({lower[k]:+.1f})" for k in lows))


def main(video):
    frames = np.array(list(pictures(video, 50, grey=True)), dtype=np.float32)
    kept = [k for k in range(BLACK, len(frames)) if k % 3 != 1]
    film = frames[kept].reshape(len(kept), -1)
    print(f"{len(frames)} frames, {len(film)} pictures without the repeats")
    if len(film) != 291:
        print("NOTE: 291 were expected. Is it the copy from the archive of 2023?")
    show_return(film[PART])

    print("\n2. SWINGS")
    steady = film[PART]
    strength = swings(steady)
    slow, fast = PERIODS[SLOW][strength[SLOW].argmax()], PERIODS[FAST][strength[FAST].argmax()]
    chance = np.random.default_rng(1)
    shuffled = [swings(steady[chance.permutation(len(steady))]).max() for _ in range(500)]
    print(f"   slow cycle: {slow / 10:.2f} seconds, strength {strength[SLOW].max():.1f}")
    print(f"   CONTROL, any period in 500 random orders: {max(shuffled):.1f} at most")
    in_fours = []
    for _ in range(500):
        order = np.arange(len(steady)).reshape(-1, 4)
        order = chance.permuted(order, axis=1).ravel()
        in_fours.append(swings(steady[order])[FAST].max())
    print(f"   fast swings: {fast / 10:.3f} seconds, strength {strength[FAST].max():.1f}")
    print(f"   CONTROL, 500 orders that keep the slow cycle: {max(in_fours):.1f} at most")
    print(f"   swings in a cycle: {slow / fast:.2f}")


if __name__ == "__main__":
    check_files(sys.argv[1:], __doc__)
    main(sys.argv[1])
