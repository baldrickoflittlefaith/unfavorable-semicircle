"""Shows that the frames of the video LOCK are the pixels of one picture. Written to be read.

    python3 lock_picture.py                downloads LOCK (43 MB)
    python3 lock_picture.py FILE           uses another copy of LOCK
    python3 lock_picture.py FILE PICTURE   compares the frames with the copy posted in 2022 as well

HOW. Each of the 49,342 frames has one flat colour and at most one small dark dot. 1. Each frame
becomes one number, its brightness. 2. In a picture a pixel usually resembles the one above it. If
a row has 197 pixels, the pixel above was shown 197 frames earlier. So every frame is compared with
the frame a fixed distance earlier, for every distance from 60 to 399. The likeness (correlation)
is 1 for identical lists and about 0 for unrelated ones. The length of a row should stand out.

CONTROL. The same frames in random order, 20 times. Flashes without a picture give no such peak.

THE NUMBER OF ROWS is the number of frames divided by the length of a row. The length is measured
here at distances of 5, 10, 20 and 30 rows, and nothing about 250 is given.

THE SPEED. If 38 pixels were sent in a second and 30 were saved, eight in 38 were lost. The frame
after a lost pixel is then two pixels further on, and should differ more from the one before it
than other frames do. Each change is compared with the mean of the 21 changes around it. This is
tried for all speeds from 30.5 to 59.5 in steps of 0.05, with 20 beginnings each, and the number
printed says by how many times its usual error the change is larger at the frames after a loss.
CONTROL: the same changes in random order, 10 times. LIMIT: speeds between these steps are not
tried. A second test takes all 1,365 ways of choosing four frames in every fifteen; the rule for
38 pixels a second is a few of them.

THE COPY OF 2022 has 250 x 250 pixels. If 38 pixels were sent in a second and 30 were saved, frame
n shows pixel 19/15 x n + 0.35, rounded down. Its CONTROLS are the picture turned by a quarter and
moved by a row. The file is the community wiki's june_22_LOCK_version.png, which is not supplied
here:
    https://github.com/ufscwiki/Unfavorable-Semicircle-Wiki/tree/main/docs

Needs Python 3, numpy and ffmpeg. It writes lock-picture.png, 197 frames to a row.

EXPECTED. The highest likeness at 197, 0.72; the middle of all distances 0.06; in random order at
most about 0.02. A row has 197.4 to 197.6 frames, which gives 249.7 to 250.0 rows. The best speed
is 38.00, at 8.0 usual errors; the next speed reaches 5.7 and random order 4.3 at most. Of the
1,365 ways the rule for 38 is the second best. Against the copy of 2022: 0.99 or more in place.

WHAT FOLLOWS. The picture has 250 rows, of which the last may be incomplete. At 38 pixels a second
the frames stand for 62,499 pixels, which is 250 x 250 less one. That the picture was exactly 250
x 250 is a conclusion from this, and agrees with the copy of 2022.
"""
import os
import shutil
import subprocess
import sys
import urllib.parse
import urllib.request
import zlib
from itertools import combinations

import numpy as np

ARCHIVE = ("https://archive.org/download/unfavorable-semicircle-archive/"
           "Unfavorable%20Semicircle%20Archive.rar/")
FIRST_CHANNEL = "Unfavorable Semicircle Archive/First Youtube/"
LOCK = ("", "\u2650LOCK.mkv", "8272544b")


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


def read_colours(video):
    """
    The middle colour of each frame, in which a small dot does not count. Frames are read one by
    one.
    """
    size = 50 * 50 * 3
    program = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-i", video, "-map", "0:v:0",
                                "-vf",
                                "scale=50:50:flags=area", "-fps_mode", "passthrough", "-f",
                                "rawvideo",
                                "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    colours = []
    while len(frame := program.stdout.read(size)) == size:
        colours.append(np.median(np.frombuffer(frame, np.uint8).reshape(-1, 3), axis=0))
    program.wait()
    return np.array(colours)


def likeness(one, other):
    return np.corrcoef(one, other)[0, 1]


def test_rows(brightness):
    distances = np.arange(60, 400)

    def all_distances(values):
        return np.array([likeness(values[d:], values[:-d]) for d in distances])

    alike = all_distances(brightness)
    best = distances[np.argmax(alike)]
    print("1. THE LENGTH OF A ROW")
    print("   " + ", ".join(f"{d}: {alike[d - 60]:.2f}" for d in (150, 190, 196, 197, 198, 205,
                                                                  250)))
    print(f"   highest at {best}, {alike.max():.2f}. The middle of all distances is "
          f"{np.median(alike):.2f}")
    chance = np.random.default_rng(1)
    control = max(all_distances(chance.permutation(brightness)).max() for _ in range(20))
    print(f"   CONTROL, 20 random orders: {control:.3f} at most, at any distance")

    # Over many rows the length can be measured more finely
    print("   measured over more rows:", end=" ")
    lengths = []
    for rows in (5, 10, 20, 30):
        near = np.arange(195 * rows, 199 * rows + 1)
        fit = near[np.argmax([likeness(brightness[d:], brightness[:-d]) for d in near])]
        lengths.append(fit / rows)
        print(f"{rows} rows {fit / rows:.2f}", end="   ")
    print(f"\n   {len(brightness):,} frames at {min(lengths):.2f} to {max(lengths):.2f} to a row "
          f"are {len(brightness) / max(lengths):.1f} to {len(brightness) / min(lengths):.1f} rows")


