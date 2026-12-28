"""Draws what a video holds below black and above white. Written to be read.

    python3 outside_range.py VIDEO [VIDEO ...]

BACKGROUND. A video stores brightness from 16, black, to 235, white. A darker or brighter value can
be stored, and a player shows it as plain black or white. A picture could be hidden in this way.

HOW. The stored brightness of up to 2,000 frames, spread evenly over the video, is read without the
usual conversion. For each point of the frame the mean amount below 16 and the mean amount above
235 is taken, and both are drawn, stretched to full contrast. A picture hidden in the frames would
appear there.

GIVEN. Nothing but the files.

CONTROL. A cross drawn 2 levels under black, in a quarter of a set of black frames whose other
values vary by one level, goes through the same steps. It is written to CONTROL-outside.png and
must be visible.

EXPECTED. Some videos hold values outside the range, and the drawings show no writing and no object
that the video does not also show in the ordinary way: only edges of its own shapes, its lines,
grain and squares from the compression.

WHAT IT DOES NOT SHOW. A picture that is sent one point in each frame, or one hidden in a few
frames of a long video. The drawings are judged by eye.

WRITES NAME-outside.png for each video: left what is below black, right what is above white. Needs
Python 3, numpy, Pillow and ffmpeg, and video_steps.py in the same folder.
"""
import json
import os
import subprocess
import sys

import numpy as np
from PIL import Image

from video_steps import check_files

BLACK, WHITE, MOST = 16, 235, 2000


def about(video):
    result = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_packets",
                             "-show_entries", "stream=width,height,nb_read_packets", "-of", "json",
                             video], capture_output=True, text=True)
    stream = json.loads(result.stdout)["streams"][0]
    return stream["width"], stream["height"], int(stream["nb_read_packets"])


def frames(video, width, height, every):
    """The stored brightness of every so many frames."""
    command = ["ffmpeg", "-nostdin", "-v", "fatal", "-i", video, "-map", "0:v:0", "-fps_mode",
               "passthrough", "-vf", f"select=not(mod(n\\,{every}))", "-pix_fmt", "yuv420p", "-f",
               "rawvideo", "-"]
    size = width * height + 2 * ((width + 1) // 2) * ((height + 1) // 2)
    with subprocess.Popen(command, stdout=subprocess.PIPE) as process:
        while len(data := process.stdout.read(size)) == size:
            yield np.frombuffer(data, np.uint8)[:width * height].reshape(height, width).astype(int)


def draw(name, pictures):
    below = above = 0
    share = np.zeros(2)
    count = 0
    for bright in pictures:
        below = below + np.maximum(BLACK - bright, 0)
        above = above + np.maximum(bright - WHITE, 0)
        share += (bright < BLACK).mean(), (bright > WHITE).mean()
        count += 1
    if not count:
        sys.exit(f"ffmpeg could not read the pictures of {name}.")
    stretched = [amount * 255 // max(amount.max(), 1) for amount in (below, above)]
    gap = np.full((len(below), 2), 128)
    sheet = np.hstack([stretched[0], gap, stretched[1]]).astype(np.uint8)
    times = max(1, 400 // len(below))
    Image.fromarray(sheet).resize((sheet.shape[1] * times, sheet.shape[0] * times), 0).save(
        f"{name}-outside.png")
    print(f"{name}: {count:,} frames; {share[0] / count:.2%} of the points below black, "
          f"{share[1] / count:.2%} above white")


def planted():
    """Black frames, one in four with a cross 2 levels under black."""
    chance = np.random.default_rng(1)
    cross = np.eye(50, dtype=int) | np.eye(50, dtype=int)[::-1]
    for number in range(400):
        yield BLACK + chance.integers(0, 2, (50, 50)) - (2 * cross if number % 4 == 0 else 0)


if __name__ == "__main__":
    check_files(sys.argv[1:], __doc__)
    draw("CONTROL", planted())
    for file_name in sys.argv[1:]:
        across, down, number_of_frames = about(file_name)
        step = max(1, -(-number_of_frames // MOST))
        title = os.path.splitext(os.path.basename(file_name))[0].lstrip("\u2650")
        draw(title, frames(file_name, across, down, step))
