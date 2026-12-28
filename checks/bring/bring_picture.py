"""Shows the size of the picture in BRING, and that a turned copy of it is mixed into it.
Written to be read.

    python3 bring_picture.py ♐BRING-XmpxptOVfi4.webm

WHAT IT SHOWS. 1. A row of the picture lasts 73.5 frames. The likely size is 147 x 147 pixels: the
video was made with 60 pixels a second and saved with 30 frames, so that every second pixel is
missing, like the black squares of a chessboard.
2. A copy of the picture, turned to the left by a quarter about its middle, is mixed into it.
3. The mixing was averaging. A black or white pixel counts 0.81 and the turned pixel on it 0.19, a
coloured pixel 0.41 and the turned one 0.59. Where the mixture can be recognised, the program puts
the pixel back to its own colour.

HOW. 1. Every frame becomes one colour. The likeness (correlation) of each pixel with the one two
rows lower is calculated for all widths. 2. The picture is turned and laid on itself, at 147 and at
other sizes. 3. The colours of BRING are not spread evenly: in red, green and blue most values lie
near 0 and 255, and some near 48 and 207. If 0.19 of a white pixel (255) is added to a black one, 48
results, and 0.81 of white alone gives 207. So a value of 48 must stand where the turned pixel is
bright, and 207 where it is dark.

GIVEN. The speed of 60 pixels, that the picture begins with the second pixel after the first frame
(START), and the four weights. The weights were found on one half of the pixels.

CONTROLS. 1: all other widths. 2: other sizes, a half turn, a quarter turn moved by one or two
pixels. 3:
the same counts with a quarter turn to the right and with a half turn.

EXPECTED. 1: 147 has the highest likeness. 2: likeness 0.1 at 147 x 147 for the quarter turn, and
0.03 at most at all others. 3: about 1 dark pixel in 4 has 48 if the turned one is bright, and 1 in
100 if it is dark. About 15% of the pixels can be put back, and the likeness with the turned
picture then falls.

WRITES bring.png: BRING as it is, and with the copy taken away as far as possible.

Needs Python 3, numpy, Pillow, ffmpeg and video_steps.py. The video is fetched with get_files.py.
"""
import sys

import numpy as np
from PIL import Image

from video_steps import check_files, colours, likeness

SIDE = 147
START = 3                                                 # pixels before the picture begins
NEAR = 20                                                 # how far a value may miss its step
NEAR_BOTH = 25                                            # the same for a mixture of two colours
PURE = np.array([[r, g, b] for r in (0, 255) for g in (0, 255) for b in (0, 255)], float)
WEIGHT_GREY, WEIGHT_COLOUR = 0.81, 0.41


def lay_out(frames, side=SIDE, start=START):
    """Frame f shows pixel 2 f - START. The places between are unknown (nan)."""
    picture = np.full((side * side, 3), np.nan)
    places = 2 * np.arange(len(frames)) - start
    inside = (places >= 0) & (places < side * side)
    picture[places[inside]] = frames[inside]
    return picture.reshape(side, side, 3)


def alike(one, other):
    """The likeness where both pictures have a pixel. White areas and other large forms are taken
    out first, so that only the fine parts are compared."""
    known = np.isfinite(one) & np.isfinite(other)
    return likeness(one[known], other[known])


def fine_parts(picture):
    """The brightest of red, green and blue, less the average of the known pixels around it."""
    bright = np.nanmax(np.nan_to_num(picture, nan=-1), axis=2)
    known = bright >= 0
    reach = 3
    padded = np.pad(np.where(known, bright, 0), reach)
    counted = np.pad(known.astype(float), reach)
    moves = [(y, x) for y in range(-reach, reach + 1) for x in range(-reach, reach + 1)]
    total = sum(np.roll(padded, move, (0, 1)) for move in moves)
    count = sum(np.roll(counted, move, (0, 1)) for move in moves)
    around = (total / np.maximum(count, 1))[reach:-reach, reach:-reach]
    return np.where(known, bright - around, np.nan)


def step_table(picture, turned):
    """How often a dark value is 48, and a bright one 207, for dark and bright turned values."""
    known = np.isfinite(picture) & np.isfinite(turned)
    own, other = picture[known], turned[known]
    result = []
    for full, mixed in ((0, 48), (255, 207)):
        for turned_bright in (False, True):
            there = other > 221 if turned_bright else other < 34
            plain = (np.abs(own - full) < NEAR) & there
            middle = (np.abs(own - mixed) < NEAR) & there
            result.append(middle.sum() / max(1, middle.sum() + plain.sum()))
    return result


