"""Shows that the bars of the video UPRIGHT are the grid of the video DELOCK, made smaller and
repeated like a tile (step 2), and that the fine pattern between them is the still picture with
which DELOCK begins (step 3). Written to be read.

    python3 upright_tile.py UPRIGHT.webm DELOCK.webm [other videos ...]

with the names that the files have. The other videos are controls.

WHAT IT SHOWS
  1. UPRIGHT repeats itself. Its frames move a little from side to side, so they are first moved
     back onto one another and averaged. The average is then compared with itself, moved by 30 to
     46 points down or across. CONTROL: all distances but the best.
  2. The repeated picture has the grid of DELOCK, about 0.39 times as large. DELOCK (100 x 100 points) is made
     smaller, repeated and laid under UPRIGHT (50 x 50 points) at every place and in several sizes.
     CONTROLS: DELOCK turned and mirrored, places more than 5 points of DELOCK away from the best,
     and the other videos. The bars of DELOCK alone, white on black, fit almost as well as DELOCK
     itself. So this step shows the grid and says nothing about the pattern between the bars.
  3. It is the still picture that opens DELOCK, its first three seconds. Later the grid of DELOCK
     stays and the fine pattern behind it changes. So the average of the whole video is taken away,
     from DELOCK and from UPRIGHT, and what is left of UPRIGHT between the bars is compared with
     what is left of every three seconds of DELOCK. The size and place are those of step 2.
     CONTROL: all other seconds; and the two halves of UPRIGHT's frames, each by itself.
  4. How much of UPRIGHT this still explains. A point of UPRIGHT is predicted from the 7 x 7 points
     of the small picture around its place; the 49 weights are the same everywhere (such a rule can
     sharpen or soften a picture, but not draw one). They are found by least squares on seven
     eighths of the picture and tested on the last eighth, in turn. A point and its repeat are
     always in the same eighth.
  5. What is left is no compression noise. A film is made from the still alone, with the movements
     of UPRIGHT, packed as a video of the same kind (VP8), once finely and once coarsely, and
     measured in the same way. The pictures of UPRIGHT take up about 36,500 bytes.

GIVEN. That frames 128 to 169 of UPRIGHT are left out: the picture is lost there and returns bit by
bit. That the bars of DELOCK are the points brighter than 100 of 255 on average.

EXPECTED
  1. 39 points, down and across, at 0.95 both times. Other distances 0.7 at most.
  2. 0.75, at a size of 0.39; the bars alone 0.72. Other places 0.44 at most, turned or mirrored
     0.47, other videos 0.24.
  3. The window that begins at second 0, at 0.33 in the first half of the frames and 0.41 in the
     second. Windows from second 3 on 0.18 at most. (A finer method on the wiki, which moves the
     frames by quarters of a point and applies the weights of step 4, gives 0.5 and 0.6.)
  4. 77%. What is left, 23%, has no known origin.
  5. The film made from the still alone leaves 0.7% if packed finely and 1.5% if packed coarsely.

Needs Python 3, numpy, ffmpeg (with the usual encoder libvpx) and video_steps.py in the same
folder.
"""
import os
import subprocess
import sys

import numpy as np

from video_steps import check_files, likeness, pictures

LOST = range(128, 170)                                 # frames of UPRIGHT without a whole picture
SIZES = np.arange(0.36, 0.4201, 0.005)                 # how much smaller DELOCK may be
FARTHEST = 3                                           # points by which a frame may have moved
SECOND = 30                                            # frames


def moved(picture, down, across):
    """The picture moved by whole points; the edge is continued with its last points."""
    wide = np.pad(picture, FARTHEST, mode="edge")
    down, across = FARTHEST - down, FARTHEST - across
    return wide[down:down + len(picture), across:across + len(picture)]


def lined_up(frames):
    """Moves every frame to where it fits the average of all best, three times over."""
    steps = range(-FARTHEST, FARTHEST + 1)
    moves = [(down, across) for down in steps for across in steps]
    inner = slice(FARTHEST, -FARTHEST)
    average = frames.mean(axis=0)
    for _ in range(4):
        chosen = [max(moves, key=lambda m: likeness(moved(f, *m)[inner, inner],
                                                    average[inner, inner])) for f in frames]
        fitted = np.array([moved(f, *m) for f, m in zip(frames, chosen)])
        average = fitted.mean(axis=0)
    return fitted, chosen


