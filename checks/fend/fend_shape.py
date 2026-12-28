"""Rebuilds the shape of FEND from its colors, and tests the order of its second list. Written to
be read.

    python3 fend_shape.py download       fetches FEND 1 (4 MB) from the Internet Archive: the shape
    python3 fend_shape.py download all   fetches FEND 1 to 19 (91 MB): shape and whole test
    python3 fend_shape.py FOLDER         the same with the videos of FEND that are in a folder

WHAT IT SHOWS. Each frame of FEND is one plain color. Red says how far to the right a point lies,
green how far down, and blue how high. Three frames are three corners of one small square.

PART 1. In FEND 1, 9,801 squares join to a net of 99 x 99: a surface with a raised shape on it.
The program writes it as FEND.obj, for any 3D program, and as the picture FEND.png.

PART 2. After the net comes a second list, of 303,930 smaller squares. They draw the same surface.

PART 3. The second list goes through space box by box: a cube is halved in all three directions,
which gives eight boxes, and one box is finished before the next begins. Inside, each box is
halved again in the same way. The tool "Remesh" of the 3D program Blender lists its squares so.

GIVEN. Where the net begins (frame 8,809 of FEND 1), that two frames at the start of each video
are surplus, and one rule of Remesh: the object fills 0.9 of the cube. Blender is not needed and
not run. The program finds the order in the video. That Blender counts in the same order is known
from Blender itself and is not shown here, nor that no other program does.

EXPECTED with "download all". Part 1: rows of 99 fit best. Part 2: likeness 0.87, shuffled 0.00.
Part 3: of the 48 possible orders of the eight boxes, the same one is best at six halvings one
after another. Luck gives 0.50. Two orders with the same share cannot be told apart. With FEND 1
alone only 3,930 squares of the second list are there: likeness 0.46, and no clear order. Needs
Python 3, numpy and ffmpeg.
"""
import hashlib
import itertools
import os
import shutil
import subprocess
import sys
import urllib.parse
import urllib.request

import numpy as np

ADDRESS = "https://archive.org/download/unfavorablesemicircle_201912/youtube2/"
# the videos with the checksums (SHA-1) that the Internet Archive states
VIDEOS = {
    "FEND 1-1drsLS0XB4w.webm":       "8034d69a1f95bef10efd16078c8598d50749a2c7",
    "FEND 2-YUMaPwNLWSg.webm":       "f39589a63d91194b71c00de9c5d3a037f40c6147",
    "FEND 3-pPRSdrhNbRI.webm":       "a56241475851a532a9a55a0b1c5124c0be8fa93a",
    "FEND 4-zOXMjE13Z38.webm":       "b10aa467db380c0ebed52630cd8b7f4d3134bf99",
    "FEND 5-mfa-x2C30gs.webm":       "6684b7ceef20d3386fa870aead2b7e50af9f969d",
    "FEND 6-8IahITGSttI.webm":       "745c028871b03ac2ce6ee8ffa1c6767fb0a03b02",
    "FEND 7-FqjbzilcUO4.webm":       "45e9bd190afdbe9faba497994cadbdfbe3163495",
    "FEND 8-XSQBajs5baE.webm":       "b8d56b101720176e21eb5a5758269fbad0707749",
    "FEND 9-r04A9JXA4KI.webm":       "84a00a41fbbebabaa4ad8b5bd3d8aa12e1c180e8",
    "FEND 10-hHguVHMWpGo.webm":      "450e6fa31f85d224638616a05ee0b155ee9b4a49",
    "FEND 11-jgA1WMpmmhU.webm":      "a32d5e37259cd43e1372e48f54571bdfbd5ebc13",
    "FEND 12-aHdHjDQxbOo.webm":      "53526b8dd111ceb090ee627404616ba20dc6709e",
    "FEND 13-IhGh5GhOJZo.webm":      "51cc91739df55914092e02e1838922f4648d9abb",
    "FEND 14-LbnaqQKbGjs.webm":      "8a7a32ba8f4d0508c914d08b6bbde2ef88dd2aa5",
    "FEND 15-XANIel4GIRg.webm":      "831d2d659a203e34c7c6bc0355dbd40355e8b36f",
    "FEND 16-eEJ_inyGGCc.webm":      "01a7e3f3eadcefbcea3c61ca09476700da132acb",
    "FEND 17-uhPGRCkaTxA.webm":      "8dd0baf9c68c71e541f17a773af796cbc9ebcfba",
    "FEND 18-NuLWNHDYMRQ.webm":      "03e14da6c4f7100ef96953daa5abafb65924af0e",
    "FEND 19-V7K7xk4iTV4.webm":      "6f0fa8cb7f830aa244f5f347dc44faa0d3b4f204",
}
SURPLUS = 2                      # frames at the start of each video that do not belong to the list
FRAMES = 50000                   # frames of each video that do
NET_BEGINS = 8809 - SURPLUS - 1  # counted from 0 and without the surplus frames
WIDTH = 99                       # squares in a row of the net; part 1 tests it
CORNERS = [(0, 1), (1, 1), (0, 0)]     # which corners the three frames are, as (down, right)
NET_FRAMES = WIDTH * WIDTH * 3


