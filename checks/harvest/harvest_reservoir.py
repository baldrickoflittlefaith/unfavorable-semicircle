"""Compares the bottom part of the picture in HARVEST with a satellite picture of the reservoir
La Grande 4 in northern Quebec. Written to be read.

    python3 harvest_reservoir.py VIDEO map          fetches the ground from the public map (0.4 MB)
    python3 harvest_reservoir.py VIDEO SATELLITE    uses the picture satellite-cut.png

VIDEO is HARVEST from the Internet Archive (389 MB, 9 hours 43 minutes).

THE GROUND is 700 x 301 pixels round 54.134 N, 73.120 W, north at the top, 15.7 m to a pixel, from
the map Sentinel-2 cloudless 2020, https://s2maps.eu, by EOX IT Services GmbH (contains modified
Copernicus Sentinel data, licence CC BY-NC-SA 4.0). With the word "map" the program calculates the
address of this rectangle from PLACE and METRES below, prints it, and fetches it from the server of
the makers; the address also opens in a browser. satellite-cut.png, offered beside this program,
is the same rectangle as this project cut it out of the same map with
analysis/harvest-place/place.py. Any other map at the coordinates shows whether it is the place.

HOW. 1. Each frame of HARVEST is one pixel of a picture. One frame in 15 repeats the frame before
it and is left out. The rest is written in rows of 700. 2. In rows 327 to 627 the places that are
black are marked. 3. They are compared with the brightness of the ground at the same place. Black
in HARVEST is mostly bright, dry land. Areas covered with bright specks, half of all pixels, are
left out. 4. The CONTROL moves the satellite picture by 30 to 300 pixels, or turns it over.

GIVEN. The place and the scale, and the rules for "black", for the specks and for the averages.
These rules were chosen by this project while it compared the two. The program does not search
the Earth. It asks whether the picture fits this place far better than places beside it.

EXPECTED. A likeness near 0.61 at the place itself, with either picture, and at most 0.16 when
moved or turned over. The four quarters of the panel, each compared by itself, reach 0.50 to 0.74,
so that the result does not come from one part.

BY EYE. harvest_reservoir.png shows both, one above the other. The long black patches at the
right of HARVEST have the places and the slant of the bright land below them.
That the ground is the reservoir La Grande 4 is read from any map at the coordinates above.
Needs Python 3, numpy and ffmpeg.
"""
import hashlib
import os
import shutil
import subprocess
import sys
import urllib.request

import numpy as np

VIDEO_SHA1 = "c639abfbc6de72879a02a682a66ecfaaa2be97b5"       # stated by the Internet Archive
FRAMES = 525000
REPEAT_EVERY, REPEAT_AT = 15, 8      # frame 8 of every 15 (counted from 0) repeats frame 7
WIDTH = 700
FIRST_ROW, LAST_ROW = 327, 627       # of the bottom part, counted from 1
BLACK = 30                           # red, green and blue all under this (0 to 255)
FIRST_COLUMN_OF_STRIP = 633          # another picture begins here, counted from 1
PLACE = 54.134, -73.120             # degrees north and east, the middle of the rectangle
METRES = 15.7                        # of the ground, in one pixel
MAP = ("https://tiles.maps.eox.at/wms?service=WMS&request=GetMap&version=1.1.1"
       "&layers=s2cloudless-2020_3857&styles=&format=image/png&srs=EPSG:3857")


# ------------------------------------------------------------------ Reading

