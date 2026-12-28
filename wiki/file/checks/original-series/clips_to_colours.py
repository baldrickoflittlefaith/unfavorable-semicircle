"""Confirms with real videos that the table of colors used by other programs is right.
Written to be read.

    python3 clips_to_colours.py videos.csv           downloads the nine videos of season 25 (1 MB)
    python3 clips_to_colours.py TABLE FOLDER         the same for every video in a folder
    python3 clips_to_colours.py write FOLDER NEW.csv     makes such a table from a folder of videos

WHAT IT SHOWS. Each video of the original series and of BRILL shows one flat color, which does not
change, with one dark dot (ten dots in BRILL). Two tables on this wiki hold these colors:
videos.csv for 48,250 videos of the original series, and brill_colours.csv for 29,159 of BRILL.
Other programs, such as season_rows.py and brill_picture.py, start from the tables, because the
videos are so many. This is the slower path: from the videos to their lines in the table.

HOW. Every frame of a video is read. Its color is the median of its pixels, which a few dots
cannot move. The line in the table is found by the YouTube address in the file name, the last 11
characters.

CONTROL. The colors of the videos are also compared with the lines of other videos in the same
folder.

INPUT. One of the tables, from this wiki. Other videos can be fetched with get_files.py and
clips.tsv, for example:
    python3 get_files.py clips.tsv original-series --season 24
The table videos.csv was made from the colors of the community's list, made by Dom in May 2021
(og_manifest.csv in the community's wiki),
and brill_colours.csv with this program, from all videos of BRILL held (an hour). Needs Python 3,
numpy and ffmpeg.

EXPECTED. Differences of 0 to 3 levels of 255 to the right line, and typically 50 or more to
others.
"""
import csv
import os
import subprocess
import sys
import urllib.parse
import urllib.request
import zlib

import numpy as np

ARCHIVE = ("https://archive.org/download/unfavorable-semicircle-archive/"
           "Unfavorable%20Semicircle%20Archive.rar/")
INSIDE = "Unfavorable Semicircle Archive/First Youtube/original unnamed series/"
# the path inside the archive: its checksum (CRC-32)
SEASON_25 = {
    "500000/\u2650581423-umLDW77h3i4.mp4": "afdcdefc",
    "700000/\u2650747731-P-qkAf383ts.mp4": "e2a36fa3",
    "500000/\u2650545936-UiCdTZYaoTo.mp4": "cf6ca76b",
    "800000/\u2650844722-Ia1f-iTSaEo.mp4": "ddc88e62",
    "100000/\u2650179311-UDHBtftiuEA.mp4": "03689113",
    "100000/\u2650144804-svlAqjiUzrc.mp4": "e16eeb5a",
    "200000/\u2650263552-uFH-sf2gRF4.mp4": "893949c6",
    "500000/\u2650565612-GDfuArnoDqg.mp4": "940dca20",
    "500000/\u2650570992-ySoCtBw0WEI.mp4": "14eab5a6",
}


# ------------------------------------------------------------ Files

def fetch(path, checksum):
    """
    Download one video, unless it is here already, and compare its checksum with the archive's.
    """
    name = os.path.basename(path)
    if not os.path.exists(name):
        address = ARCHIVE + urllib.parse.quote(INSIDE + path, safe="")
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


def read_table(name):
    with open(name, encoding="utf-8", newline="") as file:
        return {row["youtube_id"]: row for row in csv.DictReader(file)}


# ------------------------------------------------------------ From a video to its colour

def read_frames(video):
    """
    All frames as numbers: frame, row, column, and red, green or blue. ffmpeg writes each frame as
    a small file of the kind PPM: three lines of text, with the width and height in the second,
    then the pixels.
    """
    raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", video, "-map", "0:v:0", "-f",
                          "image2pipe", "-c:v", "ppm", "-pix_fmt", "rgb24", "-"],
                         stdout=subprocess.PIPE, stderr=subprocess.DEVNULL).stdout
    if not raw:
        # nine videos of the series are saved as sound only
        return None
    text = b"\n".join(raw[:40].split(b"\n")[:3]) + b"\n"
    width, height = (int(number) for number in text.split()[1:3])
    frames = np.frombuffer(raw, np.uint8).reshape(-1, len(text) + width * height * 3)
    return frames[:, len(text):].reshape(-1, height, width, 3).astype(float)