def after_a_loss(count, speed, begin):
    """True for each change of colour that passes over a lost pixel."""
    return np.diff(np.floor(np.arange(count) * speed / 30 + begin)) == 2


def test_speed(colours):
    count = len(colours)
    change = np.log(np.abs(np.diff(colours, axis=0)).mean(axis=1) + 1)
    change -= np.convolve(change, np.ones(21) / 21, "same")
    change[:10] = change[-10:] = 0
    change = (change - change.mean()) / change.std()
    chance = np.random.default_rng(1)
    orders = np.array([change] + [chance.permutation(change) for _ in range(10)])
    speeds = np.arange(610, 1191) / 20
    best = np.zeros((len(orders), len(speeds)))
    for k, speed in enumerate(speeds):
        for begin in np.arange(20) / 20:
            lost = np.flatnonzero(after_a_loss(count, speed, begin))
            kept = count - 1 - len(lost)
            if min(len(lost), kept) > 50:
                total = orders[:, lost].sum(axis=1)       # the changes add up to 0 altogether
                larger = total * (1 / len(lost) + 1 / kept) / np.sqrt(1 / len(lost) + 1 / kept)
                best[:, k] = np.maximum(best[:, k], larger)
    first, second = np.argsort(-best[0])[:2]
    print("\n2. THE SPEED, from the video alone")
    print(f"   {len(speeds)} speeds tried. Best {speeds[first]:.2f} pixels a second, at "
          f"{best[0, first]:.1f} usual errors; next {speeds[second]:.2f}, at "
          f"{best[0, second]:.1f}")
    print(f"   CONTROL, 10 random orders: {best[1:].max():.1f} at most, at any speed")
    print(f"   At {speeds[first]:.2f} the {count:,} frames stand for "
          f"{int((count - 1) * speeds[first] / 30 + 0.35) + 1:,} pixels; 250 x 250 = 62,500")

    phase = np.array([change[k::15].mean() for k in range(15)])
    ways = sorted(combinations(range(15), 4), key=lambda way: -phase[list(way)].sum())
    rule = {tuple(np.flatnonzero(after_a_loss(16, 38, begin)).tolist())
            for begin in np.arange(20) / 20}
    place = next(n for n, way in enumerate(ways, 1) if way in rule)
    print(f"   Of all {len(ways):,} ways to choose 4 frames in 15, one of the {len(rule)} for 38 a "
          f"second is number {place}: {ways[place - 1]}")


def test_copy(brightness, name):
    raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", name, "-f", "rawvideo",
                          "-pix_fmt",
                          "rgb24", "-"], stdout=subprocess.PIPE).stdout
    if len(raw) != 250 * 250 * 3:
        sys.exit("The copy of 2022 should have 250 x 250 pixels.")
    picture = np.frombuffer(raw, np.uint8).reshape(250, 250, 3).mean(axis=2)
    pixel = (19 * np.arange(len(brightness)) / 15 + 0.35).astype(int)
    pixel = pixel[pixel < 62500]
    seen = brightness[:len(pixel)]
    print("\n3. THE COPY OF 2022, pixel by pixel against the frames")
    print(f"   in place: {likeness(seen, picture.ravel()[pixel]):.3f}")
    print("   CONTROL, one row lower: "
          f"{likeness(seen, np.roll(picture, 1, 0).ravel()[pixel]):.3f}")
    print(f"   CONTROL, a quarter turn: {likeness(seen, np.rot90(picture).ravel()[pixel]):.3f}")
    hidden = np.setdiff1d(np.arange(62500), pixel)
    print(f"   pixels of the copy that no frame of the video shows: {len(hidden):,}")


def draw(colours):
    page = np.zeros((-(-len(colours) // 197) * 197, 3), np.uint8)
    page[:len(colours)] = np.round(colours)
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt",
                    "rgb24", "-s",
                    f"197x{len(page) // 197}", "-i", "-", "-vf", "scale=iw*3:ih*3:flags=neighbor",
                    "-frames:v", "1", "lock-picture.png"], input=page.tobytes(), check=True)
    print("\nwrote lock-picture.png. It leans a little, because a row is slightly longer than "
          "197 frames")


def main(arguments):
    if len(arguments) > 2 or "-h" in arguments or "--help" in arguments:
        sys.exit(print(__doc__))
    for name in arguments:
        if not os.path.isfile(name):
            sys.exit(f"There is no file {name!r} here. Run the program with -h for help.")
    if not shutil.which("ffmpeg"):
        sys.exit("This program needs ffmpeg, a free program that decodes videos: "
                 "https://ffmpeg.org")
    colours = read_colours(arguments[0] if arguments else fetch(*LOCK))
    print(f"{len(colours):,} frames")
    brightness = colours.mean(axis=1)
    test_rows(brightness)
    test_speed(colours)
    if len(arguments) == 2:
        test_copy(brightness, arguments[1])
    draw(colours)
    print("\nA single best distance that random order does not have shows that the frames are "
          "laid out in"
          "\nrows. What the picture shows is not decided by this program.")

if __name__ == "__main__":
    main(sys.argv[1:])
