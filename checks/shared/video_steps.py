"""Steps that several check programs share: reading the pictures and the sound of a video.
This file does nothing by itself. It must lie in the same folder as the program that names it.

    check_files(names, help_text)   ends with a clear message if a file or ffmpeg is missing
    colours(video, count)           one color for each frame: the mean of all its points
    pictures(video, side)           the frames one after the other, each made side x side points
    stored_colours(video, count)    the same as three stored numbers, without any conversion
    sound(video, rate, side)        the wave of the sound, from -1 to 1
    as_stored(picture)              a picture in the stored numbers; as_seen() is the way back
    likeness(one, other)            1 if two rows of numbers rise and fall together, 0 if unrelated
    laid_out(pixels, columns)       a row of pixels as a picture, without an unfinished last row
    beneath(bright, distance)       the likeness of each pixel with the one so many pixels later

Needs Python 3, numpy and ffmpeg.

A web page may put an invisible sign, U+FE0E, behind the sign \u2650 of a file name, so that it is
drawn as a letter. No file has it in its name, so it is taken out of what was typed.
"""
import os
import shutil
import subprocess
import sys

import numpy as np

sys.argv[1:] = [word.replace("\ufe0e", "") for word in sys.argv[1:]]


def check_files(names, help_text="", least=1):
    """Ends the program if there are too few file names, or if a file or ffmpeg is missing."""
    if len(names) < least:
        sys.exit(help_text)
    for name in names:
        if not os.path.isfile(name):
            sys.exit(f"There is no file {name!r} in this folder. The videos are fetched with "
                     "get_files.py; their names must stay as they are.")
    if not shutil.which("ffmpeg"):
        sys.exit("This program needs ffmpeg, a free program that decodes videos: "
                 "https://ffmpeg.org")


def decode(video, *options, start=0.0):
    """Everything that ffmpeg gives for these options, from `start` seconds on, as bytes."""
    begin = ["-ss", str(start)] if start else []
    result = subprocess.run(["ffmpeg", "-nostdin", "-v", "fatal", *begin, "-i", video, *options,
                             "-"], stdout=subprocess.PIPE)
    if result.returncode or not result.stdout:
        sys.exit(f"ffmpeg could not read {video!r}.")
    return result.stdout


def colours(video, count=None):
    """One color for each frame, in the order of the video: red, green and blue, 0 to 255.
    With count, only so many frames from the beginning."""
    first = ["-frames:v", str(count)] if count else []
    data = decode(video, "-map", "0:v:0", "-fps_mode", "passthrough",
                  "-vf", "scale=1:1:flags=area", *first, "-pix_fmt", "rgb24", "-f", "rawvideo")
    return np.frombuffer(data, np.uint8).reshape(-1, 3).astype(float)


def pictures(video, width, height=None, first=0, count=None, filters="", grey=False):
    """The frames one by one, so that a long video does not fill the memory. Each is an array of
    height x width points, with red, green and blue or, if gray, with the brightness alone.
    `first` frames are passed over. `filters` are applied by ffmpeg before the change of size."""
    height = height or width
    colours_a_point = 1 if grey else 3
    chain = [f"trim=start_frame={first}"] if first else []
    chain += [filters] if filters else []
    chain.append(f"scale={width}:{height}:flags=area")
    command = ["ffmpeg", "-nostdin", "-v", "fatal", "-i", video, "-map", "0:v:0",
               "-fps_mode", "passthrough", "-vf", ",".join(chain)]
    command += ["-frames:v", str(count)] if count else []
    command += ["-pix_fmt", "gray" if grey else "rgb24", "-f", "rawvideo", "-"]
    size = width * height * colours_a_point
    shape = (height, width) if grey else (height, width, 3)
    seen = 0
    with subprocess.Popen(command, stdout=subprocess.PIPE) as process:
        while len(data := process.stdout.read(size)) == size:
            seen += 1
            yield np.frombuffer(data, np.uint8).reshape(shape)
    if not seen:
        sys.exit(f"ffmpeg could not read the pictures of {video!r}.")


def stored_colours(video, count=None, side=50):
    """One color for each frame as the video stores it: brightness (Y) and two numbers for the
    color (U and V). Each is the middle value (median) of the frame, which a few dots cannot
    move. `side` is the size of the video in points."""
    whole, half = side * side, ((side + 1) // 2) ** 2
    command = ["ffmpeg", "-nostdin", "-v", "fatal", "-i", video, "-map", "0:v:0",
               "-fps_mode", "passthrough"]
    command += ["-frames:v", str(count)] if count else []
    command += ["-pix_fmt", "yuv420p", "-f", "rawvideo", "-"]
    size, at_once, found = whole + 2 * half, 2000, []
    with subprocess.Popen(command, stdout=subprocess.PIPE) as process:
        while data := process.stdout.read(size * at_once):
            frames = np.frombuffer(data[:len(data) // size * size], np.uint8).reshape(-1, size)
            parts = (frames[:, :whole], frames[:, whole:whole + half], frames[:, whole + half:])
            found.append(np.stack([np.partition(part, part.shape[1] // 2, axis=1)
                                   [:, part.shape[1] // 2] for part in parts], axis=1))
    if not found:
        sys.exit(f"ffmpeg could not read the pictures of {video!r}.")
    return np.concatenate(found).astype(float)


def as_stored(picture):
    """Red, green and blue of a picture in the same three numbers, with their fractions."""
    red, green, blue = (picture[..., k].astype(float) for k in range(3))
    bright = 0.299 * red + 0.587 * green + 0.114 * blue
    return np.stack([16 + bright * 219 / 255, 128 + (blue - bright) / 1.772 * 224 / 255,
                     128 + (red - bright) / 1.402 * 224 / 255], axis=-1)


def as_seen(stored):
    """The way back: the whole red, green and blue that a screen shows for stored numbers."""
    bright, u, v = ((stored[..., k] - low) * 255 / span
                    for k, low, span in ((0, 16, 219), (1, 128, 224), (2, 128, 224)))
    red, blue = bright + 1.402 * v, bright + 1.772 * u
    green = (bright - 0.299 * red - 0.114 * blue) / 0.587
    return np.clip(np.round(np.stack([red, green, blue], axis=-1)), 0, 255)


def sound(video, rate=48000, side=None, start=0.0, seconds=None):
    """The wave, `rate` heights a second. side: 0 left, 1 right, None both added and halved."""
    options = [] if side is None else ["-af", f"pan=mono|c0=c{side}"]
    options += ["-t", str(seconds)] if seconds else []
    data = decode(video, "-map", "0:a:0", *options, "-ac", "1", "-ar", str(rate), "-f", "f32le",
                  start=start)
    return np.frombuffer(data, "<f4").astype(float)


def likeness(one, other):
    """The correlation of two rows of numbers of the same length."""
    return float(np.corrcoef(np.ravel(one), np.ravel(other))[0, 1])


def beneath(bright, distance):
    """The likeness of each pixel with the one that comes so many pixels later."""
    return likeness(bright[:-distance], bright[distance:])


def laid_out(pixels, columns):
    """A row of pixels as a picture with so many columns."""
    rows = len(pixels) // columns
    return pixels[:rows * columns].reshape(rows, columns, *pixels.shape[1:])
