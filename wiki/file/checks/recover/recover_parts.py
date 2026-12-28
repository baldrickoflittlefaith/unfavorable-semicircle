"""Shows two things in the pictures of the video RECOVER: its first stripes return turned by 45
degrees, and one of its parts is the flicker with which the video CRIMP begins. Written to be read.

    python3 recover_parts.py RECOVER.webm CRIMP.webm [other videos ...]

with the names that the files have. The other videos are controls for the flicker.

1. THE STRIPES. Frames 0 to 16 show level stripes, later parts sloping ones. A picture of level
   stripes is fully described by one row of numbers, the brightness from top to bottom; one of
   stripes that slope at 45 degrees by the brightness across the slope. The row of frames 0
   to 16 is laid on the row of every later part, in all sizes from 0.6 to 1.6, in both directions
   and moved by up to 8 points.
   CONTROL: the other parts. They have stripes of similar width, but they are not the same ones.

2. THE FLICKER. The first 20 frames of CRIMP are laid over every run of 20 frames of RECOVER. From
   each run its average picture is taken away, so that only the flicker counts.
   CONTROLS: all other places in RECOVER; the 20 frames in 10,000 random orders; other videos.

GIVEN. The frames at which a new part begins (frame_rhythm.py finds them). The match of the stripes
was noticed first and measured afterward.

EXPECTED. The stripes return in frames 17 to 19 at 0.98, turned clockwise, at the same size and not
moved. The parts after them reach 0.82 at most, in part only at another size. CRIMP's flicker fits
best from frame 120 of RECOVER, 4.00 seconds, at 0.87. Controls: 0.04 at most at other places, 0.57
in random orders, 0.05 in other videos.

Needs Python 3, numpy, ffmpeg and video_steps.py in the same folder.
"""
import sys

import numpy as np

from video_steps import check_files, likeness, pictures

STILL = (0, 17)
PARTS = [(17, 20), (20, 40), (40, 60), (60, 80), (80, 100), (100, 120), (140, 154)]
FLICKER = 20                                           # frames


def along_the_slope(picture):
    """The average brightness of each diagonal that runs from upper left to lower right, by its
    distance from the middle of the picture, in points."""
    numbers = np.arange(-45, 46)                       # the shortest, in the corners, are left out
    values = [np.diagonal(picture, k).mean() for k in numbers]
    return numbers / np.sqrt(2), np.array(values)


def best_fit(level, distances, sloping):
    """Lays the row of the level stripes on that of the sloping ones in every size and place."""
    middle = (len(level) - 1) / 2
    best = (-1, 0, 0, "")
    for direction, name in ((-1, "clockwise"), (1, "the other way")):
        for size in np.arange(0.6, 1.601, 0.02):
            for moved in np.arange(-8, 8.1, 0.5):
                place = middle + direction * (distances - moved) / size
                known = (place >= 0) & (place <= len(level) - 1)
                if known.sum() < 40:
                    continue
                laid = np.interp(place[known], np.arange(len(level)), level)
                best = max(best, (likeness(laid, sloping[known]), size, moved, name))
    return best


def test_stripes(film):
    print("\n1. THE LEVEL STRIPES OF FRAMES 0 TO 16 LAID ON THE LATER PARTS")
    level = np.median(film[slice(*STILL)], axis=0).mean(axis=1)
    for first, end in PARTS:
        distances, sloping = along_the_slope(np.median(film[first:end], axis=0))
        fit, size, moved, name = best_fit(level, distances, sloping)
        print(f"   frames {first:3d} to {end - 1:3d}: likeness {fit:.2f} at a size of {size:.2f}, "
              f"moved by {moved:+.1f} points, turned {name}")


def flicker(film):
    """Every run of 20 frames less its average picture, as rows of numbers of length 1."""
    runs = np.array([film[k:k + FLICKER] - film[k:k + FLICKER].mean(axis=0)
                     for k in range(len(film) - FLICKER + 1)]).reshape(-1, FLICKER, film[0].size)
    size = np.sqrt((runs ** 2).sum(axis=(1, 2)))       # below 1: a picture that stands still
    return runs / np.maximum(size, 1)[:, None, None]


def test_flicker(film, crimp, others):
    print("\n2. THE FIRST 20 FRAMES OF CRIMP LAID OVER EVERY RUN OF RECOVER")
    wanted = flicker(crimp[:FLICKER])[0]
    runs = flicker(film)
    scores = (runs * wanted).sum(axis=(1, 2))
    best = scores.argmax()
    away = np.abs(np.arange(len(scores)) - best) > 3
    print(f"   best from frame {best}, {best / 30:.2f} seconds: likeness {scores[best]:.2f}")
    print(f"   CONTROL, places more than 3 frames away: {scores[away].max():.2f} at most")
    chance = np.random.default_rng(1)
    table = runs[best] @ wanted.T                      # each frame of one against each of the other
    orders = [table[chance.permutation(FLICKER), np.arange(FLICKER)].sum() for _ in range(10000)]
    print(f"   CONTROL, the 20 frames in 10,000 random orders: {max(orders):.2f} at most")
    for video in others:
        frames = np.array(list(pictures(video, 25, count=4000, grey=True)), dtype=np.float32)
        print(f"   CONTROL, {video}: {(flicker(frames) * wanted).sum(axis=(1, 2)).max():.2f}")


def main(recover, crimp, others):
    film = np.array(list(pictures(recover, 52, grey=True)), dtype=float)
    print(f"RECOVER: {len(film)} frames")
    test_stripes(film)
    small = [np.array(list(pictures(video, 25, count=300, grey=True)), dtype=np.float32)
             for video in (recover, crimp)]
    test_flicker(*small, others)


if __name__ == "__main__":
    check_files(sys.argv[1:], __doc__, least=2)
    main(sys.argv[1], sys.argv[2], sys.argv[3:])
