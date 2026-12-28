"""Compares the dots of BRILL's short videos with the frames of two long videos, BRILL 49999 and
BRINE 2. Written to be read.

    python3 brill_dots.py "♐BRILL 49999-D9X9r2QYFlc.webm" "BRINE 2-8IFXh_87c4o.webm" brill_colours.csv
            june_22_brill_composite.jpg N2AraFz.png Rlmh9gG.png BcV2zCW.png   (one line)

BACKGROUND. Each of the videos BRILL 0 to 40220 shows one flat color with about ten small dots of
other brightness. Those after 29273 are lost, except one. The long video BRILL 49999 shows another
color in every frame, and its frames have dots too.

WHAT IT SHOWS.
1. The long video was put together from the finished frames of the series: the dots of a short
   video stand in the frame that has its number.
2. This holds for lost videos too. Two screenshots of February 25, 2016, the day on which the
   channel was closed, show the small pictures of five lost videos. Four of the five numbers occur
   in the long video, and their dots fit there. Their brightness fits as well, and that of the fifth
   fits the picture that was posted in 2022. On February 24, 2016, MWire laid the dots of about 276
   videos over each other, and this picture too agrees with the frames of those numbers.
3. BRINE 2 has the colors of the series, but not its dots.

HOW. From each frame its middle brightness is taken away, so that only the dots remain. Two frames
are compared by the likeness (correlation) of all 2,500 points: 1 if the dots are the same, 0 if
unrelated. Each short video is compared with ALL frames of the long one, and the program prints
which of them is most like it.

GIVEN. Which frame has which number. The long video was made with 38 pixels a second and saved with
30 frames, so frame k shows number k x 38 / 30 + 0.35, without the fraction, and one number in five
is dropped. BRINE 2 starts at number 20000, and its frame k shows number 20000 + 1.85 k - 2.9. Both
rules are tested here. Also where the small pictures lie in the screenshots (PICTURES), and which
numbers MWire's picture holds (MWIRE); MWire named a longer block, 31089 to 32084.

CONTROLS. 1: the best of all 39,000 other frames. 2: the same, and for MWire's picture all other
blocks of 276 numbers. 3: the colors one, two and ten
numbers further on, and the dots of the long video at the same numbers.

EXPECTED. 1: each of the 36 clips whose number is not dropped fits its own frame best, at about
0.7. 2: 40181, 40182, 40208 and 40210 fit their own numbers best, at 0.50 to 0.68; MWire's
picture has 0.68 with its own block and less than 0.1 with any other. 3: the
brightness agrees within 3 levels in 99% of the frames, and the likeness of the dots is 0.00.

INPUTS. The 36 short videos are fetched by the program (3 MB; the list stands in one_recording.py).
The screenshots are on this wiki and at https://i.imgur.com/N2AraFz.jpg and .../Rlmh9gG.jpg,
MWire's picture is .../BcV2zCW.png.
brill_colours.csv lists the videos held. june_22_brill_composite.jpg is the picture of 2022, from
the community's wiki. Needs Python 3, numpy, Pillow, ffmpeg, and one_recording.py and
video_steps.py in the same folder.
"""
import csv
import re
import sys

import numpy as np
from PIL import Image

from one_recording import CLIPS, fetch
from video_steps import check_files, likeness, pictures

SIDE = 50                                                 # the videos have 50 x 50 points
# number: (screenshot, row of its middle). All begin at column 128, 7.68 points to a point
PICTURES = {40181: ("Rlmh9gG.png", 537), 40182: ("N2AraFz.png", 527),
            40183: ("Rlmh9gG.png", 189), 40208: ("N2AraFz.png", 875),
            40210: ("N2AraFz.png", 179)}


MWIRE = 31810, 32085                                      # the numbers in MWire's picture


def number_in_long_video(frame):
    return (frame * 38 / 30 + 0.35).astype(int)


def number_in_brine_2(frame):
    return 20000 + np.floor(1.85 * frame - 2.9).astype(int)


def all_frames(video):
    return np.array(list(pictures(video, SIDE, grey=True)))


def only_dots(frames):
    """Each frame less its middle brightness. Strong dots are cut at 60, so that no single one
    decides."""
    frames = frames.astype(np.float32).reshape(len(frames), -1)
    return np.clip(frames - np.median(frames, axis=1, keepdims=True), -60, 60)


def ready(dots):
    """Each picture less its mean and divided by its strength. The sum of the products of two such
    pictures is their likeness."""
    dots = dots - dots.mean(axis=-1, keepdims=True)
    return dots / np.maximum(np.linalg.norm(dots, axis=-1, keepdims=True), 1e-6)


def report(title, scores, numbers, own):
    order = np.argsort(-scores)
    if own not in numbers:
        print(f"   {title}: not shown by the long video. Best frame {scores[order[0]]:.2f}, at "
              f"number {numbers[order[0]]}")
        return None
    place = int(np.flatnonzero(numbers == own)[0])
    other = order[0] if order[0] != place else order[1]
    print(f"   {title}: own number {scores[place]:.2f}, best of the others {scores[other]:.2f}")
    return scores[place], scores[other]


