"""Asks of each season of the original series whether its colors lie in rows. Written to be read.

    python3 season_rows.py videos.csv                  tests every season of 100 videos or more
    python3 season_rows.py videos.csv 17               tests one season
    python3 season_rows.py videos.csv picture 17 95    draws a season, here 95 videos to a row

WHAT IT SHOWS. Each video has one color. In the order of posting, the colors of seasons 4, 16 and
17 are most alike at one fixed distance, as those of a picture are at the length of its row.

HOW. In a picture a pixel usually resembles the one above it. If a row has 95 pixels, the one above
came 95 videos earlier. For every distance from 12 to 250 the average color difference of two
videos that far apart is measured. A row shows as a dip: one distance with a smaller difference
than those around it.

CONTROLS, which should have no such dip:
   shuffled    the same videos in random order
   pieces      the videos cut into pieces of six, and the pieces put in random order. Neighbors,
               which are alike because colors come in short runs, stay together here

INPUT. videos.csv, the table on this wiki with one line for each video of the first channel: its
season, its time and its color. Nothing is downloaded. clips_to_colours.py shows with real videos
that the colors in the table are right. Needs Python 3 and numpy, and Pillow for the picture.

EXPECTED. Seasons 4, 16 and 17 have a dip that no copy reaches, at 68, 99 or 100, and 95. Others
are weak or have none. That does not show that they hold no picture: videos that never appeared
break the rows.
"""
import csv
import os
import sys

import numpy as np

SHORTEST, LONGEST = 12, 250       # the distances tried
LENGTH_OF_7A = 270                # season 7 is two runs of uploads. The first has 270 videos


# ------------------------------------------------------------ The table

def read_seasons(name):
    """
    {season: its colors in the order of posting}. Of nine videos only the sound is saved. The
    table gives their color as -1. They keep their places here, without a color (nan).
    """
    with open(name, encoding="utf-8", newline="") as file:
        rows = [row for row in csv.DictReader(file) if row["series"] == "unnamed"]
    rows.sort(key=lambda row: int(row["order"]))
    seasons = {}
    for row in rows:
        colour = [int(row["r"]), int(row["g"]), int(row["b"])]
        seasons.setdefault(row["season"], []).append(colour)
    whole = seasons.pop("7")
    seasons["7a"], seasons["7b"] = whole[:LENGTH_OF_7A], whole[LENGTH_OF_7A:]
    seasons = {name: np.array(colours, float) for name, colours in seasons.items()}
    for colours in seasons.values():
        colours[colours[:, 0] < 0] = np.nan
    return seasons


# ------------------------------------------------------------ The test

def differences(colours, longest):
    """
    The average difference of two videos 1, 2, 3 ... places apart: red, green and blue added up.
    """
    return np.array([np.nanmean(np.abs(colours[distance:] - colours[:-distance]).sum(axis=1))
                     for distance in range(1, longest + 1)])


def dips(colours):
    """
    How far each distance lies below its surroundings, which are the ten distances 3 to 7 places to
    either side. The result is divided by the usual size of such ups and downs, so that seasons can
    be compared.
    """
    longest = min(LONGEST, len(colours) // 2)
    difference = differences(colours, longest + 7)
    distances = np.arange(SHORTEST, longest + 1)
    around = np.array([-7, -6, -5, -4, -3, 3, 4, 5, 6, 7])
    depth = np.array([np.median(difference[d - 1 + around]) - difference[d - 1]
                      for d in distances])
    usual = 1.4826 * np.median(np.abs(depth - np.median(depth)))
    return distances, depth / usual


def in_random_pieces(colours, length, chance):
    pieces = [colours[start:start + length] for start in range(0, len(colours), length)]
    return np.concatenate([pieces[i] for i in chance.permutation(len(pieces))])


def test_season(name, colours):
    distances, depth = dips(colours)
    best = np.argsort(-depth)[:3]
    chance = np.random.default_rng(1)
    line = f"{name:>4} {len(colours):6,}  "
    line += "  ".join(f"{distances[i]:3d} ({depth[i]:4.1f})" for i in best)
    # small seasons are quick, so they get more copies
    many = 60 if len(colours) > 2000 else 200
    as_deep = []
    for length in (1, 6):                          # pieces of one video are a complete shuffle
        copies = [dips(in_random_pieces(colours, length, chance))[1].max() for _ in range(many)]
        as_deep.append(sum(copy >= depth.max() for copy in copies))
        line += f"   {np.median(copies):4.1f} {as_deep[-1]:4d} of {many:<3d}"
        as_deep[-1] /= many
    verdict = "ROWS" if max(as_deep) == 0 else "weak" if max(as_deep) < 0.05 else "not shown"
    different = len(np.unique(colours[~np.isnan(colours[:, 0])], axis=0))
    print(f"{line}   {verdict:9}  {different:5,}", flush=True)


def test_all(seasons):
    print("The three deepest dips are given as distance (strength). For the copies: the strength "
          "of the")
    print("deepest dip in a typical copy, and how many copies have one as deep as the season.\n")
    print("season videos  deepest dips                          shuffled           pieces of six"
          "      result     colors")
    for name, colours in seasons.items():
        if len(colours) >= 100:
            test_season(name, colours)
    print("\nROWS: no copy has a dip as deep. weak: fewer than 1 copy in 20. not shown: more. "
          "With 20 seasons\nin the list, one or two can be weak by chance alone.")
    print("The last column counts the different colors. A short list of colors played again "
          "and again")
    print("would also repeat at one distance, but would have no more colors than that distance.")
    print("A distance is probably shorter than the true row, because missing videos bring rows "
          "closer.")


# ------------------------------------------------------------ The picture

def draw(name, colours, width):
    from PIL import Image
    height = -(-len(colours) // width)
    page = np.zeros((height * width, 3), np.uint8)
    page[:len(colours)] = np.nan_to_num(colours)
    picture = Image.fromarray(page.reshape(height, width, 3))
    file = f"season-{name}-{width}.png"
    picture.resize((width * 6, height * 6), Image.NEAREST).save(file)
    print(f"wrote {file}: {width} videos to a row, {height} rows, each video 6 x 6 pixels")


def main(arguments):
    if not arguments or arguments[0] in ("-h", "--help"):
        sys.exit(print(__doc__))
    if not os.path.isfile(arguments[0]):
        sys.exit(f"There is no file {arguments[0]!r} here. Run the program with -h for help.")
    seasons = read_seasons(arguments[0])
    if arguments[1:2] == ["picture"] and len(arguments) == 4 and arguments[3].isdigit():
        if arguments[2] not in seasons or int(arguments[3]) < 1:
            sys.exit("The seasons are " + ", ".join(seasons) + ", and a row needs at least one "
                                                               "video.")
        return draw(arguments[2], seasons[arguments[2]], int(arguments[3]))
    if len(arguments) == 1:
        return test_all(seasons)
    if len(arguments) == 2 and len(seasons.get(arguments[1], ())) >= 100:
        return test_all({arguments[1]: seasons[arguments[1]]})
    sys.exit("The seasons that can be tested are "
             + ", ".join(name for name in seasons if len(seasons[name]) >= 100) + ". -h gives "
                                                                                  "help.")


if __name__ == "__main__":
    main(sys.argv[1:])
