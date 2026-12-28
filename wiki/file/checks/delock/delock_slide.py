"""Shows that the changing picture under the grid of DELOCK is a copy of the still one, which slides
by one cell at each of 86 steps and is multiplied by it. Written to be read.

    python3 delock_slide.py "♐DELOCK.mp4"

HOW. The frames between two changes are averaged, which gives 87 states. Pixels near a white line
are left out everywhere.
1. THE SLIDE. Each state is moved by 0 to 6 pixels to the right or down, or both, and compared with
the next state. If a layer slides, a move other than none fits best, the same at every step.
2. TIMES OR PLUS. The states are taken apart into a still layer (one color for each pixel) and a
sliding layer (one color for each cell). This is done twice: once as if the two were multiplied,
once as if they were added. Every fifth state is kept out, calculated from the two layers, and
compared with the real one. The way of joining that the video uses has the smaller error.
3. THE SAME PICTURE. The still layer is laid on the sliding one at every place.
   CONTROL: the same with the sliding layer mirrored or turned, in seven ways. As the original
   shares its colors and its softness, a likeness that comes from these would appear here as well.

GIVEN. The width of a cell, 2.89 pixels, and that the slide goes 51 steps to the right and then
35 down. Test 1 shows the directions by itself. In tests 2 and 3 a wrong path would blur the layers.

EXPECTED. 1: 51 steps to the right and 35 down, by 2 to 4 pixels each. 2: multiplied, a smaller
error in 17 of 17 states. 3: a likeness of 0.85, and 0.13 to 0.18 in the seven
controls.
Needs Python 3, numpy and ffmpeg, and video_steps.py in the same folder.
"""
import sys

import numpy as np

from video_steps import check_files, decode, likeness

STEP, CELL, WIDE = 2.89, 2.90, 160          # pixels of a step and of a cell; cells in a row
TOP = 2.175                                 # pixels: how far the first row of cells is cut off
RIGHT = 51                                  # steps to the right before the slide turns down


def states_of(video):
    """The average picture between two changes, and the pixels far from any white line."""
    frames = np.frombuffer(decode(video, "-map", "0:v:0", "-fps_mode", "passthrough", "-pix_fmt",
                                  "rgb24", "-f", "rawvideo"), np.uint8).reshape(-1, 100, 100, 3)
    change = [np.abs(a.astype(int) - b).mean() for a, b in zip(frames[1:], frames)]
    cuts = np.r_[0, np.flatnonzero(np.array(change) >= 8) + 1, len(frames)]
    states = np.array([frames[a:b].mean(axis=0) for a, b in zip(cuts, cuts[1:])])
    white = (states.min(axis=3) > 90).any(axis=0)
    near = np.zeros_like(white)
    for down in range(-3, 4):
        for right in range(-3, 4):
            near |= np.roll(white, (down, right), (0, 1))
    near[:4] = near[-4:] = near[:, :4] = near[:, -4:] = True
    return states, ~near


def moved_likeness(one, other, usable, down, right):
    y, x = np.nonzero(usable[:100 - down, :100 - right] & usable[down:, right:])
    return likeness(one[y, x], other[y + down, x + right])


def cells_of(step, y, x):
    """Which cell of the sliding layer lies over each pixel at this step."""
    row = np.floor((y + TOP - max(step - RIGHT, 0) * STEP) / CELL).astype(int) + 50
    column = np.floor((x - min(step, RIGHT) * STEP) / CELL).astype(int) + 70
    return row * WIDE + column


def taken_apart(values, cells, times):
    """The still and the sliding layer that fit best (least squares, one after the other)."""
    def in_cells(numbers):
        return np.stack([np.bincount(cells.ravel(), numbers[..., k].ravel(), WIDE * WIDE)
                         for k in range(3)], axis=1)
    still, seen = values.mean(axis=0), in_cells(np.ones(values.shape))
    for _ in range(30):
        if times:
            sliding = (in_cells(values * still) + 100) / (
                in_cells(np.broadcast_to(still ** 2, values.shape)) + 100)
            over = sliding[cells]
            still = (values * over).sum(axis=0) / ((over ** 2).sum(axis=0) + 1e-6)
        else:
            sliding = in_cells(values - still) / (seen + 2)
            still = (values - sliding[cells]).mean(axis=0)
    return still, sliding, seen[:, 0]


def main(video):
    states, usable = states_of(video)
    print(f"{len(states)} states, {usable.sum():,} pixels away from the lines")
    moves = [(d, r) for d in range(7) for r in range(7)]
    best = []
    for one, other in zip(states, states[1:]):
        # The logarithm turns a product into a sum; the average, which stands still, is taken away
        one, other = (np.log(s + 6) - np.log(states + 6).mean(axis=0) for s in (one, other))
        best.append(max(moves, key=lambda m: moved_likeness(one, other, usable, *m)))
    print("1. best move from each state to the next (down, right): steps")
    print("  ", {move: best.count(move) for move in sorted(set(best))})

    y, x = np.nonzero(usable)
    values = states[:, y, x]
    cells = np.array([cells_of(step, y, x) for step in range(len(states))])
    kept_out = np.arange(len(states)) % 5 == 2
    error = {}
    for times in (True, False):
        still, sliding, seen = taken_apart(values[~kept_out], cells[~kept_out], times)
        over = sliding[cells[kept_out]]
        made = still * over if times else still + over
        known = seen[cells[kept_out]] > 0
        error[times] = np.array([((m - v)[k] ** 2).mean() for m, v, k in
                                 zip(made, values[kept_out], known)])
    print(f"2. error in the states kept out: multiplied {error[True].mean():.0f}, added "
          f"{error[False].mean():.0f}; multiplied is better in "
          f"{(error[True] < error[False]).sum()} of {kept_out.sum()}")

    still, sliding, seen = taken_apart(values, cells, True)
    known = (seen >= 5).reshape(WIDE, WIDE)
    layer = np.log(np.maximum(sliding, 0.02)).reshape(WIDE, WIDE, 3)
    rows, columns = np.flatnonzero(known.any(axis=1)), np.flatnonzero(known.any(axis=0))
    box = np.s_[rows[0]:rows[-1] + 1, columns[0]:columns[-1] + 1]
    layer, known, still = layer[box], known[box], np.log(np.maximum(still, 1))
    print("3. the still layer laid on the sliding one: best likeness, and the place in cells")
    for turns in range(4):
        for mirrored in (False, True):
            a, k = np.rot90(layer, turns), np.rot90(known, turns)
            a, k = (a[:, ::-1], k[:, ::-1]) if mirrored else (a, k)
            found = []
            for down in np.arange(-10, len(a) - 25, 0.25):
                for right in np.arange(-10, a.shape[1] - 25, 0.25):
                    r = np.floor(y / CELL + down).astype(int)
                    c = np.floor(x / CELL + right).astype(int)
                    on = (r >= 0) & (c >= 0) & (r < len(a)) & (c < a.shape[1])
                    on[on] = k[r[on], c[on]]
                    if on.sum() >= 1500:
                        found.append((np.mean([likeness(still[on, i], a[r[on], c[on], i])
                                               for i in range(3)]), down, right))
            name = f"turned by {turns * 90} degrees" + (", mirrored" if mirrored else "")
            print(f"   {'CONTROL, ' + name if turns or mirrored else 'as it is'}: "
                  f"{max(found)[0]:.2f}, {max(found)[1]:.2f} down and {max(found)[2]:.2f} right")


if __name__ == "__main__":
    check_files(sys.argv[1:2], __doc__)
    main(sys.argv[1])