# ------------------------------------------------------------------ Reading the videos

def read_colours(video):
    """One color for each frame: the average of the picture, as red, green and blue from 0 to
    255."""
    command = ["ffmpeg", "-nostdin", "-v", "error", "-i", video, "-fps_mode", "passthrough",
               "-vf", "scale=8:8:flags=area+accurate_rnd+full_chroma_int",
               "-pix_fmt", "rgb24", "-f", "rawvideo", "-"]
    result = subprocess.run(command, stdout=subprocess.PIPE)
    if result.returncode or not result.stdout:
        sys.exit(f"ffmpeg could not read {video!r}.")
    frames = np.frombuffer(result.stdout, np.uint8).reshape(-1, 64, 3)
    return frames[SURPLUS:SURPLUS + FRAMES].mean(axis=1)


def find_video(folder, number):
    names = [name for name in sorted(os.listdir(folder)) if f"FEND {number}-" in name
             or f"FEND {number}." in name]
    return os.path.join(folder, names[0]) if names else None


def read_list(folder, last):
    """The videos continue one another, so the list stops at the first one that is missing."""
    parts = []
    for number in range(1, last + 1):
        video = find_video(folder, number)
        if not video:
            break
        parts.append(read_colours(video))
        print(f"   read {os.path.basename(video)}", flush=True)
    if not parts:
        sys.exit(f"FEND 1 is not in the folder {folder!r}. "
                 "Run the program without a folder for help.")
    return np.concatenate(parts)


# ------------------------------------------------------------------ Part 1: the net

def likeness(one, other):
    """1 is identical, 0 is unrelated."""
    return np.corrcoef(one.ravel(), other.ravel())[0, 1]


def test_the_width(frames):
    """In rows of the right length each square lies under a similar one. Red shows this best."""
    red = frames[::3, 0]
    score = {width: likeness(red[width:], red[:-width]) for width in range(20, 151)}
    best = max(score, key=score.get)
    print(f"   rows of {best} squares fit best: a square and the one below have the same red at "
          f"{score[best]:.4f}")
    print(f"   CONTROL, rows of {best - 1} and {best + 1}: {score[best - 1]:.4f} and "
          f"{score[best + 1]:.4f}; middle of all widths from 20 to 150: "
          f"{np.median(list(score.values())):.2f}")


def join_the_net(frames):
    """
    A point of the net is a corner of up to four squares, so its colors are averaged.
    Returns 100 x 100 points with red, green and blue.
    """
    squares = frames.reshape(WIDTH, WIDTH, 3, 3)
    total = np.zeros((WIDTH + 1, WIDTH + 1, 3))
    uses = np.zeros((WIDTH + 1, WIDTH + 1, 1))
    for corner, (down, right) in enumerate(CORNERS):
        total[down:down + WIDTH, right:right + WIDTH] += squares[:, :, corner]
        uses[down:down + WIDTH, right:right + WIDTH] += 1
    # the only point never sent
    total[WIDTH, 0], uses[WIDTH, 0] = total[WIDTH - 1, 0], uses[WIDTH - 1, 0]
    return total / uses


