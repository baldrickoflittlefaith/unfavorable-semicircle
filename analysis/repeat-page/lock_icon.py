"""Draws the nine sizes of one computer icon that are held in the sound of the video LOCK. Written to be read.

    python3 lock_icon.py              downloads LOCK (43 MB), unless LOCK.mkv is in the folder already
    python3 lock_icon.py FILE         the same with another copy of LOCK

Needs Python 3, numpy and ffmpeg. Writes lock-icon-256.png down to lock-icon-16.png in the current folder.

The idea: a Windows icon file holds one picture in several sizes, four bytes (numbers from 0 to 255) for a
pixel: blue, green, red and see-through. LOCK's sound plays the program of a game, which holds this icon,
backwards from its end; about a fifth of it is heard. So the height of the wave gives the colours back.

ASSUMED: 32 sound samples to a byte (measured from the sound, see the wiki's page on LOCK), the usual layout
of an icon file, and the start of the largest picture at 1.218 s, which was found with the help of the real
icon. Step 6 measures two of the assumed things from the sound: the 256 pixels to a row, and which of the
four bytes is the see-through one.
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

PACKED = "https://archive.org/download/unfavorable-semicircle-archive/Unfavorable%20Semicircle%20Archive.rar/"
PATH = "Unfavorable Semicircle Archive/First Youtube/\u2650LOCK.mkv"
CHECKSUM = "8272544b"              # CRC-32, as the archive's packed file states it
RATE = 48000                       # sound samples a second
BYTE = 32                          # sound samples to one byte
START = 58480                      # the first sample of the largest picture: 1.218 s
SIZES = (256, 192, 128, 96, 64, 48, 32, 24, 16)


def fetch(address, name):
    """Downloads one file. If that fails, the address is printed, so that the file can be saved by hand."""
    try:
        urllib.request.urlretrieve(address, name + ".part")
    except OSError as error:
        sys.exit(f"The download of {name} failed: {error}\nIts address is {address}\n"
                 f"Start the program again later, or save the file in this folder under the name {name}.")
    os.rename(name + ".part", name)


def download():
    if not os.path.exists("LOCK.mkv"):
        print("downloading LOCK.mkv, 43 MB", flush=True)
        fetch(PACKED + urllib.parse.quote(PATH, safe=""), "LOCK.mkv")
    with open("LOCK.mkv", "rb") as file:
        if f"{zlib.crc32(file.read()):08x}" != CHECKSUM:
            sys.exit("LOCK.mkv is not the file expected. Delete it and try again.")
    return "LOCK.mkv"


def read_colours(sound, place, n):
    """Steps 2 to 4 for one picture of n x n pixels that begins at sample `place`."""
    # 2. One average for each byte. Read backwards, the bytes of a pixel are see-through, red, green, blue
    values = sound[place:place + n * n * 4 * BYTE].reshape(n, n, 4, BYTE).mean(axis=3)
    # 3. A sound cannot hold a constant level, so its zero line drifts. The see-through byte is 255 nearly
    #    everywhere in an icon, so each colour is measured from the see-through byte of its own pixel
    colours = values[..., 1:] - values[..., :1]
    # 4. Icon files store rows from the bottom up. Read backwards, the rows come from the top down, but each
    #    runs from right to left, so it is turned round
    return colours[:, ::-1]


def resemblance_to_row_above(colours):
    """1 is identical, 0 unrelated."""
    return np.corrcoef(colours[1:].ravel(), colours[:-1].ravel())[0, 1]


def write_picture(colours, n):
    low, high = np.percentile(colours, (4, 96))            # one scale of brightness for the whole picture
    picture = (np.clip((colours - low) / (high - low), 0, 1) * 255).astype(np.uint8)
    subprocess.run(
        ["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
         "-s", f"{n}x{n}", "-i", "-", "-frames:v", "1", f"lock-icon-{n}.png"],
        input=picture.tobytes(), check=True)


# 1. The first 372 seconds of the left channel
video = sys.argv[1] if len(sys.argv) > 1 else download()
if not os.path.isfile(video):
    sys.exit(f"There is no file {video!r} in this folder. Run the program with -h for help.")
raw = subprocess.run(
    ["ffmpeg", "-nostdin", "-v", "error", "-i", video, "-t", "372", "-map", "0:a:0",
     "-af", "pan=mono|c0=c0", "-ar", str(RATE), "-f", "f32le", "-"], stdout=subprocess.PIPE, check=True).stdout
sound = np.frombuffer(raw, "<f4").astype(float)

place = START
for i, n in enumerate(SIZES):
    colours = read_colours(sound, place, n)
    write_picture(colours, n)
    end = place + n * n * 4 * BYTE
    print(f"{n:3} pixels: {place / RATE:7.2f} to {end / RATE:7.2f} s   "
          f"each pixel resembles the one above it at {resemblance_to_row_above(colours):.2f}")
    # 5. Between two pictures lie a header of 40 bytes and the mask of the next picture: one bit for each
    #    pixel, in rows filled up to a multiple of 4 bytes
    if i + 1 < len(SIZES):
        following = SIZES[i + 1]
        mask = following * -(-following // 32) * 4
        place = end + (40 + mask) * BYTE

# 6. Two tests that do not use the icon, on the minute from 0:35 to 1:35, inside the largest picture
pixel = 4 * BYTE
values = sound[START:][:256 * 256 * pixel].reshape(-1, 4, BYTE).mean(axis=2)
values = values[int(34 * RATE / pixel):int(94 * RATE / pixel)]
shares = [f"{np.mean(values.argmax(axis=1) == k):.0%}" for k in range(4)]
print("\nshare of the pixels in which each of the four bytes is the highest")
print("   (the see-through one is 255, so it should win):", *shares)
see_through = values[:, 0] - values.mean(axis=1)
likeness = {n: np.corrcoef(see_through[n:], see_through[:-n])[0, 1] for n in range(60, 400)}
best = max(likeness, key=likeness.get)
rival = max(v for n, v in likeness.items() if abs(n - best) > 10)
print("row length from 60 to 399 at which the pixels most resemble those one row on:")
print(f"   {best}, at {likeness[best]:.2f}; best more than ten away {rival:.2f}")
