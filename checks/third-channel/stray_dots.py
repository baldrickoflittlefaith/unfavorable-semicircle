"""Counts the stray dots in the frames of long videos. Written to be read.

    python3 stray_dots.py VIDEO [VIDEO ...]

BACKGROUND. The long videos show one plain color in each frame. In many of them a few single
points of the frame are lighter or darker than the rest. The videos of the channels that all accept
as genuine have such dots; the question is whether those of the disputed channels have the same.

WHAT IT SHOWS. In the accepted videos a frame has one to six dots on average, and 18% of them or more
are dark. In PORT, RUN, CFO and FORM 0, on the disputed channel, it has fewer than three, and nearly all
are light. NODE, DIFF and GEN show none. The format of the file is not the reason, because the MP4
copy of an accepted video has as many dots as its WebM copy.

HOW. Every 20th frame is read, in shades of gray, at 50 x 50 points. A frame counts if it is plain
and neither very dark nor very light (brightness 90 to 170 of 255), so that light and dark dots can
both be seen. A dot is a point that differs from the middle brightness of the frame by more than 25
and more than each of its eight neighbors. A picture that stands for several frames counts once.
For videos without dots the last column is the check: how far the strongest single point of a
typical plain frame lies from the plain color, whatever its brightness.

GIVEN. The limits 25, 90 and 170, which were set before the first count.

CONTROL. Videos held in two formats. BRING has dots in its WebM copy and none in its MP4 copy, so
that a copy without dots does not prove that the uploaded video had none.

Needs Python 3, numpy, ffmpeg and video_steps.py. The videos are fetched with get_files.py. They
are large; two are enough for a comparison.
"""
import os
import sys

import numpy as np

from video_steps import check_files, pictures

LIMIT = 25                                                # levels of 255
EVERY = 20                                                # one frame in so many is read


def find_dots(frame):
    """Two pictures of the same size: where a light dot stands, and where a dark one."""
    away = np.pad(frame.astype(float) - np.median(frame), 1)
    strength = np.abs(away)
    neighbours = [np.roll(strength, (down, right), (0, 1))
                  for down in (-1, 0, 1) for right in (-1, 0, 1) if down or right]
    dot = (strength > LIMIT) & (strength > np.max(neighbours, axis=0))
    return (dot & (away > 0))[1:-1, 1:-1], (dot & (away < 0))[1:-1, 1:-1]


def main(videos):
    print("pictures  dots in one   dark ones   without a dot   strongest point   video")
    for video in videos:
        seen, counts, strongest = set(), [], []
        for frame in pictures(video, 50, filters=f"select=not(mod(n\\,{EVERY}))", grey=True):
            middle = np.median(frame)
            away = np.abs(frame - middle)
            if (away < 12).mean() < 0.97:                 # not a plain frame
                continue
            strongest.append(away.max())
            if not 90 <= middle <= 170:
                continue
            light, dark = find_dots(frame)
            key = middle, light.tobytes(), dark.tobytes()
            if key not in seen:
                seen.add(key)
                counts.append((light.sum(), dark.sum()))
        name = os.path.basename(video)
        if not counts:
            print(f"{0:8}   no plain frame of middle brightness   {name}")
            continue
        light, dark = np.array(counts).T
        dots = light + dark
        share = f"{dark.sum() / dots.sum():.0%}" if dots.sum() else "-"
        print(f"{len(counts):8,}  {dots.mean():11.2f}   {share:>9}   {(dots == 0).mean():13.0%}   "
              f"{np.median(strongest):15.0f}   {name}", flush=True)


if __name__ == "__main__":
    check_files(sys.argv[1:], __doc__)
    main(sys.argv[1:])
