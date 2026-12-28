"""Shows that the noise of the video 970558 is a JPEG picture played as sound. Written to be read.

    python3 jpeg_labels.py            downloads the video (70 KB)
    python3 jpeg_labels.py FILE       uses another copy of it

HOW. A JPEG file that stores its picture in layers ("progressive") has a label before each layer,
and the standard of the JPEG format fixes the bytes of these labels. Where a layer is empty, the
next label follows at once. The program writes down five such labels in a row, 184 bytes, as the
usual JPEG program (libjpeg) writes them. Nothing about this picture is used. It turns the bytes
into a sound and slides that along the noise. The likeness (correlation) is 1 if two sounds are
identical and 0 if they are unrelated.

ASSUMED. One byte is one height of the wave, 44,100 a second, from 0, the lowest, to 255, the
highest. The place in the noise is not assumed.

CONTROLS. All other places in the noise; the same bytes backwards; the same bytes in random order,
20 times, each at its best place.

THEN the bytes after the labels are read as the last layer: one bit for each of 128 x 128 blocks of
the picture, in rows. A row is 128 blocks of three colours, or 48 bytes. So a bit should resemble
the one 48 bytes later, and no other distance nearby.

Needs Python 3, numpy and ffmpeg.

EXPECTED. The labels fit at one place, at 0.85. Other places reach 0.30, random orders 0.42. Rows
of 48 bytes stand out. THE LABELS BACKWARDS REACH 0.77, so that control does not fail clearly: the
five labels are alike, 34 bytes apart, and mostly zeros, and this rhythm survives when they are
turned round. That the noise has this rhythm is certain; that it is the JPEG label and not its
reverse rests on 0.85 against 0.77.
What the picture shows is not decided by this program.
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
VIDEO = ("original unnamed series/900000/", "\u2650970558-_Rv6XkYkos0.mp4", "12bca08d")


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


def load_noise(video):
    raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", video, "-t", "0.4", "-ac",
                          "1", "-ar",
                          "44100", "-f", "f32le", "-"], stdout=subprocess.PIPE).stdout
    wave = np.frombuffer(raw, "<f4").astype(float)
    loud = np.flatnonzero(np.abs(wave) > 0.02)
    # The first 1,600 heights hold the pause that the coding of the video puts in front
    return wave[1600:loud[-1]]


# ------------------------------------------------------------ The labels, from the JPEG standard

def empty_layer(table, colour, first, last, bits):
    """
    The 34 bytes of a layer without content.
    FF C4: a table of codes follows. 0 20: it is 20 bytes long. Then its number, and how many codes
           it has of each length from 1 to 16: one code of length 1. Then the only thing that this
           code means, 0.
    FF DA: a layer follows. 0 8: its description is 8 bytes long. Then: 1 colour, which one, which
           table, the first and the last detail that the layer holds, and which bits of them.
    127 127: the content, nothing but the code for "empty".
    """
    return ([0xFF, 0xC4, 0, 20, table, 1] + [0] * 15 + [0]
            + [0xFF, 0xDA, 0, 8, 1, colour, table & 15, first, last, bits] + [127, 127])


def all_labels():
    """
    The layers in the order in which libjpeg writes them. Colour 1 is brightness, 2 blue, 3 red.
    """
    labels = empty_layer(0x10, 1, 1, 5, 2) + empty_layer(0x11, 3, 1, 63,
                                                         1) + empty_layer(0x11, 2, 1, 63, 1)
    labels += empty_layer(0x10, 1, 6, 63, 2) + empty_layer(0x10, 1, 1, 63, 0x21)
    # The next layer holds one bit for each block. It has three colours and needs no table
    return labels + [0xFF, 0xDA, 0, 12, 3, 1, 0, 2, 0, 3, 0, 0, 0, 0x10]


# ------------------------------------------------------------ The comparison

def as_sound(values):
    """
    Bytes as heights, without the pitches above 15,600 Hz, which the coding of the video removes.
    """
    around = np.arange(-12, 13)
    smooth = np.sinc(0.71 * around) * np.hamming(25)
    heights = np.convolve((np.array(values, float) - 128) / 128, smooth / smooth.sum(), "same")
    return heights - heights.mean()


def slide(noise, piece):
    """The likeness of the piece with the noise, at every place."""
    windows = np.lib.stride_tricks.sliding_window_view(noise, len(piece))
    windows = windows - windows.mean(axis=1, keepdims=True)
    return windows @ piece / np.sqrt((windows ** 2).sum(axis=1) * (piece @ piece) + 1e-9)


def main(arguments):
    if len(arguments) > 1 or "-h" in arguments or "--help" in arguments:
        sys.exit(print(__doc__))
    if arguments and not os.path.isfile(arguments[0]):
        sys.exit(f"There is no file {arguments[0]!r} here. Run the program with -h for help.")
    if not shutil.which("ffmpeg"):
        sys.exit("This program needs ffmpeg, a free program that decodes videos: "
                 "https://ffmpeg.org")
    noise = load_noise(arguments[0] if arguments else fetch(*VIDEO))
    labels = all_labels()
    likeness = slide(noise, as_sound(labels))
    place = int(np.argmax(likeness))
    far = np.abs(np.arange(len(likeness)) - place) > 200
    print(f"the noise has {len(noise):,} heights. The labels, {len(labels)} bytes, fit best at "
          f"height {place:,}: "
          f"likeness {likeness[place]:.2f}")
    print(f"   one layer, 34 bytes, before and after: {likeness[place - 34]:.2f} and "
          f"{likeness[place + 34]:.2f},"
          " because the layers are alike")
    print(f"   CONTROL, all places more than 200 heights away: {likeness[far].max():.2f} at most")
    print(f"   CONTROL, the labels backwards: {slide(noise, as_sound(labels[::-1])).max():.2f} "
          "at most")
    chance = np.random.default_rng(1)
    random = [slide(noise, as_sound(chance.permutation(labels))).max() for _ in range(20)]
    print(f"   CONTROL, the same bytes in 20 random orders: {max(random):.2f} at most")

    start, needed = place + len(labels), 128 * 128 * 3 // 8
    print(f"\nafter the labels {len(noise) - start:,} heights remain. One bit for each of 128 x "
          "128 blocks in "
          f"three colours takes {needed:,} bytes")
    # Only the highest bit of each byte is read: is the height above the middle?
    high = noise[start:start + needed] > 0
    alike = {apart: np.mean(high[apart:] == high[:-apart]) for apart in range(40, 57)}
    print("share of bits that equal the one so many bytes later:",
          ", ".join(f"{apart}: {alike[apart]:.0%}" for apart in (45, 46, 47, 48, 49, 50, 51)))
    print("brightness of every eighth block, in every fourth row (# is 1):")
    for row in range(0, 128, 4):
        print("   " + "".join("##" if bit else ". " for bit in high[row * 48:row * 48 + 48:3]))

if __name__ == "__main__":
    main(sys.argv[1:])
