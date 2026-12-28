"""Reads text that is hidden in the colours of a video. Written to be read.

    python3 read_text.py DIFF              downloads DIFF (1 MB) and writes out its text
    python3 read_text.py PORT              downloads PORT (64 MB) and writes out its words

    python3 read_text.py letters FILE      any video with one character in each frame: NEO, AZO, DIFF
    python3 read_text.py marks FILE [ROW]  any video with black and white frames: PORT, RUN, NODE.
                                           ROW is the row length of the picture, to name the places

Needs Python 3, numpy and ffmpeg.

ASSUMED: characters are stored by their usual numbers from 0 to 255 (65 is A, 97 is a, 32 is a space).
In DIFF, red holds the first half of the number and blue the second. In PORT, a grey frame begins a
character, and eight black or white frames are its eight binary digits. No word is given to the program.
"""
import os
import shutil
import socket
import subprocess
import sys
import urllib.parse
import urllib.request
import zlib

import numpy as np

if "-h" in sys.argv or "--help" in sys.argv:
    sys.exit(print(__doc__))

socket.setdefaulttimeout(120)      # a download that is silent for this many seconds is given up
if not shutil.which("ffmpeg"):
    sys.exit("This program needs ffmpeg, a free program that decodes videos: https://ffmpeg.org")

# The Internet Archive gives out single files from inside this large packed file.
PACKED = "https://archive.org/download/unfavorable-semicircle-archive/Unfavorable%20Semicircle%20Archive.rar/"
VIDEOS = {                         # name: (way of reading, file name, checksum CRC-32, row length)
    "DIFF": ("letters", "DIFF.webm", "f40293a0", 0),
    "PORT": ("marks", "PORT.mp4", "d1726836", 332),
}


def fetch(address, name):
    """Downloads one file. If that fails, the address is printed, so that the file can be saved by hand."""
    try:
        urllib.request.urlretrieve(address, name + ".part")
    except OSError as error:
        sys.exit(f"The download of {name} failed: {error}\nIts address is {address}\n"
                 f"Start the program again later, or save the file in this folder under the name {name}.")
    os.rename(name + ".part", name)


def download(file_name, checksum):
    if not os.path.exists(file_name):
        print("downloading", file_name, flush=True)
        path = "Unfavorable Semicircle Archive/Third YouTube/\u2650" + file_name
        fetch(PACKED + urllib.parse.quote(path, safe=""), file_name)
    with open(file_name, "rb") as file:
        if f"{zlib.crc32(file.read()):08x}" != checksum:
            sys.exit(f"{file_name} is not the file expected. Delete it and try again.")
    return file_name


def frame_colours(video, way):
    """Step 1. One colour for each frame, the average of its pixels. bt601 is the rule by which these videos
    store colour. It is named here because some of the files carry the wrong label."""
    only_the_start = ["-frames:v", "3000"] if way == "marks" else []
    raw = subprocess.run(
        ["ffmpeg", "-nostdin", "-v", "error", "-i", video, "-map", "0:v:0", "-fps_mode", "passthrough",
         *only_the_start, "-vf", "scale=1:1:flags=area:in_color_matrix=bt601",
         "-pix_fmt", "rgb24", "-f", "rawvideo", "-"], stdout=subprocess.PIPE, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, 3).astype(int)


def without_repeats(colours):
    """Step 2. If one frame in every six repeats the one before it, leave those frames out."""
    change = np.abs(np.diff(colours, axis=0)).max(axis=1)
    place = (np.arange(len(change)) + 1) % 6
    by_place = np.array([change[place == p].mean() for p in range(6)])
    still = int(by_place.argmin())
    if by_place[still] >= 0.1 * np.median(by_place):
        print(f"no repeats; {len(colours)} frames")
        return colours
    colours = colours[np.arange(len(colours)) % 6 != still]
    print(f"every sixth frame repeats, place {still}; {len(colours)} frames left")
    return colours


def read_letters(colours):
    """Step 3 for one character in each frame. A colour goes from 0 to 255 in 16 steps of 16, and each step is
    one half of a character's number. The second half is in blue, or in green if blue is unused."""
    second = 1 if colours[:, 2].mean() < 5 else 2
    half = np.clip(np.rint(colours / 16), 0, 15).astype(np.uint8)
    text = (half[:, 0] * 16 + half[:, second]).tobytes().decode("latin-1")
    readable = sum(c.isascii() and (c.isprintable() or c in "\r\n\t") for c in text)
    print(f"{readable} of {len(text)} characters are ordinary ones\n")
    print("".join(c if c.isprintable() or c in "\n\t" else "" for c in text))


def read_marks(colours, row):
    """Step 3 for black and white frames. Try every frame as the start of a word. A word needs at least four
    ordinary characters in a row."""
    kinds = ["1" if c.min() > 200 else "0" if c.max() < 55 else "grey" for c in colours]
    k = 0
    while k < len(kinds) - 9:
        word, j = "", k
        if k == 0 and "grey" not in kinds[:8]:             # RUN and NODE begin without the first grey frame
            word, j = chr(int("".join(kinds[:8]), 2)), 8
        while kinds[j] == "grey" and "grey" not in kinds[j + 1:j + 9] and j + 9 <= len(kinds):
            word += chr(int("".join(kinds[j + 1:j + 9]), 2))
            j += 9
        word = word.rstrip("\0")                           # black frames after the word read as character 0
        if len(word) >= 4 and word.isascii() and word.isprintable():
            where = f" = row {k // row + 1}, place {k % row + 1}" if row else ""
            print(f"frame {k + 1}{where}: {word}")
            k = j
        else:
            k += 1


if len(sys.argv) < 2:
    sys.exit(__doc__)
if sys.argv[1] in VIDEOS:
    way, file_name, checksum, row = VIDEOS[sys.argv[1]]
    video = download(file_name, checksum)
elif sys.argv[1] in ("letters", "marks") and len(sys.argv) > 2:
    way, video, row = sys.argv[1], sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 0
    if not os.path.isfile(video):
        sys.exit(f"There is no file {video!r} in this folder. Run the program with -h for help.")
else:
    sys.exit(__doc__)
colours = without_repeats(frame_colours(video, way))
if way == "letters":
    read_letters(colours)
else:
    read_marks(colours, row)
