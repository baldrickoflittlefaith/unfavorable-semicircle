"""Shows that the videos OR are one still picture without sound, at different lengths.
Written to be read.

    python3 or_still.py           downloads OR_101 and OR_1601 (17 MB)
    python3 or_still.py all       and OR_10001 (60 MB more)

HOW. 1. The number of frames and the length of each video are counted. 2. Every frame is compared
with the first frame of the same video, and the first minute of the videos with each other, value
by value. 3. The highest sample of the sound is looked up.

CONTROL for step 2: the still picture is compared with itself turned upside down, in the same way.
It shows what the figures look like when two pictures differ.

NOT TESTED: the fourth video, OR_110001, which is 11 hours long (661 MB).
Needs Python 3, numpy and ffmpeg.

EXPECTED. 60, 960 and 3,600 seconds. In the first minute all videos are identical at the same
moment. No value is ever more than 30 of 255 from the first frame, which is the flicker of
compression. The picture upside down differs by up to 255. Every sample of the sound is 0.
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
VIDEOS = [("OR series/", "OR_101-9bnyGDKP5Mw.mp4", "8e5420be"),
          ("OR series/", "OR_1601-oI5AIAg-X2E.mp4", "0bcc3453"),
          ("OR series/", "OR_10001-grAWkOoRwLI.mp4", "396c388b")]
SIZE = 16                         # the pictures are 16 x 16 pixels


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


def frames_of(video):
    """One frame after the other, so that an hour of video needs little memory."""
    program = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-i", video, "-map", "0:v:0",
                                "-vf",
                                f"scale={SIZE}:{SIZE}", "-fps_mode", "passthrough", "-f",
                                "rawvideo",
                                "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    while len(frame := program.stdout.read(SIZE * SIZE * 3)) == SIZE * SIZE * 3:
        yield np.frombuffer(frame, np.uint8).reshape(SIZE, SIZE, 3).astype(int)
    program.wait()


def highest_sample(video):
    program = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-i", video, "-map", "0:a:0",
                                "-f",
                                "f32le", "-"], stdout=subprocess.PIPE)
    highest, samples = 0.0, 0
    while block := program.stdout.read(1 << 20):
        part = np.frombuffer(block, "<f4")
        highest, samples = max(highest, float(np.abs(part).max())), samples + len(part)
    program.wait()
    return highest, samples


def frames_a_second(video):
    """ffmpeg prints a description of the file, with a figure such as "25 fps"."""
    text = subprocess.run(["ffmpeg", "-nostdin", "-i", video],
                          stderr=subprocess.PIPE).stderr.decode()
    words = text.replace(",", " ").split()
    return float(words[words.index("fps") - 1])


def main(arguments):
    if arguments not in ([], ["all"]):
        sys.exit(print(__doc__))
    if not shutil.which("ffmpeg"):
        sys.exit("This program needs ffmpeg, a free program that decodes videos: "
                 "https://ffmpeg.org")
    reference = None
    for number, video in enumerate(VIDEOS[:3 if arguments else 2]):
        name = fetch(*video)
        speed = frames_a_second(name)
        first, minute, count, moved, moved_in_minute = None, [], 0, 0, 0
        for count, frame in enumerate(frames_of(name), 1):
            first = frame if first is None else first
            moved = max(moved, int(np.abs(frame - first).max()))
            if count <= 60 * speed:
                minute.append(frame)
                moved_in_minute = moved
        minute = np.array(minute)
        print(f"\n{name}: {count:,} frames, {speed:g} a second: {count / speed:,.0f} seconds")
        print(f"   furthest that any value moves from the first frame, of 255: {moved_in_minute} "
              "in the first "
              f"minute, {moved} in the whole video")
        if reference is None:
            reference = minute
            print(f"   CONTROL, the first frame upside down: {np.abs(first[::-1] - first).max()}")
        else:
            length = min(len(reference), len(minute))
            print(f"   first minute against {VIDEOS[0][1][:6]}, the same moment: largest "
                  "difference "
                  f"{np.abs(reference[:length] - minute[:length]).max()}, in {length:,} frames")
        highest, samples = highest_sample(name)
        print(f"   sound: {samples:,} samples, the highest is {highest:g}")

if __name__ == "__main__":
    main(sys.argv[1:])
