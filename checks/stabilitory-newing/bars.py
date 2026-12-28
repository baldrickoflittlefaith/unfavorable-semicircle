"""Reads the bars of Stabilitory Newing's videos and draws the picture hidden in them.

    python3 bars.py RATE RATE.webm                    the video RATE, a few seconds
    python3 bars.py BROTHER FOLDER                    all 56 videos of BROTHER, in one folder
    python3 bars.py BELT FOLDER                       all 25 videos of BELT

WHAT IT SHOWS. Every frame has 50 white bars. The height of the third, written down from frame to
frame and laid out in rows, is a picture. All 50 bars follow from 37 hidden numbers by one rule.

TEST 1, THE COUNT. The number of sets of bars is a square: 128 x 128, 100 x 100 or 365 x 365.
TEST 2, THE ROW. In a picture a pixel resembles the one above it. Each height is compared with the
one a full row later, for all rows from 20 to 600. The LIKENESS is 1 for identical and about 0 for
unrelated heights. The length found should be the side of the square.
   CONTROL: the second bar, which looks the same in the video.
TEST 3, THE RULE. Behind each set stand 37 numbers, called number 2 to 38. Bar k is as high as the
smallest of the numbers from k/2 + 1 (k/2 rounded up) to k. Most sets of 50 heights could not
come from any such numbers, so the program counts those that could.
   CONTROLS: the bars 2 to 50 in 1,000 random orders, runs that begin one number earlier, and only
   36 numbers.
TEST 4, THE OTHER BARS. The picture of each bar, averaged in small squares, is compared with that
of the third. By the rule, bars 4, 8 to 14 and 19 to 36 should resemble it.
   CONTROL: the highest value when the rows of the one picture are moved against the other.

NEEDED. Python 3, numpy, Pillow, ffmpeg and the videos (python3 get_files.py files.tsv "RATE", the
wiki's page "Downloading the videos" explains it). Nothing is downloaded here. RATE.webm is wanted
and not the smaller RATE.mp4, in which many heights are off by a pixel or two.

EXPECTED. RATE: row 128 at 0.45, rule kept in 99.2% of the sets. BELT: 365 at 0.27, all sets but
one. BROTHER: 200 at 0.28, before 100 at 0.22, which are two rows and one; all sets. The controls
of test 3 stay below 1%, but with 36 numbers 95 to 96% fit, so the last number makes only a small
difference. In BROTHER bars 8 to 14 do not pass test 4.
"""
import os
import re
import subprocess
import sys

import numpy as np
from PIL import Image

SIZE = 50                                      # the videos are 50 x 50 pixels
TOP = 38                                       # the bars stand in the upper 38 rows
# name: frames for which the bars stand still, side of the picture, side of the averaged squares
SERIES = {"RATE": (1, 128, 8), "BROTHER": (30, 100, 10), "BELT": (2, 365, 5)}


# ------------------------------------------------------------------ The heights

def read_bars(video, step):
    """One line for each set of bars, with its 50 heights from 0 to 38."""
    process = subprocess.Popen(["ffmpeg", "-v", "error", "-threads", "1", "-i", video,
                                "-fps_mode", "passthrough", "-pix_fmt", "gray",
                                "-f", "rawvideo", "-"], stdout=subprocess.PIPE)
    sets, count = [], 0
    while len(raw := process.stdout.read(SIZE * SIZE)) == SIZE * SIZE:
        if count % step == step // 2:          # the middle of the time in which the bars stand
            frame = np.frombuffer(raw, np.uint8).reshape(SIZE, SIZE)
            sets.append((frame[:TOP] > 127).sum(axis=0))
        count += 1
    return np.array(sets, np.int64)


def find_videos(name, place):
    if os.path.isfile(place):
        return [place]
    numbers = {}
    for file in sorted(os.listdir(place)):
        found = re.search(rf"⊕ ?{name} (\d+)\b.*\.(webm|mp4|mkv)$", file)
        if found:
            numbers.setdefault(int(found[1]), os.path.join(place, file))
    return [numbers[number] for number in sorted(numbers)]


def drop_empty_end(bars):
    """In the last video of a series the bars stop when the picture is full. Bar 1 is then gone."""
    return bars[:np.flatnonzero(bars[:, 0])[-1] + 1]


# ------------------------------------------------------------------ Tests 1 and 2: the picture

def likeness(one, other):
    return np.corrcoef(one, other)[0, 1]


def find_row(heights):
    return {row: likeness(heights[row:], heights[:-row]) for row in range(20, 601)}