def cover(start, size, points, first=0):
    """How much of each of the 100 rows of the repeated picture lies under each row of UPRIGHT.
    `start` is the row of the picture under UPRIGHT's row 0; `size` is 0.39 or so."""
    table = np.zeros((points, 100))
    for row in range(points):
        begin = start + (first + row) / size
        end = begin + 1 / size
        for one in range(int(np.floor(begin)), int(np.ceil(end))):
            table[row, one % 100] += (min(one + 1, end) - max(one, begin)) * size
    return table


def laid_under(picture, place, border=0):
    """The picture, made smaller and repeated, as it lies under the 50 x 50 points of UPRIGHT."""
    down, across, row, column = place
    points = 50 + 2 * border
    return (cover(row, down, points, -border) @ picture
            @ cover(column, across, points, -border).T)


def best_place(picture, target):
    """Tries all sizes and every second row and column. Returns the likeness, the place, and the
    best likeness at the same size more than 5 rows or columns away."""
    goal = (target - target.mean()) / target.std() / target.size
    best = (-1, None)
    starts = np.arange(0, 100, 2)
    for size in SIZES:
        covers = np.array([cover(start, size, 50) for start in starts])
        scores = np.zeros((50, 50))
        for i, rows in enumerate(covers):
            laid = np.einsum("jk,ckl->cjl", rows @ picture, covers.transpose(0, 2, 1))
            scores[i] = (laid * goal).sum(axis=(1, 2)) / laid.std(axis=(1, 2))
        i, j = np.unravel_index(scores.argmax(), scores.shape)
        if scores[i, j] > best[0]:
            best, all_scores = (scores[i, j], (size, size, starts[i], starts[j])), scores
    score, place = best
    apart = [np.abs((starts - start + 50) % 100 - 50) > 5 for start in place[2:]]
    return score, place, all_scores[apart[0][:, None] | apart[1][None, :]].max()


def refined(picture, target, place):
    """Improves the two sizes and the place in smaller and smaller steps."""
    place, score = list(place), likeness(laid_under(picture, place), target)
    for step in (1, 0.5, 0.25, 0.12, 0.06):
        better = True
        while better:
            better = False
            for i, unit in enumerate((0.004, 0.004, 1, 1)):
                for sign in (1, -1):
                    trial = place.copy()
                    trial[i] += sign * step * unit
                    if (new := likeness(laid_under(picture, trial), target)) > score + 1e-6:
                        place, score, better = trial, new, True
    return place, score


def explained(target, picture, place):
    """The prediction of every point from the 7 x 7 points around its place, and its share."""
    wide = laid_under(picture, place, border=3)
    around = np.stack([wide[i:i + 50, j:j + 50].ravel() for i in range(7) for j in range(7)], 1)
    rows, columns = np.mgrid[:50, :50] % 39
    group = ((rows // 5 * 3 + columns // 5 * 5) % 8).ravel()       # eighths, in blocks of 5 x 5
    values, predicted = target.ravel(), np.zeros(2500)
    for eighth in range(8):
        known, asked = group != eighth, group == eighth
        middle, level = around[known].mean(axis=0), values[known].mean()
        a = around[known] - middle
        weights = np.linalg.solve(a.T @ a + 30 * len(a) * np.eye(49), a.T @ (values[known] - level))
        predicted[asked] = (around[asked] - middle) @ weights + level
    share = 1 - ((values - predicted) ** 2).sum() / ((values - values.mean()) ** 2).sum()
    return predicted.reshape(50, 50), share


def packed(frames, quality):
    """The frames as a VP8 video, and read back from it. A higher number is a coarser video."""
    name = f"upright-from-delock-alone-{quality}.webm"
    data = frames.round().clip(0, 255).astype(np.uint8).tobytes()
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "gray",
                    "-s", "50x50", "-r", "30", "-i", "-", "-pix_fmt", "yuv420p", "-c:v", "libvpx",
                    "-threads", "1", "-b:v", "5M", "-qmin", str(quality), "-qmax", str(quality),
                    name], input=data, check=True)
    print(f"   {name}: {os.path.getsize(name):,} bytes;", end="")
    return grey(name, 50)


def grey(video, side):
    return np.array(list(pictures(video, side, grey=True)), dtype=float)


