"""Tests the stated size of a picture that is sent as one pixel in each frame. Written to be read.

    python3 picture_size.py PORT VIDEO                  one video
    python3 picture_size.py BROTHER VIDEO0 VIDEO1 ...   a series, in the order of the numbers
    python3 picture_size.py                             lists the names that it knows

WHAT IT SHOWS. The picture has exactly the size given below in SIZES: the number of its pixels is
that of the frames, once repeated frames are taken out, and a row has the stated length.

HOW. 1. Every frame becomes one color, the mean of all its points. 2. Some videos were made at
one number of pixels a second and saved at another. If 25 a second are saved as 30 frames a
second, one frame in six shows the pixel before it again. The program calculates which frames
these are. It tries every way in which the rhythm can begin, keeps the best, and takes them out.
3. A pixel resembles the one beneath it. The likeness (correlation) of the brightness of all
pixels with that of the pixels one row later is 1 if they are the same and 0 if unrelated. It is
calculated for the stated row, for rows one pixel shorter and longer, and for all other lengths.

GIVEN. The size and the speed. Both are tested: a wrong speed takes out frames that are not
repeats, and a wrong length gives a lower likeness. For BROTHER also that the first color of each
of videos 16 to 31 is one too many and is left out; its page gives the reason. In FOND the last frame of each video
begins one pixel more, which is left out too.

CONTROLS. The change of color at the frames taken out, beside that at all other frames. The
likeness with the frames in random order.

EXPECTED. "pixels" and "size" agree. At the frames taken out the color hardly changes. The
stated row is the best length but for whole multiples, and near 0 with the frames shuffled. RAPID
is an exception: 499 fits better than 500, because its background leans, and only the count
decides. RAPID and LOYAL have one frame more than pixels: the first is shown twice. JALVINSACH
consists of scattered dots with a repeating pattern, so that other lengths fit as well.
LOCK was made faster than it was saved, so that one pixel in about five never reached the video.
The place of each pixel is calculated by the same rule. Missing pixels become the average of the
two beside them.

WRITES NAME-picture.png, one point for each pixel, which copied_parts.py reads. It is written only if
the number of pixels is that of the size. Two may differ by one: LOCK, whose last pixel is not sent, and
GEN, which sends one pixel too many. It is left out of the picture.

Needs Python 3, numpy, Pillow and ffmpeg. The videos are fetched with get_files.py and files.tsv.
"""
import os
import shutil
import subprocess
import sys

import numpy as np
from PIL import Image

# name: (pixels in a row, rows, pixels a second when made, frames a second as saved)
SIZES = {
    "PORT": (332, 332, 25, 30),
    "RUN": (449, 449, 25, 30),
    "NODE": (699, 299, 25, 30),
    "CFO": (365, 271, 25, 30),
    "GEN": (240, 208, 25, 30),
    "REVI": (32, 32, 25, 30),
    "HARVEST": (700, 700, 14, 15),
    "BROTHER": (512, 512, 23, 30),
    "FOND": (200, 228, 4, 30),
    "GOLDEN": (769, 769, 30, 30),
    "BROAD": (1000, 1000, 30, 30),
    "JALVINSACH": (1000, 250, 30, 30),
    "LOYAL": (256, 256, 30, 30),
    "RAPID": (500, 500, 30, 30),
    "LOCK": (250, 250, 38, 30),
}


def read_colours(video):
    """One color for each frame: red, green and blue, from 0 to 255."""
    command = ["ffmpeg", "-nostdin", "-v", "fatal", "-i", video, "-map", "0:v:0",
               "-fps_mode", "passthrough", "-vf", "scale=1:1:flags=area",
               "-pix_fmt", "rgb24", "-f", "rawvideo", "-"]
    result = subprocess.run(command, stdout=subprocess.PIPE)
    if result.returncode or not result.stdout:
        sys.exit(f"ffmpeg could not read the pictures of {video!r}.")
    return np.frombuffer(result.stdout, np.uint8).reshape(-1, 3).astype(float)


def take_out_repeats(colours, made, saved):
    """Frame number f shows pixel number f * made / saved, without the fraction. A frame that
    shows the same pixel as the one before it is a repeat."""
    change = np.abs(np.diff(colours, axis=0)).mean(axis=1)       # from each frame to the next
    best = None
    for begin in range(saved):                                    # where the rhythm can begin
        pixel = (np.arange(len(colours)) * made + begin) // saved
        repeat = np.diff(pixel) == 0
        at_repeats = change[repeat].mean()
        if best is None or at_repeats < best[0]:
            best = at_repeats, begin, repeat
    at_repeats, begin, repeat = best
    print(f"   {repeat.sum():,} frames repeat the one before. There the color changes by "
          f"{at_repeats:.2f} levels")
    print(f"      CONTROL, at all other frames: by {change[~repeat].mean():.2f} levels")
    return colours[np.r_[True, ~repeat]]


