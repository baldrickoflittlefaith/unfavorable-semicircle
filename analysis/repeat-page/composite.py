"""Turns a video of plain colours into the picture that it holds. Written to be read.

    python3 composite.py LOCK            downloads LOCK (43 MB) and draws it
    python3 composite.py                 the same for LOCK, PORT and BRILL 49999 (129 MB)
    python3 composite.py FILE            the same for any video file of the kind

Needs Python 3, numpy and ffmpeg. Writes one picture (PNG) for each video into the current folder.

ASSUMED: each frame of the video is one pixel, the pixels are in reading order, and a pixel resembles
the one above it. NOT assumed: the length of a row, and whether frames are repeated. Both are measured.

LIMITS: the length printed is the one of the highest peak. For GOLDEN this is about two rows (1540 for 769), and for
RAPID one frame less than a row (499 for 500), because these pictures resemble themselves more there.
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
VIDEOS = {                         # name: (path inside, checksum CRC-32 stated by the packed file, size)
    "LOCK": ("First Youtube/\u2650LOCK.mkv", "8272544b", "43 MB"),
    "PORT": ("Third YouTube/\u2650PORT.mp4", "d1726836", "64 MB"),
    "BRILL 49999": ("Second YouTube/\u2650BRILL 49999.mp4", "a43dd9b9", "22 MB"),
}
ENLARGE = 3                        # each pixel is drawn as 3 x 3, so that the picture is easy to see


def fetch(address, name):
    """Downloads one file. If that fails, the address is printed, so that the file can be saved by hand."""
    try:
        urllib.request.urlretrieve(address, name + ".part")
    except OSError as error:
        sys.exit(f"The download of {name} failed: {error}\nIts address is {address}\n"
                 f"Start the program again later, or save the file in this folder under the name {name}.")
    os.rename(name + ".part", name)


def download(name):
    path, checksum, size = VIDEOS[name]
    file_name = name + os.path.splitext(path)[1]
    if not os.path.exists(file_name):
        print(f"downloading {file_name}, {size}", flush=True)
        address = PACKED + urllib.parse.quote("Unfavorable Semicircle Archive/" + path, safe="")
        fetch(address, file_name)
    with open(file_name, "rb") as file:
        if f"{zlib.crc32(file.read()):08x}" != checksum:
            sys.exit(f"{file_name} is not the file expected. Delete it and try again.")
    return file_name


def frame_colours(video):
    """Step 1. One colour for each frame: the middle value (median) of its pixels. A small dot, as in LOCK,
    does not change the median. Returns the colours and the number of frames a second."""
    answer = subprocess.run(
        ["ffprobe", "-v", "error", "-select_streams", "v:0", "-of", "csv=p=0",
         "-show_entries", "stream=width,height,r_frame_rate", video],
        stdout=subprocess.PIPE, check=True, text=True).stdout
    width, height, rate = answer.strip().strip(",").split(",")
    pixels = int(width) * int(height)
    ffmpeg = subprocess.Popen(
        ["ffmpeg", "-nostdin", "-v", "error", "-i", video, "-map", "0:v:0", "-fps_mode", "passthrough",
         "-pix_fmt", "rgb24", "-f", "rawvideo", "-"], stdout=subprocess.PIPE)
    colours = []
    while block := ffmpeg.stdout.read(pixels * 3 * 500):               # 500 frames at a time
        frames = np.frombuffer(block, np.uint8).reshape(-1, pixels, 3)
        colours.append(np.median(frames, axis=1))
    above, below = rate.split("/")
    return np.concatenate(colours), int(above) / int(below)


def without_repeats(colours):
    """Step 2. A video made at 25 frames a second and saved at 30 shows every fifth frame twice. Look for
    any such rhythm: a place in every k frames where the colour stays the same, although it changes at the
    other places."""
    change = np.abs(np.diff(colours, axis=0)).mean(axis=1)
    best_ratio, best_k, best_place = 1.0, 0, 0
    for k in range(2, 31):
        by_place = np.array([change[place::k].mean() for place in range(k)])
        ratio = by_place.min() / np.median(by_place) if np.median(by_place) > 0 else 1
        if ratio + 0.02 < best_ratio * 0.8:
            best_ratio, best_k, best_place = ratio, k, (int(by_place.argmin()) + 1) % k
    if best_ratio > 0.2:
        print("   no repeated frames")
        return colours
    print(f"   one frame in {best_k} repeats the frame before it (number {best_place} of every {best_k}, from 0)")
    print(f"   there the colour changes {best_ratio:.3f} times as much as elsewhere")
    return colours[np.arange(len(colours)) % best_k != best_place]


def row_length(colours):
    """Step 3. Compare the brightness of every pixel with that of the pixel n later, for every n.
    A likeness of 1 is identical and 0 is unrelated. One row later is the pixel below, which is similar,
    so there the likeness rises to a peak. Two rows later there is another peak, and so on."""
    bright = colours.mean(axis=1) - colours.mean()
    count = len(bright)
    # The sums of products for every n at once, by the Fourier transform
    size = 2 ** int(np.ceil(np.log2(2 * count)))
    like = np.fft.irfft(np.abs(np.fft.rfft(bright, size)) ** 2, size)[:count // 4]
    # Divide by the strength of the two stretches compared, which brings the likeness between -1 and 1
    strength = np.cumsum(bright * bright)
    n = np.arange(1, len(like))
    like[1:] /= np.sqrt(strength[count - 1 - n] * (strength[-1] - strength[n - 1]))
    like[0] = 1
    # The peak that stands highest above the 50 lengths around it
    around = np.array([np.median(like[max(1, i - 25):i + 26]) for i in range(len(like))])
    lengths = np.arange(30, len(like) - 1)
    row = int(lengths[np.argmax((like - around)[lengths])])
    print(f"   row length {row}: likeness {like[row]:.2f}")
    print(f"      ten frames shorter or longer: {like[row - 10]:.2f} and {like[row + 10]:.2f}")
    print(f"      middle of all lengths from 30 to {len(like)}: {np.median(like[30:]):.2f}")
    # A row need not be a whole number of frames. Take the fraction whose multiples 1 to 5 fit best
    tries = np.arange(row - 1, row + 1, 0.01)
    rows_later = np.arange(1, 6)
    rows_later = rows_later[rows_later * (row + 1) < len(like)]
    heights = np.interp(np.outer(tries, rows_later), np.arange(len(like)), like)
    return float(tries[np.argmax(heights.sum(axis=1))])


def say_size(count, row, rate):
    rows = count / row
    print(f"   {count} pixels / {row:.2f} = {rows:.2f} rows")
    if abs(row - round(row)) < 0.02 and abs(rows - round(rows)) < 0.02:
        print(f"   the picture is {round(row)} x {round(rows)}")
        return
    side = round(rows)
    print("   a row is not a whole number of frames: pixels were skipped when the video was saved")
    if side ** 2 < count:
        print(f"   it is not square: {side} x {side} has fewer pixels than the video has frames")
    else:
        print(f"   IF the picture is square it is {side} x {side}, "
              f"and was played at {side * rate / row:.2f} pixels a second")
    print(f"   IF it was played at 38 pixels a second, a row has {row * 38 / rate:.1f} pixels")


def write_picture(colours, row, name):
    """Step 4. Lay the colours in rows. Row r begins at pixel r x row length, rounded."""
    height, width = int(np.ceil(len(colours) / row)), int(round(row))
    starts = np.round(np.arange(height) * row).astype(int)
    places = starts[:, None] + np.arange(width)
    padded = np.vstack([colours, np.zeros((height * width, 3))])       # black after the last frame
    subprocess.run(
        ["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
         "-s", f"{width}x{height}", "-i", "-", "-frames:v", "1",
         "-vf", f"scale=iw*{ENLARGE}:ih*{ENLARGE}:flags=neighbor", "file:" + name],
        input=padded[places].astype(np.uint8).tobytes(), check=True)
    print("   wrote", name, flush=True)


for wanted in sys.argv[1:] or VIDEOS:
    if wanted not in VIDEOS and not os.path.isfile(wanted):
        sys.exit(f"There is no file {wanted!r} in this folder. The names LOCK, PORT and BRILL 49999 are downloaded.")
    video = download(wanted) if wanted in VIDEOS else wanted
    print(os.path.basename(video), flush=True)
    colours, rate = frame_colours(video)
    print(f"   {len(colours)} frames, {rate:g} a second")
    colours = without_repeats(colours)
    row = row_length(colours)
    say_size(len(colours), row, rate)
    write_picture(colours, row, os.path.splitext(os.path.basename(video))[0] + ".png")
