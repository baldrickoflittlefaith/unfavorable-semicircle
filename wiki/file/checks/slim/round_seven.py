"""Shows that the seventh round of SLIM begins with the colors of the second, turned in the same way
in which the colors of the first return in the sixth. Written to be read.

    python3 round_seven.py "♐SLIM 0-TZzDa-e1nJs.webm" "♐SLIM 1-7aTUD2s0lDA.webm"
                           "♐SLIM 2-lIx4kwmklU4.webm" "♐SLIM 3-DezMGw0g5W0.webm"

HOW. The four videos send one list of 14,130 colors six times and begin it a seventh time. Red, green
and blue are taken as the three directions of a space, so that all colors of a round can be turned
together. The turn that carries round 1 to round 6 is measured on the first half of these two rounds
only. The same turn, unchanged, is then applied to rounds 1 to 5, and each is compared with round 7,
which had no part in the measurement. The measure is the likeness (correlation): 1 is identical, 0
unrelated.

GIVEN. The length of the list, 14,130, and that each video begins with two frames that do not belong
to it. slim_surface.py and first_frames.py show both.

CONTROLS. Rounds 1, 3, 4 and 5 against round 7; round 2 moved by 300 frames; round 2 without the turn.

EXPECTED. Round 6 is round 1 turned by 52 degrees; on the half not used, the likeness is 0.83.
Round 7 has 1,620 colors and round 2, turned in the same way, reaches 0.82 there. Rounds 1, 3, 4
and 5 reach 0.06 to 0.18, round 2 at the wrong place 0.06, and round 2 without the turn 0.57.
Needs Python 3, numpy and ffmpeg, and video_steps.py in the same folder.
"""
import sys

import numpy as np

from video_steps import check_files, colours, likeness

LIST = 14130


def best_turn(one, other):
    """The turn, never a mirror image, that brings the points of `one` nearest to `other`."""
    u, _, v = np.linalg.svd(one.T @ other)
    return u @ np.diag([1, 1, np.sign(np.linalg.det(u @ v))]) @ v


def main(videos):
    sent = np.concatenate([colours(video)[2:] for video in videos])
    rounds = [sent[k * LIST:(k + 1) * LIST] for k in range(7)]
    half = LIST // 2
    middle_1, middle_6 = rounds[0][:half].mean(axis=0), rounds[5][:half].mean(axis=0)
    turn = best_turn(rounds[0][:half] - middle_1, rounds[5][:half] - middle_6)
    angle = np.degrees(np.arccos((np.trace(turn) - 1) / 2))

    def turned(colors):
        return (colors - middle_1) @ turn + middle_6

    print(f"{len(sent):,} colors. The turn from round 1 to round 6: {angle:.0f} degrees")
    print(f"round 1, turned, against round 6, in the half not used to measure: "
          f"{likeness(turned(rounds[0][half:]), rounds[5][half:]):.2f}")
    last = rounds[6]
    print(f"round 7 has {len(last):,} colors. Against it, turned in the same way:")
    for number in range(5):
        print(f"   {'round' if number == 1 else 'CONTROL, round'} {number + 1}: "
              f"{likeness(turned(rounds[number][:len(last)]), last):.2f}")
    print(f"   CONTROL, round 2 moved by 300 frames: "
          f"{likeness(turned(rounds[1][300:300 + len(last)]), last):.2f}")
    print(f"   CONTROL, round 2 without the turn: "
          f"{likeness(rounds[1][:len(last)], last):.2f}")


if __name__ == "__main__":
    check_files(sys.argv[1:], __doc__, 4)
    main(sys.argv[1:])
