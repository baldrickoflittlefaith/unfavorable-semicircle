"""Finds from the colours alone where videos are missing, and tests how far that can be trusted.
Written to be read.

    python3 season_gaps.py brill_colours.csv brill       BRILL, where the missing videos are known
    python3 season_gaps.py videos.csv 17                 season 17, against scrambled copies of it
    python3 season_gaps.py videos.csv 4 92               season 4 at 92 to a row, and not 100
    python3 season_gaps.py videos.csv 17 100 whole       the whole season and not only its middle

THE IDEA. Each video is one pixel of a picture, laid out in rows. A video that never appeared moves
every pixel after it by one place, and the rows no longer agree. If a place is left empty for it,
they agree again. The program takes the videos in the order of posting. Each may take the next
place or leave up to 12 places empty first. It searches for the arrangement in which the videos are
most like the pixels above them. An empty place has a price, because otherwise gaps would be left
to fit every small irregularity. It paints nothing and changes no order.

HOW SURE IS IT? A program that may leave gaps wherever they help lines up almost anything a little.
   BRILL     The titles are numbers, so the true gaps are known. The program is not given them.
   SEASONS   Every fifth video is hidden from the search and only used for two scores afterwards.

   Row score     1 - (difference from the pixel above) / (difference from pixels beside that one).
                 0: no more like the pixel above than like those beside it. 1: a copy of it
   Shape score   the same with the blurred colours of the rows 2 to 8 above. It asks for large
                 shapes, and not only for agreement with the next row

CONTROLS for the seasons, in which no picture is left:
   turned        each row as posted is kept whole and turned round by a random amount
   pieces        the season is cut into pieces of 20 to 60 videos, put in random order
A season is above chance only if its row score is higher than that of every copy, and its shape
score higher than that of every turned copy.

EXPECTED. BRILL: 117 gaps where 116 videos are missing, and 99% of the videos within one pixel of
their place. Season 17, and season 4 at 92 to a row, lie above every copy in both scores; season 16
clearly in the row score only; seasons 5 and 7b in the shape score only; season 10 in the row score
by a hair, 0.004; seasons 6 and 9 (at 64 to a row) in neither. The stricter test on this wiki, with
the newest method, agrees on 16 and 17. There seasons 5 and 7b pass both and season 4 fails the row
score: which of the smaller seasons pass depends on the method.

INPUT. The two tables of colours from this wiki; clips_to_colours.py checks them with real videos.
GIVEN, and not found by the program: the row width (100, and 1,000 for BRILL), the price of a gap
and the scale of the differences. They were chosen by this project, for BRILL with the answer
known. This is the first and simplest of the methods described on this wiki, written anew. The
newest one learned from ordinary pictures and places the videos better, but cannot be run without
its learned weights.

Needs Python 3 and numpy, and Pillow for the picture that it writes. BRILL takes under a minute, a
season 10 to 15 minutes, because the search is made 41 times.
"""
import csv
import os
import sys

import numpy as np

# each video is compared with the average of this many rows above it.
ROWS_ABOVE = 4
ROWS_BRILL = 3                    # This wiki used 4 for the seasons and 3 for BRILL
FADE = 0.6                        # each row farther up counts this much less than the one below it
# the pixels left and right of the one above count this much of it
BESIDE = 0.3
WORST = 6.0                       # no video can be more unlike than this
NOTHING_ABOVE = 3.0               # the unlikeness of a video with only empty places above it
NEXT_GAP = 2.3                    # the price of each further empty place directly after the first
# videos used of each season, those in its middle, unless "whole" is said
MIDDLE = 1800
LISTED = "./sources/web-finds/google-sheets/nonbrill_database_2016-02-23.tsv"
COPIES = 20                       # of each control


# ------------------------------------------------------------ The tables

def read_brill(name):
    with open(name, encoding="utf-8", newline="") as file:
        rows = sorted((int(row["number"]), row) for row in csv.DictReader(file))
    numbers = np.array([number for number, _ in rows])
    colours = np.array([[int(row[c]) for c in "rgb"] for _, row in rows], float)
    return numbers[numbers < 29274], colours[numbers < 29274]


