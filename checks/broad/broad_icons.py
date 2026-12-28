"""Draws two icons of Microsoft Silverlight from the sound of BROAD 0. Written to be read.

    python3 broad_icons.py download            fetches BROAD 0 (41 MB) from the Internet Archive
    python3 broad_icons.py VIDEO               uses a copy of BROAD 0 that is already there
    python3 broad_icons.py VIDEO LIBRARY       also compares the icons with the genuine ones

WHAT IT SHOWS. BROAD plays computer files as sound, one byte for each height of the wave. One of
them, Silverlight.ConfigurationUI.dll, holds the emblem of Silverlight as two uncompressed
pictures, of 48 x 48 and 16 x 16 pixels. At 29:29 of the sound both can be seen.

HOW. 1. The heights are read, 4,419.1909 a second. 2. In a picture each pixel resembles the one
above it. So the heights repeat after one row. The program tries all lengths of a row from 8 to
399 heights and keeps the best, without being told the width of the icons. 3. The heights are
drawn: four for each pixel (blue, green, red, and how solid it is), the lowest row first, as
Windows stores icons.

GIVEN. The rate, how many heights belong to each picture, and the moments at which the two begin.
The moments were calculated from the genuine library: it is heard before and after the icons, and
the place in between follows. The icons themselves were not used for this. The length of a row is
not given.

EXPECTED. The best row has 192 heights (48 x 4) for the large icon and 64 (16 x 4) for the small
one. The CONTROL looks for a row at 300 other places. A row of 192 is found at none of them, one
of 64 at 8, because tables also have rows. The large icon is therefore the stronger proof. The
drawing is broad_icons.png, each icon with its colors alone and on gray: a blue disc with a
bright edge and a dark opening. It is noisy, because BROAD's sound is cut off where it is loud
and has a second noise over it. At 16 pixels only the outline is clear.

LIBRARY is the reader's own copy of Silverlight.ConfigurationUI.dll 5.1.20513.0. The program
broad_files.py says where it is lawfully found. It is read as numbers, never run, and nothing of
it is printed or drawn. Needs Python 3, numpy and ffmpeg.
"""
import hashlib
import os
import shutil
import subprocess
import sys
import urllib.parse
import urllib.request

import numpy as np

ADDRESS = "https://archive.org/download/unfavorablesemicircle_201912/youtube2/"
NAME = "\u2650BROAD 0-pyxlwyGrvPI.webm"
SHA1 = "721c5afbe24a896b4a1276e778c3af35e6dffe16"          # stated by the Internet Archive
LIBRARY_SHA256 = "d962eca1975ba4936434f34fccfcfebaaf4f4204d0accec7437a339ff6654990"

RATE = 4419.1909                 # heights a second, one for each byte
SAMPLES_A_SECOND = 44100
# name, pixels in a row and in a column, second of the sound, place in the library in bytes
ICONS = [("48 x 48", 48, 1769.11795, 47920),
         ("16 x 16", 16, 1771.29934, 57560)]
ICONS_FROM = 1765                # the 12 seconds that hold both icons are read from here
OTHERS_FROM, OTHERS_LONG = 60, 1600      # seconds: the part of the sound for the controls
ENLARGED = 6                     # a pixel of an icon is drawn 6 x 6


def read_sound(video, begin, seconds):
    """The samples from one second on. ffmpeg counts the seconds by the clock of the video, which
    matters: a few short gaps in the sound are lost if the samples are counted from its start."""
    command = ["ffmpeg", "-nostdin", "-v", "error", "-ss", str(begin - 5), "-i", video,
               "-ss", "5", "-t", str(seconds), "-map", "0:a:0", "-af", "pan=mono|c0=c0",
               "-ar", str(SAMPLES_A_SECOND), "-f", "f32le", "-"]
    result = subprocess.run(command, stdout=subprocess.PIPE)
    sound = np.frombuffer(result.stdout, "<f4")
    if result.returncode or len(sound) < (seconds - 1) * SAMPLES_A_SECOND:
        sys.exit(f"ffmpeg could not read the sound of {video!r} at {begin} s. Is it BROAD 0?")
    return sound


def read_heights(sound, second, how_many):
    """One height for each byte: the average over the middle half of the time it is played.
    `second` counts from the start of the samples given."""
    begin = int(second * SAMPLES_A_SECOND) - 10
    end = begin + int(how_many / RATE * SAMPLES_A_SECOND) + 30
    sums = np.concatenate([[0], np.cumsum(sound[begin:end].astype(float))])
    places = np.arange(len(sums))
    starts = second + np.arange(how_many) / RATE
    first = (starts + 0.25 / RATE) * SAMPLES_A_SECOND - begin
    last = (starts + 0.75 / RATE) * SAMPLES_A_SECOND - begin
    return (np.interp(last, places, sums) - np.interp(first, places, sums)) / (last - first)


def likeness(one, other):
    """1 is identical, 0 is unrelated."""
    one, other = one - one.mean(), other - other.mean()
    return (one * other).sum() / np.sqrt((one ** 2).sum() * (other ** 2).sum())