def describe_the_net(net):
    """Red and green only repeat the place in the net. The last rows are damaged and are left out.
    """
    place = np.linspace(0, 255, WIDTH + 1)
    across, down = np.meshgrid(place, place)
    good = slice(0, WIDTH - 1)
    print(f"   likeness of red with the place across "
          f"{likeness(net[good, :, 0], across[good]):.4f}, "
          f"of green with the place down {likeness(net[good, :, 1], down[good]):.4f}")
    blue = net[good, :, 2]
    print(f"   blue goes from {blue.min():.0f} to {blue.max():.0f}: "
          "this is the height of the surface")


def write_the_shape(net):
    """A text file that 3D programs open: one line for each point, then one for each square."""
    size = WIDTH + 1
    place = np.linspace(0, 255, size)
    with open("FEND.obj", "w") as file:
        for row, column in itertools.product(range(size), repeat=2):
            file.write(f"v {place[column]:.1f} {place[row]:.1f} {net[row, column, 2]:.1f}\n")
        for row, column in itertools.product(range(WIDTH), repeat=2):
            first = row * size + column + 1
            file.write(f"f {first} {first + 1} {first + size + 1} {first + size}\n")


def write_picture(net, squares):
    """Left the net, right the second list. Bright is a high blue. Black: no square was sent
    there."""
    left = np.kron(net[:, :, 2], np.ones((5, 5)))
    size = 250
    place = np.clip(np.round(squares[:, :2] / 255 * (size - 1)), 0, size - 1).astype(int)
    index = place[:, 1] * size + place[:, 0]
    count = np.bincount(index, minlength=size * size)
    total = np.bincount(index, squares[:, 2], minlength=size * size)
    right = np.kron((total / np.maximum(count, 1)).reshape(size, size), np.ones((2, 2)))
    picture = np.hstack([left, np.zeros((500, 20)), right]) * 1.5
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "rawvideo",
                    "-pix_fmt", "gray", "-s", "1020x500", "-i", "-", "-frames:v", "1", "FEND.png"],
                   input=np.clip(picture, 0, 255).astype(np.uint8).tobytes(), check=True)


# ------------------------------------------------- Part 2: the second list draws the same surface

def compare_with_net(net, squares):
    """Look up the height of the net at the place of every square, and compare it with the
    square's own."""
    column, row = np.clip(np.round(squares[:, :2] / 255 * WIDTH), 0, WIDTH).astype(int).T
    height_in_net = net[row, column, 2]
    order = np.random.default_rng(1).permutation(len(squares))
    for name, height in (("as sent", squares[:, 2]),
                         ("CONTROL, heights shuffled", squares[order, 2])):
        difference = np.median(np.abs(height - height_in_net))
        print(f"   {name}: likeness {likeness(height, height_in_net):.2f}, "
              f"usual difference {difference:.1f} of 255")


# ------------------------------------------------------------------ Part 3: the order, box by box

def cube_around(net):
    """Remesh puts the object into the middle of a cube, of which it fills 0.9."""
    blue = net[:WIDTH - 1, :, 2]
    low = np.array([0, 0, blue.min()])         # red and green go from 0 to 255 across the net
    high = np.array([255, 255, blue.max()])
    side = (high - low).max() / 0.9
    middle = (low + high) / 2
    print("   the middle of the cube is at red {:.1f}, green {:.1f}, blue {:.1f}; ".format(*middle)
          + f"it is {side:.0f} wide")
    return middle - side / 2, side


def all_orders():
    """
    Eight boxes can be counted in 48 ways: by which direction changes slowest, which next and which
    fastest (6 ways), and in each direction from low to high or from high to low (2 x 2 x 2).
    """
    for directions in itertools.permutations(range(3)):
        for turned in itertools.product((0, 1), repeat=3):
            yield directions, turned


def name_of(order):
    directions, turned = order
    colours = ("red", "green", "blue")
    return ", ".join(colours[d] + (" falling" if t else " rising")
                     for d, t in zip(directions, turned))