def read_season(name, wanted):
    with open(name, encoding="utf-8", newline="") as file:
        rows = [row for row in csv.DictReader(file)
                if row["series"] == "unnamed" and row["season"] == wanted.rstrip("ab")]
    import datetime
    with open(LISTED, encoding="utf-8", newline="") as file:
        listed = {row["youtube_id"]: datetime.datetime.strptime(
            row["upload_time_as_listed"][:19], "%Y-%m-%d %H:%M:%S").replace(
            tzinfo=datetime.timezone.utc).timestamp() for row in csv.DictReader(file, delimiter="\t")}
    late = 4 if wanted in ("15", "16", "17") else 6

    def clocks(row):
        stored, public = int(row["time_utc_epoch"]), listed[row["youtube_id"]]
        return min(stored, public - late), stored, public
    rows.sort(key=clocks)
    if wanted.startswith("7"):
        rows = rows[270:] if wanted == "7b" else rows[:270]
    return np.array([[int(row[c]) for c in "rgb"] for row in rows if row["r"] != "-1"], float)


# ------------------------------------------------------------ The search

def place_videos(colours, width, scale, first_gap, most_in_a_row, most_gaps, hidden=None,
                 rows_above=ROWS_ABOVE):
    """
    Returns the place of every video on the page. The search keeps, for every possible number of
    gaps so far, the best arrangement with that number, and the last rows of its page. It goes
    through the videos one by one and extends all arrangements at once (dynamic programming). None
    is given up early to save time: the right one may look poor at first, and an earlier version of
    this program lost it that way.
    """
    colours = (colours / np.sqrt(scale)).astype(np.float32)
    hidden = np.zeros(len(colours), bool) if hidden is None else hidden
    price = np.r_[0, first_gap + NEXT_GAP * np.arange(most_in_a_row)]

    above, weight = [], []                           # which places above count, and how much
    for row in range(1, rows_above + 1):
        for side in (-1, 0, 1):
            above.append(-row * width + side)
            weight.append(FADE ** (row - 1) * (BESIDE if side else 1))
    above, weight = np.array(above), np.array(weight, np.float32)

    states = most_gaps + 1                           # state 7: seven gaps so far
    # places remembered for each state, used in a circle
    kept = (rows_above + 1) * width
    page = np.zeros((states, kept, 3), np.float32)
    filled = np.zeros((states, kept), np.float32)
    total = np.full(states, np.inf)
    total[0] = 0
    chosen = np.zeros((len(colours), states), np.int8)
    for video, colour in enumerate(colours):
        # Every state can be reached from the states with 0, 1, 2 ... gaps fewer
        reach = np.full((len(price), states), np.inf)
        for gaps, cost in enumerate(price):
            reach[gaps, gaps:] = total[:states - gaps] + cost
        gaps, state = np.nonzero(np.isfinite(reach))
        before = state - gaps
        places = (video + state[:, None] + above) % kept
        if hidden[video]:
            unlike = 0.0
        else:
            share = filled[before[:, None], places] * weight
            strength = share.sum(axis=1)
            pattern = (share[:, :, None] * page[before[:, None], places]).sum(axis=1)
            pattern /= np.maximum(strength, 1e-6)[:, None]
            unlike = np.minimum(((colour - pattern) ** 2).sum(axis=1), WORST)
            unlike = np.where(strength > 0, unlike, NOTHING_ABOVE)
        result = reach[gaps, state] + unlike

        # Of all ways to reach a state the best is kept
        order = np.lexsort((result, state))
        first = np.r_[True, np.diff(state[order]) > 0]
        state, gaps, result = state[order][first], gaps[order][first], result[order][first]
        total = np.full(states, np.inf)
        total[state] = result
        chosen[video, state] = gaps

        # A state reached with new gaps takes over the page of the state that it came from
        moved = gaps > 0
        page[state[moved]] = page[(state - gaps)[moved]]
        filled[state[moved]] = filled[(state - gaps)[moved]]
        for back in range(1, len(price)):
            empty = gaps >= back
            filled[state[empty], (video + state[empty] - back) % kept] = 0
        page[state, (video + state) % kept] = colour
        filled[state, (video + state) % kept] = 0 if hidden[video] else 1

    # the best at the end, followed back to the start
    state = int(np.argmin(total))
    gaps_so_far = np.zeros(len(colours), int)
    for video in range(len(colours) - 1, -1, -1):
        gaps_so_far[video] = state
        state -= int(chosen[video, state])
    return np.arange(len(colours)) + gaps_so_far


def spread(colours):
    """
    Half the average squared distance of the colours from their mean, a natural scale of
    difference.
    """
    return ((colours - colours.mean(axis=0)) ** 2).sum(axis=1).mean() / 2


# ------------------------------------------------------------ The check on BRILL