def read_harvest(video):
    """The whole picture, 700 x 700, one pixel for each frame that is not a repeat."""
    command = ["ffmpeg", "-nostdin", "-v", "error", "-i", video, "-map", "0:v:0",
               "-fps_mode", "passthrough", "-vf", "scale=1:1:flags=area",
               "-pix_fmt", "rgb24", "-f", "rawvideo", "-"]
    result = subprocess.run(command, stdout=subprocess.PIPE)
    frames = np.frombuffer(result.stdout, np.uint8).reshape(-1, 3)
    if result.returncode or len(frames) != FRAMES:
        sys.exit(f"{video!r} has {len(frames):,} frames and not {FRAMES:,}. Is it HARVEST?")
    number = np.arange(FRAMES) % REPEAT_EVERY
    change = np.abs(np.diff(frames.astype(int), axis=0)).mean(axis=1)
    print(f"   from frame to frame the colour changes by {change.mean():.1f} levels; "
          f"at the repeats by {change[number[1:] == REPEAT_AT].mean():.2f}")
    return frames[number != REPEAT_AT].reshape(WIDTH, WIDTH, 3).astype(float)


def fetch_map():
    """Fetches the rectangle from the public map. The map counts in metres on the Mercator chart
    of the web, on which everything is larger by 1 / cos(latitude)."""
    earth, (north, east) = 6378137, np.radians(PLACE)
    x, y = earth * east, earth * np.log(np.tan(np.pi / 4 + north / 2))
    rows = LAST_ROW - FIRST_ROW + 1
    wide, high = (count * METRES / np.cos(north) / 2 for count in (WIDTH, rows))
    address = (f"{MAP}&bbox={x - wide:.1f},{y - high:.1f},{x + wide:.1f},{y + high:.1f}"
               f"&width={WIDTH}&height={rows}")
    print(f"the ground: {address}")
    print("   Sentinel-2 cloudless 2020 by EOX IT Services GmbH, contains modified Copernicus "
          "Sentinel data, CC BY-NC-SA 4.0")
    try:
        urllib.request.urlretrieve(address, "harvest-map.png")
    except OSError as error:
        sys.exit(f"The map could not be fetched: {error}\nThe address can be opened in a browser "
                 "and the picture saved; its name is then given in place of the word map.")
    return "harvest-map.png"


def read_satellite(name):
    command = ["ffmpeg", "-nostdin", "-v", "error", "-i", name, "-pix_fmt", "rgb24",
               "-f", "rawvideo", "-"]
    data = subprocess.run(command, stdout=subprocess.PIPE).stdout
    rows = LAST_ROW - FIRST_ROW + 1
    if len(data) != rows * WIDTH * 3:
        sys.exit(f"{name!r} is not the satellite picture of {WIDTH} x {rows} pixels.")
    return np.frombuffer(data, np.uint8).reshape(rows, WIDTH, 3).astype(float)


# ------------------------------------------------------------------ Preparing both pictures

def blur(picture, width):
    """Every pixel becomes the average of its surroundings, by a bell curve of this width."""
    distance = np.arange(-int(4 * width), int(4 * width) + 1)
    weights = np.exp(-distance ** 2 / (2 * width ** 2))
    weights /= weights.sum()
    edge = len(distance) // 2
    for _ in range(2):                                 # first along the rows, then the columns
        wide = np.pad(picture, ((0, 0), (edge, edge)), mode="symmetric")
        picture = np.apply_along_axis(np.convolve, 1, wide, weights, "valid").T
    return picture


def without_slow_changes(values, use):
    """
    The average over a small surrounding less that over a large one. This keeps shores and hills
    and drops slow changes of brightness. Only the pixels marked in `use` count.
    """
    def average(width):
        return blur(values * use, width) / np.maximum(blur(use.astype(float), width), 0.001)
    return average(1.5) - average(25)


def find_specks(panel):
    """Places where more than 30% of 11 x 11 pixels are bright blue."""
    blue = (panel[:, :, 2] > 127).astype(float)
    wide = np.pad(blue, 5, mode="symmetric")
    sums = np.pad(wide, ((1, 0), (1, 0))).cumsum(axis=0).cumsum(axis=1)
    in_square = sums[11:, 11:] - sums[:-11, 11:] - sums[11:, :-11] + sums[:-11, :-11]
    return in_square / 121 >= 0.3


# ------------------------------------------------------------------ Comparing