def measure(video):
    """
    Returns the color, how much it moves from frame to frame, the number of frames, and the dots.
    A dot is a pixel whose brightness, averaged over all frames, is far from that of the background
    and farther than that of the pixels next to it. Compression draws faint rings, which are left
    out.
    """
    frames = read_frames(video)
    if frames is None or not len(frames):
        return None
    colours = np.median(frames.reshape(len(frames), -1, 3), axis=1)
    contrast = np.abs(frames.mean(axis=(0, 3)) - np.median(colours, axis=0).mean())
    # a border of zeros, for the edges
    wide = np.pad(contrast, 1)
    around = np.max([np.roll(wide, (down, right), (0, 1))[1:-1, 1:-1]
                     for down in (-1, 0, 1) for right in (-1, 0,
                                                          1) if (down, right) != (0, 0)], axis=0)
    dots = np.argwhere((contrast > max(8, contrast.max() / 2)) & (contrast > around))
    return np.median(colours, axis=0), np.ptp(colours, axis=0).max(), len(frames), dots


# ------------------------------------------------------------ All together

def videos_in(folder):
    if not os.path.isdir(folder):
        sys.exit(f"There is no folder {folder!r} here. Run the program with -h for help.")
    return [os.path.join(folder, name) for name in sorted(os.listdir(folder))
            if name.endswith((".mp4", ".webm", ".mkv"))]


def write_table(folder, name):
    """One line for each video: the number at the end of its title, its address and its color."""
    lines = []
    for video in videos_in(folder):
        stem = os.path.splitext(os.path.basename(video))[0]
        result = measure(video)
        if result is not None:
            number = "".join(c for c in stem[:-12] if c.isdigit())
            lines.append((int(number or -1), stem[-11:], *(int(value) for value in result[0])))
    with open(name, "w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow(["number", "youtube_id", "r", "g", "b"])
        writer.writerows(sorted(lines))
    print(f"wrote {name}: {len(lines)} videos")


def main(arguments):
    if len(arguments) == 3 and arguments[0] == "write":
        return write_table(*arguments[1:])
    if not arguments or arguments[0] in ("-h", "--help") or len(arguments) > 2:
        sys.exit(print(__doc__))
    if not os.path.isfile(arguments[0]):
        sys.exit(f"There is no file {arguments[0]!r} here. Run the program with -h for help.")
    table = read_table(arguments[0])
    if len(arguments) == 2:
        videos = videos_in(arguments[1])
    else:
        videos = [fetch(path, checksum) for path, checksum in SEASON_25.items()]

    read, listed = [], []
    print("video                       frames  moves  color read     in the table    dots found")
    for video in videos:
        name = os.path.splitext(os.path.basename(video))[0]
        row = table.get(name[-11:])
        result = measure(video)
        if row is None or not row["r"] or result is None:
            print(f"{name:26} left out: " + ("no picture" if result is None else
                                             "its color is not in this table"))
            continue
        colour, movement, frames, dots = result
        in_table = np.array([int(row["r"]), int(row["g"]), int(row["b"])])
        read.append(colour)
        listed.append(in_table)
        if len(videos) <= 40:
            places = ", ".join(f"({across}, {down})" for down, across in dots[:3])
            print(f"{name:26} {frames:6}  {movement:5.1f}  {'%3d %3d %3d' % tuple(colour):15} "
                  f"{'%3d %3d %3d' % tuple(in_table):15} {len(dots)}  {places}")
    if len(read) < 2:
        sys.exit("At least two videos of the table are needed.")
    read, listed = np.array(read), np.array(listed)
    apart = np.abs(read[:, None] - listed[None]).max(axis=2)      # each video against each line
    right = np.diag(apart)
    wrong = apart[~np.eye(len(read), dtype=bool)]
    print(f"\n{len(read)} videos against their own lines: {right.mean():.1f} levels of 255 apart "
          "on average, "
          f"{right.max():.0f} at most")
    print(f"CONTROL, against the lines of the others: {np.median(wrong):.0f} in the middle, "
          f"{np.mean(wrong <= right.max()):.1%} as close as that")
    print("A difference is the largest of the three for red, green and blue. 'moves' is the "
          "largest change of"
          "\nthe color between any two frames. The table is right for these videos if the first "
          "figure is"
          "\nsmall and the control is not. A dot on a color nearly as dark as itself is not "
          "found.")


if __name__ == "__main__":
    main(sys.argv[1:])
