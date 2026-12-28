"""Shows at which frames of a video the picture changes. Written to be read.

    python3 frame_rhythm.py HULL.webm 4           a new picture every 4 frames
    python3 frame_rhythm.py LANYARD.mp4 3         every third frame repeats the one before
    python3 frame_rhythm.py RECOVER.webm 20       a new picture every 20 frames

WHAT IT SHOWS. If a film was made at fewer pictures a second than it was saved with, the picture
changes only at certain frames, and these stand in a fixed rhythm.

HOW. Each frame is compared with the one before: how much the brightness of a point changes on
average, of 255 levels. The frames are then sorted by what is left when their number, counted from
0, is divided by the second number of the command. A change is large from 4 levels on. For RECOVER,
whose lines tremble, a likeness of the two frames under 0.6 counts instead.

GIVEN. That second number, the length of the rhythm.

CONTROL. The same steps in random order, 10,000 times: how often do the large changes then gather
as closely at one place of the rhythm?

EXPECTED. HULL: 30 of 33 changes where 1 is left over, by luck about 8. LANYARD: hardly any change
where 1 is left over (0.7), large ones elsewhere (16). RECOVER: the changes at frames 40, 60, 80,
100, 120 and 140, and two others at 17 and 154.
Needs Python 3, numpy and ffmpeg. The videos are fetched with get_files.py and files.tsv.
"""
import os
import re
import shutil
import subprocess
import sys

import numpy as np


def read_frames(video):
    """All frames in shades of gray, 50 x 50 points each."""
    result = subprocess.run(
        ["ffmpeg", "-nostdin", "-v", "error", "-i", video, "-map", "0:v:0", "-fps_mode",
         "passthrough", "-vf", "scale=50:50:flags=area", "-pix_fmt", "gray", "-f", "rawvideo", "-"],
        stdout=subprocess.PIPE)
    if result.returncode or not result.stdout:
        sys.exit(f"ffmpeg could not read the pictures of {video!r}.")
    return np.frombuffer(result.stdout, np.uint8).reshape(-1, 2500).astype(float)


def main(video, rhythm):
    frames = read_frames(video)
    change = np.abs(np.diff(frames, axis=0)).mean(axis=1)            # change[0] is at frame 1
    number = np.arange(1, len(frames))
    if rhythm > 10:
        # Lines that tremble change the brightness at every frame. A new picture is then one that
        # is unlike the last: the likeness (correlation) of the two falls below 0.6
        large = np.array([np.corrcoef(a, b)[0, 1] < 0.6 for a, b in zip(frames, frames[1:])])
    else:
        large = change >= 4
    print(f"{os.path.basename(video)}: {len(frames):,} frames; {large.sum()} changes are large")
    if rhythm > 10:
        print("   at frames " + " ".join(str(k) for k in number[large][:60]))
    print("   left over   average change   large changes")
    for rest in range(rhythm):
        here = number % rhythm == rest
        if rhythm <= 10 or large[here].any():
            print(f"   {rest:6d} {change[here].mean():15.1f} {large[here].sum():11d} of "
                  f"{here.sum()}")
    most = max(large[number % rhythm == rest].sum() for rest in range(rhythm))
    random = np.random.default_rng(1)
    as_many, usual = 0, []
    for _ in range(10000):
        mixed = random.permutation(large)
        counts = np.bincount(number % rhythm, weights=mixed, minlength=rhythm)
        as_many += counts.max() >= most
        usual.append(counts.max())
    print(f"   most at one place: {most}. CONTROL, in random order {np.median(usual):.0f} in the "
          f"middle case, and {most} or more in {as_many:,} of 10,000 orders")


if __name__ == "__main__":
    if len(sys.argv) != 3 or not re.fullmatch(r"[1-9]\d*", sys.argv[2]):
        sys.exit(__doc__)
    if not shutil.which("ffmpeg"):
        sys.exit("This program needs ffmpeg, a free program that decodes videos: "
                 "https://ffmpeg.org")
    if not os.path.isfile(sys.argv[1]):
        sys.exit(f"There is no file {sys.argv[1]!r} in this folder.")
    main(sys.argv[1], int(sys.argv[2]))
