"""Shows that the two halves of SQEN's picture are exchanged. Written to be read.

    python3 sqen_halves.py SQEN.mp4
    python3 sqen_halves.py RESQEN-GG5xjCIIaEE.webm       the video posted later, for comparison

HOW. SQEN is one still picture. In a picture, neighbouring rows of points are alike. The program
takes one frame and compares each row with the next. If the upper and lower half were exchanged,
the two rows that meet in the middle are unlike, more so than any others.
The likeness (correlation) is 1 for equal rows and 0 for unrelated ones.

CONTROL. The likeness of all other neighbouring rows.

WRITES halves.pgm, the picture with its halves exchanged once more, which most viewers open.

EXPECTED. In SQEN the rows across the middle have a likeness of -0.12, and all others at least 0.57.
In RESQEN nothing breaks in the middle (0.80). tomasfra saw this by eye on 4 May 2016.
Needs Python 3, numpy and ffmpeg.
"""
import os
import shutil
import subprocess
import sys

import numpy as np

SECOND = 10                                      # the frame that is read


def read_frame(video):
    size = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                           "stream=width,height", "-of", "csv=p=0", video],
                          stdout=subprocess.PIPE, text=True).stdout
    width, height = (int(number) for number in size.strip().split(",")[:2])
    raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", str(SECOND), "-i", video,
                          "-frames:v", "1", "-pix_fmt", "gray", "-f", "rawvideo", "-"],
                         stdout=subprocess.PIPE).stdout
    if len(raw) != width * height:
        sys.exit(f"ffmpeg could not read a frame of {video!r}.")
    return np.frombuffer(raw, np.uint8).reshape(height, width).astype(float)


def likeness(row, other):
    if not row.std() or not other.std():
        return np.nan                            # a row of one shade resembles nothing
    return np.corrcoef(row, other)[0, 1]


def main(video):
    picture = read_frame(video)
    rows = len(picture)
    all_pairs = np.array([likeness(picture[k], picture[k + 1]) for k in range(rows - 1)])
    middle = rows // 2 - 1
    others = np.delete(all_pairs, middle)
    print(f"{os.path.basename(video)}: {rows} rows")
    print(f"   rows {middle + 1} and {middle + 2}, across the middle: {all_pairs[middle]:.2f}")
    print(f"   the lowest row and the highest: {likeness(picture[-1], picture[0]):.2f}")
    print(f"   CONTROL, all other neighbouring rows: {np.nanmedian(others):.2f} in the middle case, "
          f"{np.nanmin(others):.2f} at least")
    exchanged = np.concatenate([picture[rows // 2:], picture[:rows // 2]]).astype(np.uint8)
    with open("halves.pgm", "wb") as file:
        file.write(b"P5 %d %d 255\n" % (exchanged.shape[1], rows) + exchanged.tobytes())
    print("   wrote halves.pgm, with the halves exchanged")


if __name__ == "__main__":
    if len(sys.argv) != 2 or not os.path.isfile(sys.argv[1]):
        sys.exit(__doc__)
    if not shutil.which("ffmpeg"):
        sys.exit("This program needs ffmpeg, a free program that decodes videos: "
                 "https://ffmpeg.org")
    main(sys.argv[1])
