"""Shows how long the sound of a video lasts, beside its picture. Written to be read.

    python3 sound_length.py RAPID.webm
    python3 sound_length.py GEN.mp4

HOW. The sound is cut into seconds, and the loudness of each is measured in decibels below the
loudest that a file can hold. Digital silence, where every value is zero, has no loudness and is
written "none". The program prints when the loudness changes by more than 20 decibels and stays so
for five seconds. The length of the picture is the time at which its last frame is shown.

GIVEN. Nothing but the video.

CONTROL. The length of the picture in the same file.

EXPECTED. RAPID: loud to 0:52, then silent for more than two hours, while the picture goes on.
GEN: the sound lasts 291 seconds longer than the picture, and its last 94 seconds are very faint but
not silent. Needs Python 3, numpy and ffmpeg.
"""
import os
import shutil
import subprocess
import sys

import numpy as np

RATE = 8000


def picture_length(video):
    """The length of the picture in seconds: the time at which its last frame is shown."""
    times = subprocess.run(
        ["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "packet=pts_time",
         "-of", "csv=p=0", video], stdout=subprocess.PIPE, text=True).stdout.split()
    return max(float(time.strip(",")) for time in times if time[0].isdigit())


def loudness(video):
    """The loudness of every second, in decibels. Digital silence is minus infinity."""
    result = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", video, "-map", "0:a:0",
                             "-ac", "1", "-ar", str(RATE), "-f", "f32le", "-"],
                            stdout=subprocess.PIPE)
    if result.returncode or not result.stdout:
        sys.exit(f"ffmpeg could not read the sound of {video!r}.")
    sound = np.frombuffer(result.stdout, "<f4")
    seconds = len(sound) / RATE
    whole = sound[:len(sound) // RATE * RATE].reshape(-1, RATE).astype(float)
    with np.errstate(divide="ignore"):
        return 10 * np.log10((whole ** 2).mean(axis=1)), seconds


def clock(seconds):
    seconds = round(seconds)
    return f"{seconds // 3600}:{seconds // 60 % 60:02d}:{seconds % 60:02d}"


def words(level):
    return "none, every value is zero" if level < -120 else f"{level:.0f} decibels"


def main(video):
    picture = picture_length(video)
    levels, sound = loudness(video)
    print(f"{os.path.basename(video)}\n   picture {clock(picture)}"
          f"\n   sound   {clock(sound)}, {sound - picture:+,.0f} seconds")
    levels = np.maximum(levels, -200)
    start, second = 0, 1
    while second <= len(levels):
        here = np.median(levels[start:second])
        following = levels[second:second + 5]
        if second == len(levels) or (np.abs(following - here) > 20).all():
            print(f"   {clock(start)} to {clock(second)}: loudness {words(here)}")
            start = second
        second += 1


if __name__ == "__main__":
    if len(sys.argv) != 2 or not os.path.isfile(sys.argv[1]):
        sys.exit(__doc__)
    if not shutil.which("ffmpeg"):
        sys.exit("This program needs ffmpeg, a free program that decodes videos: "
                 "https://ffmpeg.org")
    main(sys.argv[1])
