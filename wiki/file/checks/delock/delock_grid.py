"""Shows that one still picture lies under the moving grid of the video DELOCK. Written to be read.

    python3 delock_grid.py            downloads DELOCK (3 MB)
    python3 delock_grid.py FILE       uses another copy of DELOCK

WHAT IT SHOWS. White lines lie over a colored, dark picture that changes 86 times. Part of that
picture does not change.

HOW. 1. The frames at which the picture changes are counted. 2. The frames are divided into the
first and the second half, and each half is averaged. If nothing stood still under the grid, the
two averages would have little in common. They are compared only at pixels that lie at least 4
pixels from any that is ever white, because light spilled from the lines would agree as well.

CONTROL. One of the two averages is slid out of place, by 6 to 24 pixels in every direction. A
picture of soft blotches resembles its own copies a little, so this is not zero.

NOT SHOWN HERE. That the moving layer is a second copy of the same picture, which is multiplied by
the still one. The wiki's test log describes that test.
Needs Python 3, numpy and ffmpeg. It writes delock-still.png: the average of all frames, white
lines in gray.

EXPECTED. 86 changes. The likeness (correlation) of the two halves is 0.94 for brightness in place,
and under 0.5 out of place.
"""
import os
import shutil
import subprocess
import sys
import urllib.parse
import urllib.request
import zlib

import numpy as np

ARCHIVE = ("https://archive.org/download/unfavorable-semicircle-archive/"
           "Unfavorable%20Semicircle%20Archive.rar/")
FIRST_CHANNEL = "Unfavorable Semicircle Archive/First Youtube/"
DELOCK = ("", "\u2650DELOCK.mp4", "6b5d8634")
# a change of the picture: at least this difference on average, of 255
CHANGE = 8
WHITE = 90                        # a pixel is white if red, green and blue are all above this
FAR = 4                           # pixels: the least distance from anything that is ever white


def fetch(folder, name, checksum):
    """
    Download one video, unless it is here already, and compare its checksum with the archive's.
    """
    if not os.path.exists(name):
        address = ARCHIVE + urllib.parse.quote(FIRST_CHANNEL + folder + name, safe="")
        print("downloading", name, flush=True)
        try:
            urllib.request.urlretrieve(address, name + ".part")
        except OSError as error:
            sys.exit(f"The download failed: {error}\nThe video is at {address}\n"
                     f"It can also be saved in this folder under the name {name}")
        os.rename(name + ".part", name)
    with open(name, "rb") as file:
        if f"{zlib.crc32(file.read()):08x}" != checksum:
            sys.exit(f"{name} is not the file expected. Delete it and try again.")
    return name


def read_frames(video, size):
    """All frames as numbers: frame, row, column, and red, green or blue."""
    raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", video, "-map", "0:v:0",
                          "-fps_mode",
                          "passthrough", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                         stdout=subprocess.PIPE).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, size, size, 3)


def find_changes(frames):
    """
    The numbers of the frames that differ clearly from the one before, and the sizes of the
    differences. The file stores a whole new picture every 30 frames, which makes smaller jumps of
    its own.
    """
    difference = np.array([np.abs(one.astype(int) - other).mean() for one,
                           other in zip(frames[1:], frames)])
    return np.flatnonzero(difference >= CHANGE) + 1, difference


def far_from_white(frames):
    ever_white = np.zeros(frames.shape[1:3], bool)
    for frame in frames:
        ever_white |= frame.min(axis=2) > WHITE
    near = np.zeros_like(ever_white)
    for down in range(-FAR + 1, FAR):
        for right in range(-FAR + 1, FAR):
            if down ** 2 + right ** 2 < FAR ** 2:
                near |= np.roll(ever_white, (down, right), (0, 1))
    return ever_white, ~near


def likeness_when_moved(one, other, usable, down, right):
    """The second picture is moved. Only places that are usable in both are compared."""
    size = one.shape[0]
    y, x = np.nonzero(usable)
    inside = (y + down >= 0) & (y + down < size) & (x + right >= 0) & (x + right < size)
    y, x = y[inside], x[inside]
    both = usable[y + down, x + right]
    y, x = y[both], x[both]
    if len(y) < 200:
        return np.nan
    return np.corrcoef(one[y, x], other[y + down, x + right])[0, 1]


def main(arguments):
    if len(arguments) > 1 or "-h" in arguments or "--help" in arguments:
        sys.exit(print(__doc__))
    if arguments and not os.path.isfile(arguments[0]):
        sys.exit(f"There is no file {arguments[0]!r} here. Run the program with -h for help.")
    if not shutil.which("ffmpeg"):
        sys.exit("This program needs ffmpeg, a free program that decodes videos: "
                 "https://ffmpeg.org")
    frames = read_frames(arguments[0] if arguments else fetch(*DELOCK), 100)
    changes, difference = find_changes(frames)
    print(f"{len(frames):,} frames. The picture changes {len(changes)} times, first at frame "
          f"{changes[0]}")
    print(f"   the smallest of these changes is {difference[changes - 1].min():.1f} of 255 on "
          "average, and the "
          f"largest other step {difference[difference < CHANGE].max():.1f}")

    ever_white, usable = far_from_white(frames)
    print(f"{usable.sum():,} of 10,000 pixels lie at least {FAR} pixels from any that is ever "
          "white")
    half = len(frames) // 2
    first, second = frames[:half].mean(axis=0), frames[half:].mean(axis=0)
    kinds = {"brightness": (1 / 3, 1 / 3, 1 / 3), "blue against yellow": (-0.5, -0.5, 1),
             "red against green": (1, -1, 0)}
    moves = [(down, right) for down in range(-24, 25) for right in range(-24, 25)
             if max(abs(down), abs(right)) >= 6]
    print("\nthe average of the first half against that of the second:")
    for title, mix in kinds.items():
        one, other = first @ np.array(mix), second @ np.array(mix)
        moved = [likeness_when_moved(one, other, usable, down, right) for down, right in moves]
        print(f"   {title:20} likeness {likeness_when_moved(one, other, usable, 0, 0):.2f}. "
              f"CONTROL, slid out of place: {np.nanmax(moved):.2f} at most in "
              f"{np.isfinite(moved).sum():,} places")

    still = frames.mean(axis=0)
    low, high = np.percentile(still[~ever_white], (1, 99))
    picture = (np.clip((still - low) / (high - low), 0, 1) * 255).astype(np.uint8)
    picture[ever_white] = 128
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt",
                    "rgb24", "-s",
                    "100x100", "-i", "-", "-vf", "scale=600:600:flags=neighbor", "-frames:v", "1",
                    "delock-still.png"], input=picture.tobytes(), check=True)
    print("\nwrote delock-still.png. If the two halves agree much better in place than out of "
          "place, a"
          "\nstill picture lies under the grid. What it shows is unknown.")

if __name__ == "__main__":
    main(sys.argv[1:])