def check_brill(name):
    numbers, colours = read_brill(name)
    truth = numbers - np.arange(len(numbers))        # how many videos are missing before each one
    print(f"BRILL: {len(numbers):,} videos up to number {numbers[-1]}. Missing: {truth[-1]}")
    places = place_videos(colours, 1000, 0.05 * spread(colours), 5.6, 4, 169,
                          rows_above=ROWS_BRILL)
    found = places - np.arange(len(places))
    print(f"   gaps found from the colours alone: {found[-1]}")
    print("   videos within one pixel of their true place: "
          f"{np.mean(np.abs(found - truth) <= 1):.1%}")
    print(f"   CONTROL, no gaps left:                       {np.mean(np.abs(truth) <= 1):.1%}")
    true_gaps = np.repeat(numbers[1:], np.diff(truth))
    near = np.repeat(numbers[1:], np.diff(found))
    chance = np.random.default_rng(1)
    random = [np.mean([np.min(np.abs(chance.integers(0, numbers[-1], len(near)) - gap)) <= 25
                       for gap in true_gaps]) for _ in range(20)]
    hits = np.mean([np.min(np.abs(near - gap)) <= 25 for gap in true_gaps])
    print(f"   missing videos with a gap within 25 places:  {hits:.0%}")
    print(f"   CONTROL, as many gaps at random places:      {np.mean(random):.0%}")
    print("\nThe picture is repaired well, but which single video is missing is known only "
          "roughly.")


# ------------------------------------------------------------ The seasons

def score(colours, places, width, hidden):
    """
    How much closer the hidden videos are to the pixel above than to those 6 to 12 columns beside
    it.
    """
    page = np.full((places[-1] + width + 1, 3), np.nan)
    page[places] = colours
    here = np.flatnonzero(hidden & (places >= width + 12))
    above = np.abs(colours[here] - page[places[here] - width]).sum(axis=1)
    beside = [np.abs(colours[here] - page[places[here] - width + side]).sum(axis=1)
              for side in (*range(-12, -5), *range(6, 13))]
    beside = np.ma.masked_invalid(beside).mean(axis=0).filled(np.nan)
    both = ~np.isnan(above) & ~np.isnan(beside)
    return 1 - above[both].sum() / beside[both].sum()


def shape_score(colours, places, width, hidden):
    """
    The same for large shapes: against the blurred colours of the videos seen, 2 to 8 rows above.
    """
    distance = np.arange(-12, 13)
    blur = np.exp(-0.5 * (distance / 4) ** 2)
    # empty places before the first and after the last
    room = 40
    page = np.zeros((places[-1] + 1 + 2 * room, 3))
    filled = np.zeros(len(page))
    page[places[~hidden] + room] = colours[~hidden]
    filled[places[~hidden] + room] = 1
    amount = np.convolve(filled, blur, "same")
    blurred = np.stack([np.convolve(page[:, c], blur, "same") for c in range(3)], axis=1)
    blurred /= np.maximum(amount, 1e-9)[:, None]
    blurred[amount < blur.sum() / 4] = np.nan        # too few videos nearby

    here, near, far = np.flatnonzero(hidden), 0.0, 0.0
    for rows in range(2, 9):
        def difference(side):
            place = places[here] - rows * width + side + room
            result = np.full(len(here), np.nan)
            inside = (place >= room) & (place < len(page) - room)
            result[inside] = np.abs(colours[here[inside]] - blurred[place[inside]]).sum(axis=1)
            return result
        above = difference(0)
        beside = np.mean([difference(side) for side in (-30, -20, 20, 30)], axis=0)
        both = ~np.isnan(above) & ~np.isnan(beside)
        near, far = near + above[both].sum(), far + beside[both].sum()
    return 1 - near / far


def turned(colours, width, chance):
    rows = [colours[start:start + width] for start in range(0, len(colours), width)]
    return np.concatenate([np.roll(row, chance.integers(len(row)), axis=0) for row in rows])


def in_pieces(colours, width, chance):
    pieces, start = [], 0
    while start < len(colours):
        length = chance.integers(20, 61)
        pieces.append(colours[start:start + length])
        start += length
    return np.concatenate([pieces[i] for i in chance.permutation(len(pieces))])


def line_up(name, colours, width):
    """Places the videos with a fifth of them hidden, and returns the places and the score."""
    hidden = np.arange(len(colours)) % 5 == 2
    share, first_gap = (0.15, 3.6) if name == "17" else (0.3, 3.6 if name == "16" else 1.8)
    places = place_videos(colours, width, share * spread(colours), first_gap, 12, 1199, hidden)
    return (places, score(colours, places, width, hidden),
            shape_score(colours, places, width, hidden))