def take_copy_away(picture, turned):
    """Tries the eight pure colours as the pixel's own. If own and turned colour together give what
    is seen, in red, green and blue, the pixel is put back to its own colour."""
    result = picture.copy()
    seen = np.isfinite(picture[..., 0]) & np.isfinite(turned[..., 0])
    seen &= ((picture > 30) & (picture < 225)).any(axis=2)
    for y, x in np.argwhere(seen):
        grey = PURE.min(axis=1) == PURE.max(axis=1)
        weight = np.where(grey, WEIGHT_GREY, WEIGHT_COLOUR)[:, None]
        miss = np.abs(weight * PURE + (1 - weight) * turned[y, x] - picture[y, x]).max(axis=1)
        if miss.min() < NEAR_BOTH:
            result[y, x] = PURE[miss.argmin()]
    changed = (result != picture) & np.isfinite(picture)
    return result, changed.any(axis=2)


def without_gaps(picture):
    """Missing pixels become the average of their neighbours, for the drawing only."""
    padded = np.pad(picture, ((1, 1), (1, 1), (0, 0)), constant_values=np.nan)
    beside = np.stack([padded[:-2, 1:-1], padded[2:, 1:-1], padded[1:-1, :-2], padded[1:-1, 2:]])
    count = np.isfinite(beside).sum(axis=0)
    return np.where(np.isfinite(picture), picture, np.nansum(beside, axis=0) / np.maximum(count, 1))


def main(video):
    frames = colours(video)
    bright = frames.mean(axis=1)
    print(f"1. {len(frames):,} frames. Likeness of each with the one a number of frames later:")
    scores = {later: likeness(bright[:-later], bright[later:]) for later in range(20, 301)}
    order = sorted(scores, key=scores.get, reverse=True)
    print("   the best: " + ", ".join(f"{later}: {scores[later]:.3f}" for later in order[:5]))
    print("   147 frames are two rows of 73.5. CONTROL, the best that is no multiple of 73.5: "
          f"{max(scores[n] for n in scores if min(n % 73.5, 73.5 - n % 73.5) > 3):.3f}")

    picture = lay_out(frames)
    print(f"2. {np.isfinite(picture[..., 0]).sum():,} of {SIDE * SIDE:,} pixels shown at "
          f"{SIDE} x {SIDE}")
    fine = fine_parts(picture)
    moved = [alike(fine, np.roll(np.rot90(fine), move, (0, 1)))
             for move in ((0, 2), (2, 0), (0, -2), (-2, 0), (1, 1), (-1, -1), (1, -1), (-1, 1))]
    print("   likeness with the picture turned left by a quarter: "
          f"{alike(fine, np.rot90(fine)):.3f}")
    print(f"   CONTROL, by a half: {alike(fine, np.rot90(fine, 2)):.3f}; a quarter turn moved by "
          f"one or two pixels: {max(moved):.3f} at most")
    others = {}
    for side in range(133, 162, 2):
        if side != SIDE:
            other = fine_parts(lay_out(frames, side))
            others[side] = alike(other, np.rot90(other))
    side = max(others, key=others.get)
    print(f"   CONTROL, 14 other sizes from 133 to 161: {others[side]:.3f} at most, at {side}")

    print("3. share of values that lie at the step between")
    for title, turns in (("turned left", 1), ("CONTROL, by a half", 2),
                         ("CONTROL, turned right", 3)):
        dark_dark, dark_bright, bright_dark, bright_bright = step_table(picture,
                                                                        np.rot90(picture, turns))
        print(f"   {title}: dark value 48 on dark {dark_dark:.1%}, on bright {dark_bright:.1%}; "
              f"bright value 207 on dark {bright_dark:.1%}, on bright {bright_bright:.1%}")
    cleaned, changed = take_copy_away(picture, np.rot90(picture))
    fine = fine_parts(cleaned)
    print(f"   {changed.sum():,} pixels, {changed.sum() / np.isfinite(picture[..., 0]).sum():.1%}, "
          f"put back. Likeness with the quarter turn then {alike(fine, np.rot90(fine)):.3f}")
    _, wrong = take_copy_away(picture, np.rot90(picture, 2))
    print(f"   CONTROL, with a half turn: {wrong.sum():,}")
    pair = np.concatenate([without_gaps(picture), np.full((SIDE, 6, 3), 128.0),
                           without_gaps(cleaned)], axis=1)
    drawing = Image.fromarray(np.clip(np.nan_to_num(pair), 0, 255).round().astype(np.uint8))
    drawing.resize((drawing.width * 4, drawing.height * 4), 0).save("bring.png")
    print("   wrote bring.png")


if __name__ == "__main__":
    check_files(sys.argv[1:], __doc__)
    main(sys.argv[1])
