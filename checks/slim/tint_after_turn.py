"""Tests whether the tint in part of SLIM's frames was added after the colors of round 6 were turned.
Written to be read.

    python3 tint_after_turn.py "SLIM 0" "SLIM 1" "SLIM 2" "SLIM 3"

with the full names that the files have. It also needs slim_surface.obj from the same page.

THE BACKGROUND. SLIM sends one list of 14,130 colors about six times ("rounds"). In round 6 the
colors of round 1 return, turned as a whole (slim_surface.py shows it). In part of all frames one
or two of red, green and blue are lowered by 11 to 13%, which is called the tint.

THE IDEA. Two frames of one round that show the same corner have the same color, but for the tint.
If the tint came last, the difference in round 6 is still "one or two of red, green and blue lower by
about 12%, the rest equal". If the tint had been there before the turn, it was turned with the
colors, and this holds only after the turn is undone.

THE TEST. All pairs of frames of one corner are taken whose colors are 6 to 25 levels apart. In
what share of them does each of the three numbers either agree within 3% or differ by 9 to 15%, at
least one of them by the latter, and all of these lower in the same frame? This is counted for
rounds 1 to 6 as posted, and for round 6 with the turn undone. CONTROL: round 1, turned by the
calculation as round 6 was turned. This is what a tint before the turn would give.

The turn is measured on the first half of rounds 1 and 6 and tested on the second half.

EXPECTED. Turn 52 degrees, likeness 0.81. A tint explains 24 to 27% of the pairs in rounds 1 to 5,
and 24% in round 6 as posted. With the turn of round 6 undone it is 9%, and in the CONTROL 6%. The
tint came after the turn.

Needs Python 3, numpy, ffmpeg, and video_steps.py in the same folder.
"""
import os
import sys

import numpy as np

from video_steps import check_files, colours, likeness

SURFACE = "slim_surface.obj"
ROUND = 14130                                          # frames of the list
SURPLUS, IN_A_VIDEO = 2, 21600                         # frames at the start, and frames of the list
SENT = [0, 1, 3]                                       # corners of a square in SURFACE that are sent


def pairs_of_one_corner():
    """Places in the list that show the same corner, each with the next one of its kind."""
    if not os.path.isfile(SURFACE):
        sys.exit(f"{SURFACE} is not in this folder. It is on the page SLIM of the wiki.")
    with open(SURFACE, encoding="utf-8") as file:
        faces = [line.split()[1:] for line in file if line.startswith("f ")]
    corner = np.array(faces, int)[:, SENT].ravel()
    order = np.argsort(corner, kind="stable")
    same = corner[order][1:] == corner[order][:-1]
    return order[:-1][same], order[1:][same]


def best_turn(one, other):
    """The turn that brings one cloud of points onto the other, with the middles of both."""
    a, b = one.mean(axis=0), other.mean(axis=0)
    left, _, right = np.linalg.svd((one - a).T @ (other - b))
    side = np.sign(np.linalg.det(right.T @ left.T))
    return right.T @ np.diag([1, 1, side]) @ left.T, a, b


def share_with_a_tint(points, pairs):
    one, other = points[pairs[0]], points[pairs[1]]
    apart = np.linalg.norm(one - other, axis=1)
    used = (apart > 6) & (apart < 25) & (np.minimum(one, other) > 20).all(axis=1)
    one, other = one[used], other[used]
    step = (one - other) / np.maximum(one, other)
    lowered = (np.abs(step) > 0.09) & (np.abs(step) < 0.15)
    equal = np.abs(step) < 0.03
    direction = np.where(lowered, np.sign(step), 0).sum(axis=1)
    fits = (lowered | equal).all(axis=1) & lowered.any(axis=1)
    return (fits & (np.abs(direction) == lowered.sum(axis=1))).mean()


def main(videos):
    pairs = pairs_of_one_corner()
    frames = np.concatenate([colours(video)[SURPLUS:SURPLUS + IN_A_VIDEO] for video in videos])
    rounds = [frames[k * ROUND:(k + 1) * ROUND] for k in range(6)]
    half = ROUND // 2
    turn, a, b = best_turn(rounds[0][:half], rounds[5][:half])
    angle = np.degrees(np.arccos((np.trace(turn) - 1) / 2))
    print(f"the turn from round 1 to round 6: {angle:.0f} degrees; on the half not used to measure "
          f"it the likeness is {likeness((rounds[0][half:] - a) @ turn.T, rounds[5][half:] - b):.2f}")
    print("\nshare of pairs that a tint of about 12% explains")
    for number, points in enumerate(rounds, 1):
        print(f"   round {number} as posted              {share_with_a_tint(points, pairs):.0%}")
    undone = (rounds[5] - b) @ turn + a
    print(f"   round 6, the turn undone          {share_with_a_tint(undone, pairs):.0%}")
    made = (rounds[0] - a) @ turn.T + b
    print(f"   CONTROL, round 1 turned as round 6 {share_with_a_tint(made, pairs):.0%}")


if __name__ == "__main__":
    if len(sys.argv) != 5:
        sys.exit(__doc__)
    check_files(sys.argv[1:])
    main(sys.argv[1:])