def test_season(name, colours, width, whole):
    start = 0 if whole else max(0, (len(colours) - MIDDLE) // 2)
    part = colours[start:len(colours) if whole else start + MIDDLE]
    hidden = np.arange(len(part)) % 5 == 2
    print(f"season {name}, videos {start + 1} to {start + len(part)} of {len(colours)}, {width} "
          "to a row")
    places, true_rows, true_shapes = line_up(name, part, width)
    print(f"   {'':28} row score         shape score")
    print(f"   {'as posted, no gaps left':28} "
          f"{score(part, np.arange(len(part)), width, hidden):6.3f}")
    print(f"   {'as posted, gaps left':28} {true_rows:6.3f}           {true_shapes:6.3f}          "
          f" {places[-1] + 1 - len(places)} empty places", flush=True)
    chance, rows, shapes = np.random.default_rng(1), [], []
    for title, scramble in (("turned", turned), ("pieces", in_pieces)):
        results = [line_up(name, scramble(part, width, chance), width)[1:] for _ in range(COPIES)]
        rows.append([one for one, _ in results])
        shapes.append([two for _, two in results])
        print(f"   {f'CONTROL {title}, gaps left':28} {min(rows[-1]):6.3f} to "
              f"{max(rows[-1]):.3f}   "
              f"{min(shapes[-1]):6.3f} to {max(shapes[-1]):.3f}    of {COPIES} copies, "
              f"{sum(one >= true_rows for one in rows[-1])} and "
              f"{sum(two >= true_shapes for two in shapes[-1])} are as high", flush=True)
    draw(name, part, places, width)
    explain(true_rows - max(rows[0] + rows[1]), true_shapes - max(shapes[0]))


def explain(rows_lead, shapes_lead):
    """`rows_lead` and `shapes_lead`: how far the season lies above the best copy, or below it."""
    print()
    if rows_lead > 0:
        print(f"ROWS: the season scores higher than every copy, by {rows_lead:.3f}.")
    else:
        print("ROWS: a copy without a picture scores as high. Rows are not shown by this test.")
    if shapes_lead > 0:
        print(f"SHAPES: the season scores higher than every turned copy, by {shapes_lead:.3f}.")
    else:
        print("SHAPES: a copy with turned rows does as well. Large shapes are not shown.")
    print(f"A season without a picture comes out above all {2 * COPIES} copies in 1 of "
          f"{2 * COPIES + 1} cases, so a narrow lead\nproves little, above all if several seasons "
          "are tried. A failure does not show that there\nis no picture. No result here shows the "
          "true width, the exact gaps or the subject.")


def draw(name, colours, places, width):
    from PIL import Image
    side_by_side = []
    height = places[-1] // width + 1
    for where in (np.arange(len(colours)), places):
        page = np.zeros((height * width, 3), np.uint8) + np.uint8([255, 0, 255])
        page[where] = colours
        page[where[-1] + 1:] = 0
        side_by_side += [page.reshape(height, width, 3), np.zeros((height, 4, 3), np.uint8)]
    picture = Image.fromarray(np.concatenate(side_by_side[:-1], axis=1))
    file = f"season-{name}-gaps.png"
    picture.resize((picture.width * 5, picture.height * 5), Image.NEAREST).save(file)
    print(f"   wrote {file}: left as posted, right with the empty places in pink")


def main(arguments):
    if len(arguments) not in (2, 3, 4) or arguments[0] in ("-h", "--help"):
        sys.exit(print(__doc__))
    if not os.path.isfile(arguments[0]):
        sys.exit(f"There is no file {arguments[0]!r} here. Run the program without a file name "
                 "for help.")
    if arguments[1] == "brill":
        return check_brill(arguments[0])
    colours = read_season(arguments[0], arguments[1])
    width = int(arguments[2]) if len(arguments) > 2 and arguments[2].isdigit() else 100
    if len(colours) < 5 * width or width < 30:
        sys.exit("The season needs at least five rows, of 30 videos or more. Seasons 4, 5, 6, "
                 "7b, 9, 10, "
                 "16 and 17 are long enough at 100.")
    test_season(arguments[1], colours, width, arguments[-1] == "whole")


if __name__ == "__main__":
    main(sys.argv[1:])
