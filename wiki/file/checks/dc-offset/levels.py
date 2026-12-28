"""Measures how far a soundtrack lies from the middle line. Written to be read.

    python3 levels.py VIDEO [VIDEO ...]

WHAT IT SHOWS. The waves of some videos lie above or below the middle instead of on it.

HOW. Each channel is measured by itself, over the tenths of a second that hold sound (highest value
above 0.001). The scale runs from -1 to 1, with the middle at 0. Printed are the average, the
resting level, which is the height within 0.01 at which the wave is found most often, the share of
the time spent there, and the share of the time above the middle.

GIVEN. Nothing but the files.

CONTROL. A normal sound: the voice in the video 100453 of the original series, or any other
recording. Its average and its resting level lie at 0.

EXPECTED. The figures in the tables of the page. A text opened as sound rests at the height of its
most frequent character, (number - 128) / 128: a space, number 32, at -0.75.

WHAT IT DOES NOT SHOW. The cause. An overloaded sound and a computer file opened as sound can rest
at the same level.

Needs Python 3, numpy and ffmpeg, and video_steps.py in the same folder.
"""
import os
import subprocess
import sys

import numpy as np

from video_steps import check_files

RATE = 44100                                       # heights a second
TENTH = RATE // 10
EDGES = np.linspace(-2.0005, 2.0005, 4002)         # classes of 0.001, with 0 in the middle of one


def pieces(video):
    """The sound of all channels, 40 seconds at a time, to spare the memory."""
    command = ["ffmpeg", "-nostdin", "-v", "fatal", "-i", video, "-map", "0:a:0", "-ar", str(RATE),
               "-f", "f32le", "-"]
    channels = int(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries",
                                   "stream=channels", "-of", "csv=p=0", video], capture_output=True,
                                  text=True).stdout.strip().strip(",") or 0)
    if channels not in (1, 2):
        sys.exit(f"{video!r} has no sound with one or two channels.")
    with subprocess.Popen(command, stdout=subprocess.PIPE) as process:
        while data := process.stdout.read(4 * channels * RATE * 40):
            whole = len(data) // (4 * channels) // TENTH * TENTH
            if whole:
                yield np.frombuffer(data, "<f4", whole * channels).reshape(-1, TENTH, channels)


def measure(video):
    count, total, number, above = {}, {}, {}, {}
    for piece in pieces(video):
        for side in range(piece.shape[2]):
            tenths = piece[:, :, side]
            tenths = tenths[np.abs(tenths).max(axis=1) > 0.001]
            classes = np.histogram(tenths.clip(-2, 2), EDGES)[0]
            count[side] = count.get(side, 0) + classes
            total[side] = total.get(side, 0) + tenths.sum(dtype=float)
            number[side] = number.get(side, 0) + tenths.size
            above[side] = above.get(side, 0) + (tenths > 0).sum()
    print(os.path.basename(video))
    for side in count:
        if not number[side]:
            continue
        near = np.convolve(count[side], np.ones(21), "same")          # within 0.01 of each height
        rest = near.argmax()
        name = "one channel" if len(count) == 1 else ("left", "right")[side]
        print(f"   {name:11} average {total[side] / number[side]:+.3f}, resting level "
              f"{(rest - 2000) / 1000:+.3f} for {near[rest] / number[side]:.0%} of the time, above the "
              f"middle {above[side] / number[side]:.1%}")


if __name__ == "__main__":
    check_files(sys.argv[1:], __doc__)
    for file_name in sys.argv[1:]:
        measure(file_name)