def find_row_length(heights):
    """The number of heights after which the wave resembles itself most, and that likeness."""
    lengths = range(8, min(400, len(heights) // 3))
    scores = [likeness(heights[length:], heights[:-length]) for length in lengths]
    best = int(np.argmax(scores))
    return lengths[best], scores[best]


def test_row_length(sound, others, size, second):
    """The row found at the icon, and how often the same row is found elsewhere."""
    how_many = size * size * 4
    length, score = find_row_length(read_heights(sound, second, how_many))
    print(f"   the heights resemble themselves most after {length}, with {score:.2f}: "
          f"{length / 4:g} pixels of 4 heights")
    chance = np.random.default_rng(1)
    found = [find_row_length(read_heights(others, place, how_many))[0]
             for place in chance.uniform(1, OTHERS_LONG - 10, 300)]
    print(f"   CONTROL, 300 other places of the sound: "
          f"{found.count(size * 4)} give a row of {size * 4}")


def as_picture(heights, size):
    """Rows from the top, columns, and the four values of each pixel."""
    return heights.reshape(size, size, 4)[::-1]


def compare_with_library(others, picture, size, place, library):
    genuine = np.frombuffer(library[place:place + size * size * 4], np.uint8).astype(float)
    genuine = as_picture(genuine, size)
    print(f"   likeness to the genuine icon {likeness(picture, genuine):.3f}")
    print(f"   CONTROL, the genuine icon upside down {likeness(picture, genuine[::-1]):.3f}, "
          f"mirrored {likeness(picture, genuine[:, ::-1]):.3f}")
    chance = np.random.default_rng(1)
    elsewhere = [likeness(as_picture(read_heights(others, second, size * size * 4), size), genuine)
                 for second in chance.uniform(1, OTHERS_LONG - 10, 1000)]
    print(f"   CONTROL, 1,000 other places of the sound: at most {max(elsewhere):.3f}")


def draw(pictures):
    """Each icon twice: its colors alone, and on gray where it is not solid."""
    panels = []
    for picture in pictures:
        low, high = np.quantile(picture, [0.03, 0.97])
        values = np.clip((picture - low) / (high - low), 0, 1)
        colours, solid = values[:, :, [2, 1, 0]], values[:, :, 3:]
        for shown in (colours, colours * solid + 0.5 * (1 - solid)):
            large = np.kron(shown, np.ones((ENLARGED, ENLARGED, 1)))
            panel = np.full((48 * ENLARGED, large.shape[1] + 12, 3), 0.5)
            panel[:large.shape[0], :large.shape[1]] = large
            panels.append(panel)
    image = (np.hstack(panels) * 255).astype(np.uint8)
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "rawvideo",
                    "-pix_fmt", "rgb24", "-s", f"{image.shape[1]}x{image.shape[0]}", "-i", "-",
                    "-frames:v", "1", "broad_icons.png"], input=image.tobytes(), check=True)
    print("wrote broad_icons.png")


def main(video, library):
    sound = read_sound(video, ICONS_FROM, 12)
    others = read_sound(video, OTHERS_FROM, OTHERS_LONG)
    pictures = []
    for name, size, second, place in ICONS:
        print(f"The icon of {name}, at {int(second // 60)}:{second % 60:04.1f}")
        test_row_length(sound, others, size, second - ICONS_FROM)
        heights = read_heights(sound, second - ICONS_FROM, size * size * 4)
        pictures.append(as_picture(heights, size))
        if library:
            compare_with_library(others, pictures[-1], size, place, library)
    draw(pictures)
    print("\nA row of the right length shows that a picture 48 or 16 pixels wide is there. That it"
          "\nis the emblem of Silverlight is seen in the drawing, or measured with the library.")


def download():
    if not os.path.exists(NAME):
        address = ADDRESS + urllib.parse.quote(NAME)
        print(f"downloading {address} (41 MB)", flush=True)
        try:
            urllib.request.urlretrieve(address, NAME + ".part")
        except OSError as error:
            sys.exit(f"The download failed: {error}\n"
                     "The file can be saved by hand from that address.")
        os.rename(NAME + ".part", NAME)
    return NAME


def read_library(name):
    with open(name, "rb") as file:
        library = file.read()
    if hashlib.sha256(library).hexdigest() != LIBRARY_SHA256:
        sys.exit(f"{name} is not Silverlight.ConfigurationUI.dll 5.1.20513.0, so its icons lie "
                 "elsewhere.\nWithout the library the program still draws the icons.")
    return library


if __name__ == "__main__":
    if len(sys.argv) not in (2, 3) or sys.argv[1] in ("-h", "--help"):
        sys.exit(__doc__)
    if not shutil.which("ffmpeg"):
        sys.exit("This program needs ffmpeg, a free program that decodes videos: "
                 "https://ffmpeg.org")
    video_name = download() if sys.argv[1] == "download" else sys.argv[1]
    for file_name in [video_name] + sys.argv[2:]:
        if not os.path.isfile(file_name):
            sys.exit(f"There is no file {file_name!r}. "
                     "Run the program without a file name for help.")
    with open(video_name, "rb") as file:
        if hashlib.sha1(file.read()).hexdigest() != SHA1:
            print("NOTE: this is not the copy that the published figures come from. "
                  "They may differ.")
    main(video_name, read_library(sys.argv[2]) if len(sys.argv) == 3 else None)