def test_the_row(bars, side):
    print("2. THE ROW. Likeness of heights one row apart, rows from 20 to 600")
    for title, bar in (("bar 3", 3), ("CONTROL, bar 2", 2)):
        scores = find_row(bars[:, bar - 1])
        best = sorted(scores, key=scores.get, reverse=True)[:4]
        print(f"   {title}: best", ", ".join(f"{row} ({scores[row]:.2f})" for row in best),
              "|", ", ".join(f"{row}: {scores[row]:.2f}" for row in (side - 1, side, side + 1)))


# ------------------------------------------------------------------ Test 3: the rule

def runs(earlier=0, last=38):
    """For the bars 2 to 50 the numbers of which each shows the smallest."""
    return [[n for n in range((k + 1) // 2 + 1 - earlier, k + 1) if 2 <= n <= last]
            for k in range(2, SIZE + 1)]


def sets_that_fit(bars, rule):
    """A number is at least as high as every bar in whose run it is. Take the lowest number that
    this allows. If the smallest in a run is still higher than the bar, no numbers fit.
    """
    least = np.zeros((SIZE + 1, len(bars)), np.int64)
    for bar, run in enumerate(rule, 1):
        least[run] = np.maximum(least[run], bars[:, bar])
    return np.all([least[run].min(axis=0) == bars[:, bar] for bar, run in enumerate(rule, 1)],
                  axis=0)


def test_the_rule(bars):
    fits = sets_that_fit(bars, runs())
    print(f"3. THE RULE is possible in {fits.sum():,} of {len(bars):,} sets ({fits.mean():.2%})")
    random, sample = np.random.default_rng(1), bars[:200]
    shares = []
    for _ in range(1000):
        order = np.concatenate([[0], 1 + random.permutation(SIZE - 1)])
        shares.append(sets_that_fit(sample[:, order], runs()).mean())
    print(f"   CONTROL, bars in 1,000 random orders, 200 sets: {np.mean(shares):.3%} on average, "
          f"{max(shares):.1%} at most")
    print(f"   CONTROL, runs begin one number earlier: {sets_that_fit(bars, runs(1)).mean():.2%}")
    print(f"   CONTROL, without number 38: {sets_that_fit(bars, runs(0, 37)).mean():.2%}")


# ------------------------------------------------------------------ Test 4: the other bars

def averaged(heights, side, square):
    """The picture in small squares, each the average of its pixels."""
    cut = side // square * square
    picture = heights.reshape(side, side)[:cut, :cut]
    return picture.reshape(cut // square, square, cut // square, square).mean(axis=(1, 3))


def test_the_bars(bars, side, square):
    third = averaged(bars[:, 2], side, square)
    show, close = [], []
    for bar in range(2, SIZE + 1):
        picture = averaged(bars[:, bar - 1], side, square)
        value = likeness(picture.ravel(), third.ravel())
        moved = max(likeness(np.roll(picture, k, axis=0).ravel(), third.ravel())
                    for k in range(1, len(picture)))
        if bar in (4, 8, 14, 19, 36, 37):
            close.append(f"bar {bar} {value:.2f} (moved {moved:.2f})")
        if bar != 3 and value > 1.3 * moved and value > 0.3:
            show.append(bar)
    print("4. THE OTHER BARS. Likeness to bar 3:", ", ".join(close))
    print("   bars above 0.3 and 1.3 times their control:", *show)


def write_picture(name, bars, side):
    scale = max(1, 500 // side)
    grey = (bars[:, 2] * 255 // TOP).astype(np.uint8).reshape(side, side)
    image = Image.fromarray(grey)
    image.resize((side * scale, side * scale), Image.Resampling.NEAREST).save(f"{name}.png")
    print(f"wrote {name}.png, the picture of bar 3")


def main(name, place):
    step, side, square = SERIES[name]
    videos = find_videos(name, place)
    if not videos:
        sys.exit(f"No videos of {name} are in {place!r}. Their names have ⊕{name} and a number")
    bars = drop_empty_end(np.concatenate([read_bars(video, step) for video in videos]))
    print(f"1. THE COUNT. {len(videos)} videos, {len(bars):,} sets of bars; "
          f"{side} x {side} = {side * side:,}")
    test_the_row(bars, side)
    test_the_rule(bars)
    if len(bars) != side * side:
        sys.exit("The sets do not fill the square. Is a video missing?")
    test_the_bars(bars, side, square)
    write_picture(name, bars, side)


if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[1].upper() not in SERIES:
        sys.exit(print(__doc__))
    if not os.path.exists(sys.argv[2]):
        sys.exit(f"There is no {sys.argv[2]!r}. Without arguments the program prints help.")
    main(sys.argv[1].upper(), sys.argv[2])
