"""Asks whether other pictures of the channel have two slanted directions, as BROTHER has.
Written to be read.

    python3 two_directions.py BROTHER-picture.png LOCK-picture.png PORT-picture.png ...

The pictures are written by picture_size.py from the videos.

BACKGROUND. The lines of BROTHER run at 45 and 135 degrees, so that the picture looks level when it is
turned. This program applies the first step of slanted_lines.py to any picture.

HOW. The largest square in the middle of the picture is cut into overlapping tiles of 64 pixels, and
the strength of the detail along each of 180 directions is measured in each tile. The strongest
direction is noted, taken out, and the strongest of the rest noted as well. 0 is level and 90
upright.

THE RULE. A picture counts as BROTHER does if both directions are stronger than their control, stand
at right angles to within 3 degrees, and lie more than 5 degrees from level and upright.

CONTROL. The tiles are turned at random against each other, 1,000 times. The limit is what 99 of 100
of these cases stay under. BROTHER itself is the control that the rule finds what it should.

EXPECTED. "two slanted directions" for BROTHER only.

LIMITS. The method is weak: of 20 pictures that this project turned for a test, a longer form of it
recognized four. GOLDEN and HARVEST consist of panels and need to be taken apart first; the
longer program did so (analysis/turned/measure.py). Nothing here excludes a turned picture without
straight lines.

Needs Python 3, numpy and Pillow, and slanted_lines.py in the same folder.
"""
import os
import sys

import numpy as np
from PIL import Image

import slanted_lines as steps


def two_directions(grey):
    """Both directions, each with its strength and its control."""
    rows = steps.strength_by_direction(grey)
    side = int(np.sqrt(len(rows)))
    block = (np.arange(side)[:, None] // 4 * 100 + np.arange(side) // 4).ravel()
    block = np.unique(block, return_inverse=True)[1]          # 4 x 4 tiles are turned together
    first = steps.strongest(rows, block)
    near = np.abs((np.arange(180) - first[0] + 90) % 180 - 90) <= 15
    rest = rows / rows[:, ~near].mean(axis=1, keepdims=True)
    rest[:, near] = 1
    return first, steps.strongest(rest, block)


def main(names):
    print("picture                 first direction            second direction")
    for name in names:
        grey = np.asarray(Image.open(name).convert("RGB")).astype(float).mean(axis=2)
        steps.SIZE = min(grey.shape) // steps.STEP * steps.STEP
        top, left = ((length - steps.SIZE) // 2 for length in grey.shape)
        found = two_directions(grey[top:top + steps.SIZE, left:left + steps.SIZE])
        angles = [direction for direction, _, _ in found]
        clear = all(strength > limit for _, strength, limit in found)
        square = abs(abs(angles[0] - angles[1]) - 90) <= 3
        slanted = all(5 < angle % 90 < 85 for angle in angles)
        print(f"{os.path.basename(name):22} " + "   ".join(
            f"{direction:3} degrees, {strength:.2f} ({limit:.2f})"
            for direction, strength, limit in found)
            + ("   two slanted directions" if clear and square and slanted else "   no"),
            flush=True)
    print("in parentheses: the CONTROL, tiles turned at random")


if __name__ == "__main__":
    if len(sys.argv) < 2 or not all(os.path.isfile(name) for name in sys.argv[1:]):
        sys.exit(__doc__)
    main(sys.argv[1:])
