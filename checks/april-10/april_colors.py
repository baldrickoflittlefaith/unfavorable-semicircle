"""Shows that the clips of April 10, 2016, have the colors of the beginning of the series NIL, in its
order. Written to be read.

    python3 april_colors.py APRIL NIL BRILL_composite.full.png

APRIL is a folder with the clips of April 10, NIL one with clips of NIL (all, or those with numbers
under 949). The picture is the community's composite of BRILL, the YouTube series with the picture of
NIL: one pixel for each video. The files April_10_twitter_series.md, april-10.csv and clock_titles.py
must lie beside this program.

HOW. 1. Each clip of April 10 whose time of posting is known gets a place in NIL by its spoken
character alone: the longest row of characters that both series have in the same order. clock_titles.py
calculates the characters of NIL. The colors are not looked at. 2. The color of each clip is compared
with that of the NIL clip of this number, if one is saved, and with the pixel of BRILL at this place.
Two colors count as equal if red, green and blue each differ by 12 of 255 at most.

CONTROLS. The same with all places moved by 20 and by 100. Neighboring places often have similar
colors, so moving by one would tell little.

EXPECTED. 667 of the 668 clips get a place. 113 clips of NIL with numbers under 949 are saved; of
the 100 pairs that can be compared 99.0% have the same color, and of the 667 pairs with BRILL
99.4%. With the places moved it is 21 to 44% and 21 to 32%.
Needs Python 3, numpy and ffmpeg, and video_steps.py in the same folder.
"""
import os
import re
import sys

import numpy as np

from clock_titles import (FILES, M, NIL_PLACES, NIL_START, random_numbers, read_characters,
                          read_times)
from video_steps import check_files, colours, decode


def common_row(one, other):
    """The places in `other` that the characters of `one` take in the longest common row."""
    best = np.zeros((len(one) + 1, len(other) + 1), int)
    for i, character in enumerate(one):
        for k, wanted in enumerate(other):
            best[i + 1, k + 1] = (best[i, k] + 1 if character == wanted
                                  else max(best[i, k + 1], best[i + 1, k]))
    places, i, k = {}, len(one), len(other)
    while i and k:
        if one[i - 1] == other[k - 1]:
            i, k = i - 1, k - 1
            places[i] = k
        elif best[i - 1, k] >= best[i, k - 1]:
            i -= 1
        else:
            k -= 1
    return places


def colors_in(folder, wanted):
    """The color of each clip whose number is wanted: the middle one of its frames."""
    found = {}
    for name in sorted(os.listdir(folder)):
        number = re.search(r"(\d+)\.mp4$", name)
        if number and int(number[1]) in wanted:
            found[int(number[1])] = np.median(colours(os.path.join(folder, name), 9), axis=0)
    return found


def main(april, nil, picture):
    clips = read_times("April_10_twitter_series.md")
    characters = read_characters("april-10.csv")
    titles = [title for _, title in clips if title in characters]
    row = "".join(FILES[int(n / M * 36)] for n in random_numbers(NIL_START, NIL_PLACES))
    places = common_row([characters[title] for title in titles], row)
    place_of = {titles[i]: k for i, k in places.items()}
    print(f"{len(place_of)} of {len(titles)} clips have a place in NIL by their characters")
    ours, theirs = colors_in(april, place_of), colors_in(nil, range(NIL_PLACES))
    pixels = np.frombuffer(decode(picture, "-pix_fmt", "rgb24", "-f", "rawvideo"), np.uint8)
    brill = dict(enumerate(pixels.reshape(-1, 3).astype(float)))
    for name, other in ((f"{len(theirs)} clips of NIL", theirs), ("BRILL", brill)):
        print(f"compared with {name}")
        for moved in (0, 20, -20, 100, -100):
            far = [np.abs(ours[title] - other[place + moved]).max()
                   for title, place in place_of.items() if title in ours and place + moved in other]
            print(f"   {f'CONTROL, moved by {moved} places' if moved else 'at its place'}: "
                  f"{np.mean(np.array(far) <= 12):.1%} of {len(far)} clips have the same color")


if __name__ == "__main__":
    if len(sys.argv) != 4 or not (os.path.isdir(sys.argv[1]) and os.path.isdir(sys.argv[2])):
        sys.exit(__doc__)
    check_files(["April_10_twitter_series.md", "april-10.csv", sys.argv[3]])
    main(*sys.argv[1:])
