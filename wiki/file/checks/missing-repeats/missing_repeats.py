"""Shows that exact repeats are missing from the first channel. Written to be read.

    python3 missing_repeats.py videos.csv                 the black videos only
    python3 missing_repeats.py videos.csv FOLDER          also season 9

BACKGROUND. Each of these videos shows one colour with a small black dot and has one sound, usually
a voice that says a letter or a digit. Colours, dots and sounds look as if picked at random. Random
picks sometimes repeat, so some videos should be the same as an earlier one in everything.

WHAT IT SHOWS. 1. In season 11, 35 videos are pure black, so that the dot cannot be seen. They have
35 different sounds. 2. Season 9 says only 0 and 1. Of its pairs with exactly the same picture,
half should say the same. One pair does. 3. In general a sound does repeat with the same colour, so
repeats were not avoided unless the whole video was the same.

THE FILES. videos.csv is the list of all videos on this wiki, with the colour, the sound and the
address of each. FOLDER holds the 1,424 videos of season 9, somewhere in it, each with its YouTube
address in its name. They are part of the collection of the Internet Archive; tools/get_videos.py
of this project fetches them.

GIVEN. The seasons, which were made by this project from pauses between the videos.

CONTROLS. 1. As many random picks from the 37 sounds, 10,000 times. 2. The sounds of season 9 in
random order over the same pictures. 3. The sounds of each season in random order.

EXPECTED. 1. 35 sounds; random picks give about 23. 2. 124 pairs, of which 1 has the same sound and
123 have not; in random order about 62. 3. As many pairs as in random order.
Why the repeats are missing is not shown here. YouTube probably refused them.

Needs Python 3, numpy, and ffmpeg for season 9.
"""
import collections
import csv
import itertools
import os
import subprocess
import sys

import numpy as np

SOUNDS = 37                                   # 26 letters, 10 digits, the whole alphabet


def pairs_alike(groups, sounds):
    """How many pairs within the groups have the same sound."""
    return sum(count * (count - 1) // 2 for group in groups
               for count in collections.Counter(sounds[k] for k in group).values())


def black_videos(rows, random):
    black = [row for row in rows if row["season"] == "11"
             and row["r"] == row["g"] == row["b"] == "0"]
    sounds = [row["char"] for row in black]
    print(f"1. season 11: {len(black)} pure black videos, {len(set(sounds))} different sounds")
    picks = [len(set(random.integers(0, SOUNDS, len(black)))) for _ in range(10000)]
    print(f"   CONTROL, random picks: {np.median(picks):.0f} in the middle, {max(picks)} at most "
          "in 10,000 trials")


def first_picture(path):
    """The first picture of a video as it is stored, without any change."""
    return subprocess.run(["ffmpeg", "-v", "error", "-nostdin", "-threads", "1", "-i",
                           "file:" + path, "-map", "0:v:0", "-frames:v", "1", "-pix_fmt",
                           "yuv420p", "-f", "rawvideo", "-"], capture_output=True).stdout


def season_9(rows, folder, random):
    season = [row for row in rows if row["season"] == "9"]
    places = {name.rsplit(".", 1)[0][-11:]: os.path.join(where, name)
              for where, _, names in os.walk(folder) for name in names if name.endswith(".mp4")}
    there = [row for row in season if row["youtube_id"] in places]
    print(f"2. season 9: {len(there):,} of {len(season):,} videos are in the folder")
    if not there:
        return
    groups = collections.defaultdict(list)
    for k, row in enumerate(there):
        groups[first_picture(places[row["youtube_id"]])].append(k)
    groups.pop(b"", None)
    groups = [group for group in groups.values() if len(group) > 1]
    pairs = sum(len(group) * (len(group) - 1) // 2 for group in groups)
    sounds = np.array([row["char"] for row in there])
    alike = pairs_alike(groups, sounds)
    print(f"   {pairs} pairs with exactly the same picture; {alike} with the same sound too")
    for group in groups:
        for one, two in itertools.combinations(group, 2):
            if sounds[one] == sounds[two]:
                print(f"   the same: {there[one]['title']} and {there[two]['title']}")
    mixed = [pairs_alike(groups, random.permutation(sounds)) for _ in range(1000)]
    print(f"   CONTROL, sounds in random order: {np.median(mixed):.0f} in the middle, "
          f"{min(mixed)} at least in 1,000 trials")


def same_colour(rows, random):
    seasons = collections.defaultdict(list)
    for row in rows:
        if len(row["char"]) == 1 or row["char"].startswith("ABC"):
            seasons[row["season"]].append(row)
    pairs = found = mixed = 0
    for part in seasons.values():
        colours = collections.defaultdict(list)
        for k, row in enumerate(part):
            colours[row["r"], row["g"], row["b"]].append(k)
        sounds = np.array([row["char"] for row in part])
        pairs += sum(len(group) * (len(group) - 1) // 2 for group in colours.values())
        found += pairs_alike(colours.values(), sounds)
        mixed += np.mean([pairs_alike(colours.values(), random.permutation(sounds))
                          for _ in range(5)])
    print(f"3. pairs with the same colour in one season: {pairs:,}; with the same sound too: "
          f"{found:,}")
    print(f"   CONTROL, sounds in random order: {mixed:,.0f}")


def main(table, folder=None):
    with open(table, encoding="utf-8") as file:
        rows = [row for row in csv.DictReader(file) if row["series"] == "unnamed"]
    if not rows:
        sys.exit(f"{table!r} is not the list of videos.")
    random = np.random.default_rng(1)
    black_videos(rows, random)
    if folder:
        season_9(rows, folder, random)
    same_colour(rows, random)


if __name__ == "__main__":
    if len(sys.argv) not in (2, 3) or not os.path.isfile(sys.argv[1]):
        sys.exit(__doc__)
    if len(sys.argv) == 3 and not os.path.isdir(sys.argv[2]):
        sys.exit(f"There is no folder {sys.argv[2]!r}.")
    main(*sys.argv[1:])