def pairs_in_one_box(boxes, how_many=1500000):
    """Pairs of squares that share the large box but lie in different small ones. The first was
    sent first."""
    chance = np.random.default_rng(1)
    first = chance.integers(0, len(boxes), how_many)
    # Half of the pairs are taken near each other in the list, because small boxes hold few squares
    half = how_many // 2
    second = np.concatenate([chance.integers(0, len(boxes), half),
                             first[half:] + chance.integers(1, 400, how_many - half)])
    second = np.minimum(second, len(boxes) - 1)
    first, second = np.minimum(first, second), np.maximum(first, second)
    share = (boxes[first] // 2 == boxes[second] // 2).all(axis=1)
    differ = (boxes[first] != boxes[second]).any(axis=1)
    return first[share & differ], second[share & differ]


def test_the_order(squares, corner, side):
    """At every halving: in which of the 48 orders of the eight boxes were the squares sent?"""
    print("   halving  pairs    best order of the eight boxes            in this order  next best")
    for halving in range(1, 8):
        boxes = np.floor((squares - corner) / side * 2 ** halving).astype(int)
        first, second = pairs_in_one_box(boxes)
        if len(first) < 5000:
            print(f"   {halving:4}     too few squares in different boxes")
            continue
        half = boxes % 2                       # 0 is the lower half of the box, 1 the upper
        shares = {}
        for order in all_orders():
            directions, turned = order
            number = sum((half[:, d] ^ t) * 4 // 2 ** i
                         for i, (d, t) in enumerate(zip(directions, turned)))
            shares[order] = np.mean(number[first] < number[second])
        ranking = sorted(shares, key=shares.get, reverse=True)
        print(f"   {halving:4}  {len(first):8,}    {name_of(ranking[0]):40s} "
              f"{shares[ranking[0]]:8.3f} {shares[ranking[1]]:12.3f}")


# ------------------------------------------------------------------ All together

def main(folder, last=19):
    colours = read_list(folder, last)
    net_frames = colours[NET_BEGINS:NET_BEGINS + NET_FRAMES]
    print("\nPART 1. The net")
    test_the_width(net_frames)
    net = join_the_net(net_frames)
    describe_the_net(net)

    rest = colours[NET_BEGINS + NET_FRAMES:]
    corners = rest[:len(rest) // 3 * 3].reshape(-1, 3, 3)
    squares = corners.mean(axis=1)             # the middle of the three corners
    print(f"\nPART 2. The second list, {len(squares):,} squares")
    compare_with_net(net, squares)
    write_the_shape(net)
    write_picture(net, squares)
    print("   wrote FEND.obj and FEND.png")

    print("\nPART 3. The order of the second list")
    corner, side = cube_around(net)
    test_the_order(squares, corner, side)
    print("   CONTROL, the same squares in random order")
    test_the_order(np.random.default_rng(1).permutation(squares), corner, side)
    print("\n\"In this order\" is the share of pairs of squares that were sent in the order "
          "named; luck\ngives 0.50. If one order wins at halving after halving, the list was made "
          "box by box. The\nboxes shrink by half each time. "
          "The last ones are as small as the errors of the video.")


def download(numbers):
    for name, sha1 in list(VIDEOS.items())[:numbers]:
        if not os.path.exists(name):
            address = ADDRESS + urllib.parse.quote(name)
            print(f"downloading {address}", flush=True)
            try:
                urllib.request.urlretrieve(address, name + ".part")
            except OSError as error:
                sys.exit(f"The download failed: {error}\n"
                         "The file can be saved by hand from there.")
            os.rename(name + ".part", name)
        with open(name, "rb") as file:
            if hashlib.sha1(file.read()).hexdigest() != sha1:
                sys.exit(f"{name} is not the file expected. Delete it and try again.")
    return "."


if __name__ == "__main__":
    words = sys.argv[1:]
    if not words or words[0] in ("-h", "--help"):
        sys.exit(__doc__)
    if not shutil.which("ffmpeg"):
        sys.exit("This program needs ffmpeg, a free program that decodes videos: "
                 "https://ffmpeg.org")
    if words == ["download"]:
        main(download(1), 1)
    elif words == ["download", "all"]:
        main(download(19))
    elif len(words) == 1 and os.path.isdir(words[0]):
        main(words[0])
    else:
        sys.exit(f"There is no folder {' '.join(words)!r}. "
                 "Run the program without a folder for help.")