def compare(panel, use, ground, down=0, right=0):
    """The likeness when the ground is moved, in the part where both lie over each other."""
    rows, columns = panel.shape
    here = (slice(max(0, down), rows + min(0, down)),
            slice(max(0, right), columns + min(0, right)))
    there = (slice(max(0, -down), rows + min(0, -down)),
             slice(max(0, -right), columns + min(0, -right)))
    both = use[here]
    return np.corrcoef(panel[here][both], ground[there][both])[0, 1]


def draw(panel, satellite):
    """HARVEST above, the ground below, brightened."""
    bright = np.clip((satellite / np.quantile(satellite, 0.99)) ** 0.7, 0, 1) * 255
    image = np.vstack([panel, np.full((8, WIDTH, 3), 255), bright]).astype(np.uint8)
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "rawvideo",
                    "-pix_fmt", "rgb24", "-s", f"{WIDTH}x{len(image)}", "-i", "-",
                    "-frames:v", "1", "harvest_reservoir.png"], input=image.tobytes(), check=True)
    print("wrote harvest_reservoir.png")


def main(video, satellite_name):
    satellite = read_satellite(fetch_map() if satellite_name == "map" else satellite_name)
    print("reading the video", flush=True)
    panel = read_harvest(video)[FIRST_ROW - 1:LAST_ROW]

    use = ~find_specks(panel)
    use[:, FIRST_COLUMN_OF_STRIP - 1:] = False
    use[:4] = False                                    # the edge to the pictures above
    black = (panel.max(axis=2) < BLACK).astype(float)
    print(f"   {use.sum():,} of {use.size:,} pixels are compared; "
          f"{black[use].mean():.0%} of them are black")

    map_of_black = without_slow_changes(black, use)
    everywhere = np.ones(use.shape, bool)
    ground = without_slow_changes(satellite[:, :, 1], everywhere)       # green is the clearest
    print(f"likeness at the place itself: {compare(map_of_black, use, ground):.3f}")

    half_rows, half_columns = use.shape[0] // 2, (FIRST_COLUMN_OF_STRIP - 1) // 2
    for down, rows in (("upper", slice(0, half_rows)), ("lower", slice(half_rows, None))):
        for side, columns in (("left", slice(0, half_columns)),
                              ("right", slice(half_columns, FIRST_COLUMN_OF_STRIP - 1))):
            part = use[rows, columns]
            value = np.corrcoef(map_of_black[rows, columns][part], ground[rows, columns][part])
            print(f"   the {down} {side} quarter by itself: {value[0, 1]:.3f}, {part.sum():,} pixels")

    moved = [compare(map_of_black, use, ground, down, right)
             for down in range(-100, 101, 10) for right in range(-300, 301, 15)
             if down ** 2 + right ** 2 >= 900]
    print(f"CONTROL, the ground moved to {len(moved)} other places: at most {max(moved):.3f}")
    turned = {"mirrored": ground[:, ::-1], "upside down": ground[::-1],
              "turned by half": ground[::-1, ::-1]}
    for name, other in turned.items():
        best = max(compare(map_of_black, use, other, down, right)
                   for down in range(-100, 101, 10) for right in range(-100, 101, 10))
        print(f"CONTROL, the ground {name}, moved to 441 places: at most {best:.3f}")
    draw(panel, satellite)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    if not shutil.which("ffmpeg"):
        sys.exit("This program needs ffmpeg, a free program that decodes videos: "
                 "https://ffmpeg.org")
    for file_name in sys.argv[1:]:
        if file_name != "map" and not os.path.isfile(file_name):
            sys.exit(f"There is no file {file_name!r}. "
                     "Run the program without a file name for help.")
    checksum = hashlib.sha1()
    with open(sys.argv[1], "rb") as file:
        while part := file.read(1000000):
            checksum.update(part)
    if checksum.hexdigest() != VIDEO_SHA1:
        print("NOTE: this is not the copy that the published figures come from. They may differ.")
    main(sys.argv[1], sys.argv[2])
