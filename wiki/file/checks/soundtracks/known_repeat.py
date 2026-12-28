"""Tests that a stretch of a sound was already heard a given time earlier. Written to be read.

    python3 known_repeat.py VIDEO SIDE BEGIN END EARLIER [BEGIN END EARLIER ...]

SIDE is left or right, BEGIN and END are the stretch, and EARLIER says how much earlier it was heard,
all in seconds. For JALVINSACH, for example: left 3790 4500 3609.522.

sound_loop.py finds a passage that returns again and again at one distance. GOLDEN and JALVINSACH
return at changing distances, which another search found (analysis/loops/). This program tests them.

HOW. Ten seconds are taken at eleven even places of the stretch and compared with the ten seconds so much
earlier, which may be moved by up to 5 milliseconds. The measure is the likeness (correlation): 1 is
the same wave, 0 an unrelated one.

CONTROL. The same ten seconds, compared with what was heard one second earlier still.

EXPECTED. GOLDEN, left 13640 16955 6361.361 7270 9715 4273.529: 0.94 or more at 20 of 22 places; the two
others stand at the ends of the second stretch. JALVINSACH, left 3790 4500 3609.522 6480 6925
3609.522 7440 8110 7264.266: 0.42 to 0.58 at all 33 places, because another sound lies over the
repeated one. The control stays under 0.25. Such agreement over ten seconds cannot come about by luck.

Needs Python 3, numpy and ffmpeg, and sound_loop.py in the same folder.
"""
import os
import sys

import numpy as np

from sound_loop import PIECE, clock, compare


def main(video, side, stretches):
    print(f"{os.path.basename(video)}, {side} side")
    side = int(side == "right")
    for begin, end, earlier in stretches:
        found, control = [], []
        for start in np.linspace(begin, end - PIECE, 11) - earlier:
            for distance, kept in ((earlier, found), (earlier + 1, control)):
                result = compare(video, side, start, distance)
                if result:
                    kept.append(result[0])
        print(f"   {clock(begin)} to {clock(end)}, heard {earlier:,.3f} s earlier from "
              f"{clock(begin - earlier)} on:\n      " + " ".join(f"{value:.2f}" for value in found)
              + f"   CONTROL {max(control):.2f} at most")


if __name__ == "__main__":
    words = sys.argv[1:]
    if (len(words) < 5 or len(words) % 3 != 2 or not os.path.isfile(words[0])
            or words[1] not in ("left", "right")):
        sys.exit(__doc__)
    numbers = [float(word) for word in words[2:]]
    main(words[0], words[1], list(zip(numbers[::3], numbers[1::3], numbers[2::3])))
