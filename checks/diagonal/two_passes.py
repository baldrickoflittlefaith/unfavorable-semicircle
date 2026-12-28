"""Shows that the list of triangles in DIAGONAL runs over its surface twice in the same order.
Written to be read.

    python3 two_passes.py VIDEO        the video DIAGONAL, if it is in the folder
    python3 two_passes.py download     fetches it (5 MB) from the Internet Archive first

THE IDEA. Three frames are the three corners of a triangle; red, green and blue are places in
space. (The program shared_sides.py shows this.) If the list went over the surface once, it would
come to each region once. If it goes over it twice, each region is met a second time, much later
in the list, and the second time in the same order.

THE TEST. The list is cut in two at some place. Each triangle of the first part looks for the
triangle of the second part that is nearest in space. If the two parts cover the surface in the
same order, a triangle at one third of the first part finds its neighbour at one third of the
second part. The program counts how often this is true within 3% of the length of the part. It
tries 138 places for the cut and is not told which one is right.

THE CONTROLS. The second part is read backwards; and all cuts far from the best one.

EXPECTED. The best cut lies after about 2,700 of the 14,700 triangles, with 76%. Backwards: 4%.
Cuts far from it: 9% usually and 19% at most. A finer method on the wiki places the cut after
2,613.

WHAT IT MEANS. A 3D program that cuts larger faces into triangles writes such a list: one
triangle stays at the place of each face, and the others follow at the end. The test shows the two
passes, not the program.

Writes two-passes.png: across, the place of a triangle in the list; up, the place of the triangle
nearest to it among all that come more than 60 places later. The second pass is the slanting line.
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

ADDRESS = "https://archive.org/download/unfavorablesemicircle_201912/youtube2/"
DIAGONAL = "\u2650DIAGONAL-9m3XuGbURi4.webm"
SHA1 = "b623fa7541adc0552612c5d6395807ab02ace170"  # the checksum that the Internet Archive states
NEAR = 0.03  # "the same place": within 3% of the length of a part
NEIGHBOURS = 60  # the triangles just before and after are near in any list


def middles_of_triangles(video):
    """One colour for each frame, the average of the whole picture; then the average of every
    three frames."""
    pixels = subprocess.run(
        [
            "ffmpeg",
            "-nostdin",
            "-v",
            "error",
            "-i",
            video,
            "-map",
            "0:v:0",
            "-fps_mode",
            "passthrough",
            "-vf",
            "scale=8:8:flags=area+accurate_rnd+full_chroma_int",
            "-pix_fmt",
            "rgb24",
            "-f",
            "rawvideo",
            "-",
        ],
        stdout=subprocess.PIPE,
    ).stdout
    if not pixels:
        sys.exit(f"ffmpeg could not read {video!r}.")
    colours = np.frombuffer(pixels, np.uint8).reshape(-1, 64, 3).mean(axis=1, dtype=np.float32)
    print(f"{len(colours):,} frames, {len(colours) // 3:,} triangles")
    return colours[: len(colours) // 3 * 3].reshape(-1, 3, 3).mean(axis=1)


def nearest_later_triangles(middles, begins):
    """For each triangle and each place in `begins`: which triangle from that place on is nearest
    in space? One row for each triangle, one column for each place. -1 if the triangle does not
    lie before the place."""
    count = len(middles)
    nearest = np.full((count, len(begins)), -1)
    partner = np.full(count, -1)  # nearest of all that come NEIGHBOURS later
    for k in range(count - NEIGHBOURS - 1):
        apart = ((middles - middles[k]) ** 2).sum(axis=1)
        partner[k] = k + NEIGHBOURS + 1 + apart[k + NEIGHBOURS + 1 :].argmin()
        # Going from the end of the list to its start, the best so far is noted at every place
        from_end = apart[::-1]
        best = np.minimum.accumulate(from_end)
        place_of_best = np.maximum.accumulate(np.where(from_end == best, np.arange(count), 0))
        later = begins > k + NEIGHBOURS
        nearest[k, later] = count - 1 - place_of_best[count - 1 - begins[later]]
    return nearest, partner


def same_order(nearest, cut, count, backwards=False):
    """Share of the triangles of the first part whose neighbour stands at the same place of the
    second part."""
    first = np.flatnonzero(nearest >= 0)
    one = first / cut
    other = (nearest[first] - cut) / (count - cut)
    if backwards:
        other = 1 - other
    return np.mean(np.abs(one - other) < NEAR)


def write_picture(partner, size=700):
    count = len(partner)
    known = np.flatnonzero(partner >= 0)
    picture = np.full((size, size), 12, np.uint8)
    picture[size - 1 - partner[known] * size // count, known * size // count] = 255
    subprocess.run(
        [
            "ffmpeg",
            "-nostdin",
            "-v",
            "error",
            "-y",
            "-f",
            "rawvideo",
            "-pix_fmt",
            "gray",
            "-s",
            f"{size}x{size}",
            "-i",
            "-",
            "-frames:v",
            "1",
            "two-passes.png",
        ],
        input=picture.tobytes(),
        check=True,
    )


def main(video):
    middles = middles_of_triangles(video)
    count = len(middles)
    cuts = np.arange(500, count - 400, 100)
    nearest, partner = nearest_later_triangles(middles, cuts)
    share = np.array([same_order(nearest[:, i], cut, count) for i, cut in enumerate(cuts)])
    best = share.argmax()
    print(
        f"\nbest cut after {cuts[best]:,} triangles: {share[best]:.0%} find their "
        "neighbour at the same place"
    )
    print(
        "the cuts beside it:",
        ", ".join(f"{cuts[i]:,}: {share[i]:.0%}" for i in range(best - 3, best + 4) if i != best),
    )
    print(
        "CONTROL, second part backwards: "
        f"{same_order(nearest[:, best], cuts[best], count, True):.0%}"
    )
    far = np.abs(cuts - cuts[best]) > 1000
    print(
        f"CONTROL, cuts more than 1,000 away: {np.median(share[far]):.0%} usually, "
        f"{share[far].max():.0%} at most"
    )
    write_picture(partner)
    print("wrote two-passes.png")
    print(
        "\nOne cut far above all others, and only forwards:\n"
        "the list covers the surface twice in one order."
    )


def download():
    if not os.path.exists(DIAGONAL):
        address = ADDRESS + urllib.parse.quote(DIAGONAL)
        print("downloading", address, flush=True)
        try:
            urllib.request.urlretrieve(address, DIAGONAL + ".part")
        except OSError as error:
            sys.exit(f"The download failed: {error}\nThe file can be saved by hand from there.")
        os.rename(DIAGONAL + ".part", DIAGONAL)
    with open(DIAGONAL, "rb") as file:
        if hashlib.file_digest(file, "sha1").hexdigest() != SHA1:
            sys.exit(f"{DIAGONAL} is not the file expected. Delete it and try again.")
    return DIAGONAL


if __name__ == "__main__":
    words = sys.argv[1:]
    if len(words) != 1 or words[0] in ("-h", "--help"):
        sys.exit(print(__doc__))
    if not shutil.which("ffmpeg"):
        sys.exit(
            "This program needs ffmpeg, a free program that decodes videos: https://ffmpeg.org"
        )
    if words[0] != "download" and not os.path.isfile(words[0]):
        sys.exit(
            f"There is no file {words[0]!r} here. Run the program without words for help."
        )
    main(download() if words[0] == "download" else words[0])