def small_picture(name, middle):
    """A picture of 50 x 50 points from a screenshot. The upper and the lower part were cut off,
    and at the lower right the length of the video is written over it."""
    screen = np.asarray(Image.open(name).convert("L")).astype(np.float32)
    size, left, height = 7.68, 128, 284
    dots, seen = np.zeros((SIDE, SIDE), np.float32), np.zeros((SIDE, SIDE), bool)
    for row in range(SIDE):
        y = middle + (row - 24.5) * size
        if abs(y - middle) > (height - size) / 2:
            continue
        for column in range(47):
            if row >= 25 and column >= 37:
                continue
            x = left + (column + 0.5) * size
            # the middle of the point, away from its blurred edges
            part = screen[round(y - size / 4):round(y + size / 4) + 1,
                          round(x - size / 4):round(x + size / 4) + 1]
            dots[row, column], seen[row, column] = part.mean(), True
    bright = np.median(dots[seen])
    return np.clip(dots - bright, -60, 60).ravel(), seen.ravel(), bright


def overlaid_dots(name):
    """The picture that MWire made by laying the dots of many videos over each other: for each of
    the 50 x 50 points, whether a dot is there. The points lie 5.845 apart in the picture."""
    light = np.asarray(Image.open(name).convert("RGB")).astype(int).max(axis=2)
    there = np.zeros((SIDE, SIDE), bool)
    for row in range(SIDE):
        for column in range(SIDE):
            y, x = round(4.35 + 5.845 * row), round(8.35 + 5.845 * column)
            there[row, column] = light[max(0, y - 1):y + 2, max(0, x - 1):x + 2].max() > 60
    return there.ravel()


def main(long_video, brine, table, picture_2022, *others):
    frames = all_frames(long_video)
    numbers = number_in_long_video(np.arange(len(frames)))
    bright = np.median(frames.reshape(len(frames), -1), axis=1)
    dots = only_dots(frames)
    print(f"BRILL 49999: {len(frames):,} frames, numbers {numbers[0]} to {numbers[-1]}")
    with open(table, encoding="utf-8", newline="") as file:
        held = {int(row["number"]) for row in csv.DictReader(file)}
    shown = set(numbers.tolist())
    late, early = set(range(29274, 40221)), set(range(29274)) - held
    print(f"   it shows {len(late & shown):,} of the {len(late):,} numbers from 29274 to 40220, "
          f"and {len(early & shown)} of the {len(early)} missing before")

    print("1. the short videos against all frames")
    results, prepared = [], ready(dots)
    for name, checksum, _ in CLIPS:
        own = int(re.search(r"\d{5}", name)[0])
        clip = next(pictures(fetch("BRILL series/", name, checksum), SIDE, first=20, grey=True))
        scores = prepared @ ready(only_dots(clip[None])[0])
        results.append(report(f"BRILL {own}", scores, numbers, own))
    pairs = np.array([pair for pair in results if pair])
    print(f"   {(pairs[:, 0] > pairs[:, 1]).sum()} of {len(pairs)} fit their own number best. "
          f"Middle likeness {np.median(pairs[:, 0]):.2f}, CONTROL {np.median(pairs[:, 1]):.2f}")

    print("2. the small pictures of lost videos against all frames")
    large = np.asarray(Image.open(picture_2022).convert("L"))
    for own, (name, middle) in PICTURES.items():
        small, seen, level = small_picture(name, middle)
        report(f"BRILL {own}", ready(dots[:, seen]) @ ready(small[seen]), numbers, own)
        in_long = f"{bright[numbers == own][0]:.0f}" if own in shown else "dropped"
        print(f"      brightness {level:.0f}; in the long video {in_long}; in the picture of 2022 "
              f"{large[own // 1000, own % 1000]}")

    laid_over = overlaid_dots(others[2])
    print(f"   MWire's picture: {laid_over.sum():,} of 2,500 points have a dot")
    first, last = MWIRE
    length = last - first + 1
    strong = np.abs(dots) >= 40
    results = []
    for begin in [first] + [n for n in range(first % length, 40221, length) if n != first]:
        block = strong[(numbers >= begin) & (numbers < begin + length)].sum(axis=0)
        results.append(likeness(block, laid_over))
    print(f"      likeness with the dots of the frames {first} to {last}: {results[0]:.3f}")
    print(f"      CONTROL, the best of {len(results) - 1} other blocks of {length} numbers: "
          f"{max(results[1:]):.3f}")

    print("3. BRINE 2 against the long video")
    frames_2 = all_frames(brine)
    numbers_2 = number_in_brine_2(np.arange(len(frames_2)))
    bright_2 = np.median(frames_2.reshape(len(frames_2), -1), axis=1)
    prepared_2 = ready(only_dots(frames_2))
    place = {int(number): k for k, number in enumerate(numbers)}
    for further in (0, 1, 2, 10):
        pairs = [(k, place[n + further]) for k, n in enumerate(numbers_2.tolist())
                 if n + further in place]
        near = np.mean([abs(bright_2[a] - bright[b]) <= 3 for a, b in pairs])
        same = np.median([prepared_2[a] @ prepared[b] for a, b in pairs])
        label = "the same number    " if not further else f"CONTROL, {further:2d} further on"
        print(f"   {label}: {len(pairs):,} frames, brightness within 3 levels in {near:.1%}; "
              f"likeness of the dots {same:+.3f}")


if __name__ == "__main__":
    check_files(sys.argv[1:], __doc__, 7)
    main(*sys.argv[1:])
