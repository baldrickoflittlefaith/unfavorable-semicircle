"""Shows that a second picture is hidden in the hues at the start of BREADTH 0. Written to be read.

    python3 breadth_hues.py VIDEO        the video BREADTH 0, if it is in the folder
    python3 breadth_hues.py download     fetches it (62 MB) from the Internet Archive first

THE IDEA. The hue of a colour is its place on the circle red, yellow, green, cyan, blue, magenta.
In a picture, a pixel often has the hue of the pixel above it. If a picture is sent row by row,
the pixel above was sent exactly one row earlier. So equal hues must return at a distance of one
row, and at no other distance.

THE TEST. The program reads a rough hue from every clear colour: which of red, green and blue are
high and which are low. That makes six hues. Then it counts for every distance from 100 to 4,000
places how often two places have the same hue. The even and the odd thousands of places are also
counted apart, as two separate tests.

THE CONTROL. The same count in a part of the same video, equally long, that begins later. There
the colours are only the points of a 3D shape.

GIVEN, from the wiki: BREADTH sends 90 of every 102 places of its list, at places that a rule
gives, and the hidden picture ends at frame 258,608.

EXPECTED. 1,376 is best, with 44% equal hues; usual are 21%. Its neighbours 1,375 and 1,377 reach
28%, because patches in a picture are wider than one pixel. Both halves give 1,376. CONTROL: 19% at
1,376, usual 21%; only the shortest distances tried, 100 to 102, reach 38%.

Writes breadth-hues.png, the hues in rows of 1,376. Black: no clear hue. The brightness and the
strength of the colours of the hidden picture are lost. What it shows is unknown.
Needs Python 3, numpy and ffmpeg.
"""

import hashlib
import os
import shutil
import subprocess
import sys
import urllib.parse
import urllib.request

import numpy as np

HIDDEN_FRAMES = 258609  # frames of BREADTH 0 whose hues were replaced
CLEAR = 20  # a hue is read if the largest and the smallest number differ by more than this
BETWEEN = 0.15  # and if the third number is this near to one of them (0 is equal, 0.5 is halfway)
ADDRESS = "https://archive.org/download/unfavorablesemicircle_201912/youtube2/"
BREADTH = "\u2650BREADTH 0-4PKz7utHdsg.webm"
SHA1 = "80e5989f403c6f70a9fca925f566a5ecbf8fb5e3"  # the checksum that the Internet Archive states


def frame_colours(video):
    """One colour for each frame, the average of the whole picture."""
    command = ["ffmpeg", "-nostdin", "-v", "error", "-i", video, "-map", "0:v:0"]
    command += ["-fps_mode", "passthrough", "-pix_fmt", "rgb24", "-f", "rawvideo"]
    command += ["-vf", "scale=8:8:flags=area+accurate_rnd+full_chroma_int", "-"]
    ffmpeg = subprocess.Popen(command, stdout=subprocess.PIPE)
    colours = []
    while block := ffmpeg.stdout.read(8 * 8 * 3 * 4000):  # 4,000 frames at a time
        frames = np.frombuffer(block, np.uint8).reshape(-1, 64, 3)
        colours.append(frames.mean(axis=1, dtype=np.float32))
    if ffmpeg.wait() or not colours:
        sys.exit(f"ffmpeg could not read {video!r}.")
    return np.concatenate(colours)


def place_in_the_list(frame):
    """90 frames cover 102 places. The list begins with the first whole ring, 6 places later."""
    return (102 * frame + 414) // 90 - 6


def hues_of(colours, first_frame):
    """Returns the hue at each place of the list as a number: 1 red, 2 green, 3 yellow, 4 blue,
    5 magenta, 6 cyan, and 0 where none can be read or nothing was sent."""
    low, high = colours.min(axis=1, keepdims=True), colours.max(axis=1, keepdims=True)
    share = (colours - low) / np.maximum(high - low, 1)  # 0 the smallest number, 1 the largest
    third = np.minimum(share, 1 - share).max(axis=1)  # how far the third number is from both
    clear = (high - low)[:, 0] > CLEAR
    clear &= third < BETWEEN
    places = place_in_the_list(first_frame + np.arange(len(colours)))
    clear &= places >= 0
    hues = np.zeros(places[-1] + 1, int)
    hues[places[clear]] = (share[clear] > 0.5) @ [1, 2, 4]
    return hues[max(places[0], 0) :]


def equal_at(hues, distance, half=None):
    """Of the pairs of places at this distance that both have a hue, how many have the same?"""
    one, other = hues[:-distance], hues[distance:]
    usable = (one > 0) & (other > 0)
    if half is not None:
        usable &= np.arange(len(one)) // 1000 % 2 == half
    return np.mean(one[usable] == other[usable])


def test(name, hues):
    distances = np.arange(100, 4001)
    share = np.array([equal_at(hues, distance) for distance in distances])
    best = np.argsort(-share)[:3]
    print(f"\n{name}: {np.mean(hues > 0):.0%} of {len(hues):,} places have a clear hue")
    print("   best distances:", ", ".join(f"{distances[k]:,} ({share[k]:.1%})" for k in best))
    print(f"   usual: {np.median(share):.1%}; at 1,376: {share[1376 - 100]:.1%}", flush=True)
    for half, words in ((0, "even"), (1, "odd")):
        alone = np.array([equal_at(hues, distance, half) for distance in distances])
        winner = alone.argmax()
        print(f"   {words} thousands alone: {distances[winner]:,} ({alone[winner]:.1%})")


def write_picture(hues, width=1376):
    colour_of = np.array([[(number >> bit & 1) * 220 for bit in range(3)] for number in range(8)])
    rows = len(hues) // width
    picture = colour_of[hues[: rows * width]].astype(np.uint8)
    command = ["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24"]
    command += ["-s", f"{width}x{rows}", "-i", "-", "-frames:v", "1", "breadth-hues.png"]
    subprocess.run(command, input=picture.tobytes(), check=True)


def main(video):
    colours = frame_colours(video)
    print(f"{len(colours):,} frames")
    hidden = hues_of(colours[:HIDDEN_FRAMES], 0)
    test("the first 16.4% of the list", hidden)
    later = 2 * HIDDEN_FRAMES
    test("CONTROL, a later part", hues_of(colours[later : later + HIDDEN_FRAMES], later))
    write_picture(hidden)
    print("\nwrote breadth-hues.png")
    print(
        "One distance far above all others, in both halves and only in the first part: a picture\n"
        "with rows of that length was laid over the list there."
    )


def download():
    if not os.path.exists(BREADTH):
        address = ADDRESS + urllib.parse.quote(BREADTH)
        print("downloading", address, flush=True)
        try:
            urllib.request.urlretrieve(address, BREADTH + ".part")
        except OSError as error:
            sys.exit(f"The download failed: {error}\nThe file can be saved by hand from there.")
        os.rename(BREADTH + ".part", BREADTH)
    with open(BREADTH, "rb") as file:
        if hashlib.file_digest(file, "sha1").hexdigest() != SHA1:
            sys.exit(f"{BREADTH} is not the file expected. Delete it and try again.")
    return BREADTH


if __name__ == "__main__":
    words = sys.argv[1:]
    if len(words) != 1 or words[0] in ("-h", "--help"):
        sys.exit(print(__doc__))
    if not shutil.which("ffmpeg"):
        sys.exit("This program needs ffmpeg, a free program: https://ffmpeg.org")
    if words[0] != "download" and not os.path.isfile(words[0]):
        sys.exit(f"There is no file {words[0]!r} here. Run the program without words for help.")
    main(download() if words[0] == "download" else words[0])