def test_repeat(average):
    print("\n1. UPRIGHT COMPARED WITH ITSELF, MOVED")
    for name, picture in (("down", average), ("across", average.T)):
        scores = {k: likeness(picture[k:], picture[:-k]) for k in range(30, 47)}
        best = max(scores, key=scores.get)
        rest = max(score for k, score in scores.items() if abs(k - best) > 1)
        print(f"   {name:6s} by {best} points: {scores[best]:.2f}; "
              f"other distances {rest:.2f} at most")


def test_delock(average, delock, others):
    print("\n2. DELOCK, MADE SMALLER AND REPEATED, UNDER UPRIGHT")
    score, place, elsewhere = best_place(delock, average)
    place, score = refined(delock, average, place)
    print(f"   DELOCK: likeness {score:.2f}, {place[0]:.3f} times as high and {place[1]:.3f} times "
          f"as wide\n   CONTROL, other places: {elsewhere:.2f} at most")
    bars = (delock > 100).astype(float)
    print(f"   the bars of DELOCK alone, white on black: {refined(bars, average, place)[1]:.2f}. "
          "So this shows the grid only")
    turned = [best_place(np.rot90(side, k), average)[0]
              for side in (delock, delock[:, ::-1]) for k in range(4)][1:]
    print(f"   CONTROL, DELOCK turned or mirrored, 7 ways: {max(turned):.2f} at most")
    for video in others:
        other = np.mean(list(pictures(video, 100, grey=True)), axis=0)
        print(f"   CONTROL, {video}: {best_place(other, average)[0]:.2f}")
    return place


def test_seconds(halves, frames, place):
    print("\n3. THE PATTERN BETWEEN THE BARS: WHICH THREE SECONDS OF DELOCK")
    whole = frames.mean(axis=0)
    seconds = len(frames) // SECOND
    windows = np.array([frames[SECOND * s:SECOND * (s + 3)].mean(axis=0) - whole
                        for s in range(seconds - 2)])
    bars = laid_under((whole > 100).astype(float), place, border=1)
    near = sum(bars[i:i + 50, j:j + 50] for i in range(3) for j in range(3)) / 9
    between = near < 0.02
    print(f"   {between.sum():,} of 2,500 points of UPRIGHT lie between the bars")
    for name, half in zip(("first", "second"), halves):
        rest = (half - explained(half, whole, place)[0])[between]
        scores = np.array([likeness(laid_under(w, place)[between], rest) for w in windows])
        print(f"   {name} half of the frames: best from second {scores.argmax()}, likeness "
              f"{scores.max():.2f}; {len(scores) - 3} windows from second 3 on: "
              f"{scores[3:].max():.2f} at most")


def main(upright, delock, others):
    film = grey(upright, 50)
    kept = np.array([k for k in range(len(film)) if k not in LOST])
    fitted, moves = lined_up(film[kept])
    average = fitted.mean(axis=0)
    halves = fitted[kept < LOST.start].mean(axis=0), fitted[kept >= LOST.stop].mean(axis=0)
    print(f"UPRIGHT: {len(film)} frames, {len(kept)} used")
    test_repeat(average)
    frames = grey(delock, 100)
    place = test_delock(average, frames.mean(axis=0), others)
    test_seconds(halves, frames, place)

    still = frames[:3 * SECOND].mean(axis=0)
    place, _ = refined(still, average, place)
    share = explained(average, still, place)[1]
    print(f"\n4. THE STILL EXPLAINS {share:.0%} OF UPRIGHT, and leaves {1 - share:.1%}")
    print("\n5. A FILM MADE FROM THE STILL ALONE")
    wide = laid_under(still, place, border=FARTHEST)
    made = np.array([wide[FARTHEST + d:FARTHEST + d + 50, FARTHEST + a:FARTHEST + a + 50]
                     for d, a in moves])
    for quality in (4, 40):
        again = lined_up(packed(made, quality))[0].mean(axis=0)
        share = explained(again, still, refined(still, again, place)[0])[1]
        print(f" the still explains {share:.0%} of it, and leaves {1 - share:.1%}")


if __name__ == "__main__":
    check_files(sys.argv[1:], __doc__, least=2)
    main(sys.argv[1], sys.argv[2], sys.argv[3:])