def put_in_place(colours, made, saved):
    """If more pixels were made than saved, frame number f shows pixel f * made / saved + 0.35,
    without the fraction, and the pixels between are missing. They become the average of the two
    beside them. The 0.35 was measured on LOCK; lock_picture.py tests this rule."""
    pixel = (np.arange(len(colours)) * made / saved + 0.35).astype(int)
    print(f"   {len(colours):,} pixels sent of {pixel[-1] + 1:,}; {pixel[-1] + 1 - len(colours):,} "
          "are missing")
    every = np.arange(pixel[-1] + 1)
    return np.stack([np.interp(every, pixel, colours[:, k]) for k in range(3)], axis=1)


def write_picture(name, pixels, columns, rows):
    picture = np.zeros((rows * columns, 3), np.uint8)
    count = min(len(pixels), rows * columns)
    picture[:count] = np.round(pixels[:count])
    Image.fromarray(picture.reshape(rows, columns, 3)).save(f"{name}-picture.png")
    print(f"   wrote {name}-picture.png")


def likeness(bright, distance):
    """How much each pixel resembles the one so many pixels later."""
    return np.corrcoef(bright[:-distance], bright[distance:])[0, 1]


def all_distances(bright, longest):
    """The same for every distance from 0 to the longest, nearly exact, by the Fourier
    transform."""
    bright = bright - bright.mean()
    size = 2 ** int(np.ceil(np.log2(2 * len(bright))))
    products = np.fft.irfft(np.abs(np.fft.rfft(bright, size)) ** 2, size)[:longest + 1]
    pairs = len(bright) - np.arange(longest + 1)
    return products / pairs / bright.var()


def main(name, videos):
    columns, rows, made, saved = SIZES[name]
    print(f"{name}, {len(videos)} video{'s' if len(videos) > 1 else ''}")
    parts = []
    for number, video in enumerate(videos):
        colours = read_colours(video)
        print(f"   {os.path.basename(video)}: {len(colours):,} frames")
        if made > saved:
            colours = put_in_place(colours, made, saved)
        elif made < saved:
            colours = take_out_repeats(colours, made, saved)
        elif name in ("RAPID", "LOYAL") and np.abs(colours[1] - colours[0]).max() <= 1:
            print("   the first frame is shown twice and is counted once")
            colours = colours[1:]
        if name == "BROTHER" and number >= 16:
            colours = colours[1:]
        if name == "FOND":
            colours = colours[:-1]
        parts.append(colours)
    pixels = np.concatenate(parts)
    size = columns * rows
    print(f"   pixels {len(pixels):,}; size {columns:,} x {rows:,} = {size:,}; "
          f"difference {len(pixels) - size:+,}")

    bright = pixels.mean(axis=1)
    print(f"   likeness with the pixel below, at {columns:,} to a row: "
          f"{likeness(bright, columns):.2f}")
    print(f"      one pixel shorter {likeness(bright, columns - 1):.2f}, one longer "
          f"{likeness(bright, columns + 1):.2f}")
    longest = min(3 * columns, len(bright) // 2)
    others = all_distances(bright, longest)
    lengths = np.arange(longest + 1)
    # Left out: very short distances, where neighbours in a row are compared, and whole rows
    far = (lengths > 20) & (np.abs(lengths / columns - np.round(lengths / columns)) * columns > 5)
    print(f"      best of the {far.sum():,} other lengths from 21 to {longest:,}: "
          f"{others[far].max():.2f}, at {lengths[far][others[far].argmax()]:,}")
    shuffled = np.random.default_rng(1).permutation(bright)
    print(f"      CONTROL, the pixels in random order: {likeness(shuffled, columns):+.2f}")
    if len(pixels) - size not in (0, {"LOCK": -1, "GEN": 1}.get(name)):
        sys.exit(f"   NOT {columns:,} x {rows:,}: the number of pixels differs. No picture was written, and a "
                 f"{name}-picture.png\n   that is in the folder already was left as it is. Is this the video "
                 f"of {name}?")
    write_picture(name, pixels, columns, rows)


if __name__ == "__main__":
    if len(sys.argv) < 3 or sys.argv[1] not in SIZES:
        sys.exit(__doc__ + "\nNames: " + ", ".join(SIZES))
    if not shutil.which("ffmpeg"):
        sys.exit("This program needs ffmpeg, a free program that decodes videos: "
                 "https://ffmpeg.org")
    for file_name in sys.argv[2:]:
        if not os.path.isfile(file_name):
            sys.exit(f"There is no file {file_name!r} in this folder.")
    main(sys.argv[1], sys.argv[2:])
