"""Shows that the videos of BRILL are the pixels of one picture, 1,000 to a row.
Written to be read.

    python3 brill_picture.py brill_colours.csv
    python3 brill_picture.py brill_colours.csv june_22_brill_composite.jpg

WHAT IT SHOWS. BRILL is a series of about 40,000 videos with numbers for names. Each shows one
color. In the order of the numbers, 1,000 to a row, they form the upper edge of a picture. The
width follows from the videos alone. A Twitter account posted a whole picture of 1,000 x 1,000
pixels in 2022. The videos of 2016 agree with its upper edge pixel by pixel.

HOW. 1. A pixel usually resembles the one above it. The brightness of each video is compared with
that of the video 2, 3, 4 ... 5,000 numbers later. The likeness (correlation) is 1 if two lists are
identical and about 0 if they are unrelated. It should be highest at the length of a row. 2. The
video with number N is compared with pixel N of the picture of 2022, counted from 0 along the rows.

CONTROLS. The same with the videos in random order, and with the picture moved by some places.

INPUT. brill_colours.csv, from this wiki: the number and the color of the 29,159 videos held, read
from the videos with clips_to_colours.py, which also checks the table against any videos of the
reader. One of them, number 37067, stands alone after a large gap and is not used. The picture of 2022 belongs to its maker and is not supplied here. It is in the community's
wiki, under the name june_22_brill_composite.jpg:
    https://github.com/ufscwiki/Unfavorable-Semicircle-Wiki/tree/main/docs
Without it the program makes only the first test. Needs Python 3, numpy and Pillow. It writes
brill-from-videos.png, in which missing videos are pink.

EXPECTED. 1. Best at 1,000, with 0.85; more than 50 away at most 0.10; in random order 0.03 at
most.
2. 0.98 in place, 0.87 one place off, 0.03 at 500 places off.
"""
import csv
import hashlib
import os
import sys

import numpy as np
from PIL import Image

LAST = 29273                      # the last number before the large gap in the saved videos
WIDTH = 1000                      # used for the drawing only. The test tries every width
PICTURE_2022 = "e0b8d4f3b9cb00f1e1adb2c98bf4b6938e786b4e89a45ac971de414081bfa349"       # SHA-256


def read_colours(name):
    """The color of every number from 0 to 29273. A number without a video stays empty (nan)."""
    colours = np.full((LAST + 1, 3), np.nan)
    with open(name, encoding="utf-8", newline="") as file:
        for row in csv.DictReader(file):
            if int(row["number"]) <= LAST:
                colours[int(row["number"])] = int(row["r"]), int(row["g"]), int(row["b"])
    return colours


def likeness(one, other):
    known = ~np.isnan(one) & ~np.isnan(other)
    return np.corrcoef(one[known], other[known])[0, 1]


def test_width(brightness):
    distances = np.arange(2, 5001)
    alike = np.array([likeness(brightness[:-distance], brightness[distance:])
                      for distance in distances])
    print("1. THE LENGTH OF A ROW, from the videos alone")
    rows = (distances >= 100) & (distances <= 1900)
    best = distances[rows][np.argmax(alike[rows])]
    print(f"   of all distances from 100 to 1,900 the best is {best:,}, at {alike[best - 2]:.3f}")
    print("   around it:", ", ".join(f"{d:,}: {alike[d - 2]:.3f}"
                                     for d in range(best - 2, best + 3)))
    far = rows & (np.abs(distances - best) > 50)
    print(f"   more than 50 away from it: {alike[far].max():.3f} at most")
    print("   two, three and four rows apart:", ", ".join(f"{alike[k * best - 2]:.3f}"
                                                          for k in (2, 3, 4)))
    mixed = np.random.default_rng(1).permutation(brightness)
    control = [likeness(mixed[:-distance], mixed[distance:]) for distance in distances[rows]]
    print(f"   CONTROL, the videos in random order: {max(control):.3f} at most")


def test_picture(colours, name):
    with open(name, "rb") as file:
        if hashlib.sha256(file.read()).hexdigest() != PICTURE_2022:
            print("   (this copy of the picture is not the one used on the wiki; figures may "
                  "differ)")
    pixels = np.asarray(Image.open(name).convert("RGB")).astype(float)
    if pixels.shape != (1000, 1000, 3):
        sys.exit("The picture of 2022 should have 1,000 x 1,000 pixels.")
    pixels = pixels.reshape(-1, 3)
    print("\n2. THE PICTURE OF 2022, pixel N against the video with number N")
    held = np.flatnonzero(~np.isnan(colours[:, 0]))
    print(f"   {len(held):,} videos. Red, green, blue in place:",
          ", ".join(f"{likeness(colours[held, c], pixels[held, c]):.3f}" for c in range(3)))
    brightness, light = colours.mean(axis=1), pixels.mean(axis=1)
    for title, places in (("in place", 0), ("CONTROL, one place off", 1),
                          ("CONTROL, 5 places off", 5),
                          ("CONTROL, 500 places off", 500)):
        print(f"   brightness, {title}: {likeness(brightness[held], light[held + places]):.3f}")
    upside_down = pixels.reshape(1000, 1000, 3)[::-1].mean(axis=2).reshape(-1)
    print("   CONTROL, the picture upside down: "
          f"{likeness(brightness[held], upside_down[held]):.3f}")


def draw(colours):
    height = -(-len(colours) // WIDTH)
    page = np.zeros((height * WIDTH, 3), np.uint8)
    page[:len(colours)] = np.where(np.isnan(colours), (255, 0, 255), np.nan_to_num(colours))
    picture = Image.fromarray(page.reshape(height, WIDTH, 3))
    picture.resize((WIDTH, height * 4), Image.NEAREST).save("brill-from-videos.png")
    print(f"\nwrote brill-from-videos.png: {height} rows of {WIDTH:,}, each drawn four times as "
          "high as wide")


def main(arguments):
    if len(arguments) not in (1, 2) or arguments[0] in ("-h", "--help"):
        sys.exit(print(__doc__))
    for name in arguments:
        if not os.path.isfile(name):
            sys.exit(f"There is no file {name!r} here. Run the program with -h for help.")
    colours = read_colours(arguments[0])
    missing = int(np.isnan(colours[:, 0]).sum())
    print(f"BRILL 0 to {LAST}: {len(colours) - missing:,} videos held, {missing} numbers without "
          "one\n")
    test_width(colours.mean(axis=1))
    if len(arguments) == 2:
        test_picture(colours, arguments[1])
    draw(colours)
    print("\nOne sharp best distance that random order does not have, and agreement that is lost "
          "when the"
          "\npicture is moved, show that the number of a video is its place in the picture. What "
          "the picture"
          "\nshows is not known.")


if __name__ == "__main__":
    main(sys.argv[1:])
