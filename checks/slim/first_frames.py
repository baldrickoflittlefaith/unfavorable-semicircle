"""Tests whether each video of SLIM and FEND begins with two frames too many. Written to be read.

    python3 first_frames.py SLIM "SLIM 0" "SLIM 1" "SLIM 2" "SLIM 3"
    python3 first_frames.py FEND "FEND 0" "FEND 1" ... "FEND 19"

with the full names that the files have. A question mark is printed for a corner that no other frame
of the passage shows. SLIM also needs slim_surface.obj from the same page.

THE BACKGROUND. Every frame is one plain color, a corner of a small square. Three frames in a row
are three corners of one square, here called a, b and c. SLIM holds one list of 14,130 frames about
six times, FEND a list that runs through all twenty videos.

SLIM. By slim_surface.obj it is known which frames show the same corner. slim_surface.py tests this
file. So the program can say which corner each of the first five frames shows: it compares the frame
with all others of the corners a, b and c of the square that the list requires, within the same
passage through the list. Expected by the finding: c, a, b, b, c. A list without additional frames
would give a, b, c and then the corners of the next square. CONTROL: the frames are compared with
the corners of 4,000 other squares in the same way.

FEND. In its list the next square is often far away, and the color jumps. Jumps must then fall on
every third frame. The program counts them by their place in the list, once with two frames left
out at the start of each video and once with none, one, three or four. Only the right number makes
the jumps of all videos fall on the same place of the three. Each video holds 50,000 frames of the
list, which is no multiple of three, so the place would change from video to video otherwise.

EXPECTED. SLIM: c, a, b, b, c in all four videos (in SLIM 0 the a cannot be checked). The frames 0
to 2 lie 3 levels from the required corners in the middle case, 13 at most; other squares 33, the
best of 3,995 5.0. FEND: with two frames left out, the first of the three places is the commonest
in all 13 videos that have jumps, and with none, one, three or four in no video.

LIMIT. For FEND the places say that the number of additional frames is two, or two and a multiple of
three. Most jumps lie in the videos FEND 0 and 1; many of the others have one or none.

Needs Python 3, numpy, ffmpeg, and video_steps.py in the same folder.
"""
import os
import sys
from collections import Counter

import numpy as np

from video_steps import check_files, colours

SURFACE = "slim_surface.obj"
ROUND = 14130                                          # frames of SLIM's list
IN_A_VIDEO = {"SLIM": 21600, "FEND": 50000}            # frames of the list
JUMP = 60                                              # levels
SENT = [0, 1, 3]                                       # corners of a square in SURFACE that are sent


def read_corners():
    """Which corner of the surface each of the 14,130 frames shows."""
    if not os.path.isfile(SURFACE):
        sys.exit(f"{SURFACE} is not in this folder. It is on the page SLIM of the wiki.")
    with open(SURFACE, encoding="utf-8") as file:
        faces = [line.split()[1:] for line in file if line.startswith("f ")]
    return (np.array(faces, int) - 1)[:, SENT].ravel()


def test_slim(videos):
    corner_at = read_corners()
    films = [colours(name) for name in videos]
    count = IN_A_VIDEO["SLIM"]
    listed = np.concatenate([film[2:2 + count] for film in films])
    chance = np.random.default_rng(1)
    print("            which corner of the first square, and how far from its other frames")
    read, apart, others = [], [], []
    for number, film in enumerate(films):
        begin = number * count
        lap = begin // ROUND
        places = np.arange(lap * ROUND, min((lap + 1) * ROUND, len(listed)))
        # The list's own frames of the start are left out, so that no frame is compared with itself
        places = places[(places < begin) | (places >= begin + 3)]
        shown = corner_at[places % ROUND]

        def distance(colour, corner):
            same = places[shown == corner]
            return np.abs(listed[same] - colour).max(axis=1).min() if len(same) else np.nan

        first = corner_at[(begin + np.arange(3)) % ROUND]
        word = ""
        for frame in range(5):
            three = [distance(film[frame], corner) for corner in first]
            required = three["abc".index("cabbc"[frame])]
            word += "?" if np.isnan(required) else "abc"[int(np.nanargmin(three))]
            if frame < 3 and np.isfinite(required):
                apart.append(required)
        for square in chance.integers(0, ROUND // 3, 1000):
            if np.isin(corner_at[3 * square:3 * square + 3], first).any():
                continue                               # it touches the first square
            three = [distance(film[frame], corner_at[3 * square + k])
                     for frame, k in enumerate((2, 0, 1))]
            if np.all(np.isfinite(three)):
                others.append(np.mean(three))
        read.append(word)
        print(f"   SLIM {number}   {word[0]}, {', '.join(word[1:])}")
    print(f"   frames 0 to 2 lie {np.median(apart):.1f} levels from the required corner in the "
          f"middle case, {max(apart):.0f} at most ({len(apart)} of 12 can be compared)")
    print(f"   CONTROL, {len(others):,} other squares: {np.median(others):.0f} levels on average in "
          f"the middle case; best {min(others):.1f}")


def test_fend(videos):
    count = IN_A_VIDEO["FEND"]
    films = [colours(name) for name in videos]
    jumps = [np.flatnonzero(np.abs(np.diff(film, axis=0)).max(axis=1) > JUMP) + 1
             for film in films]
    print(f"   {sum(map(len, jumps)):,} jumps of more than {JUMP} levels; in the videos 0 to 19: "
          + " ".join(str(len(places)) for places in jumps))
    print("   frames left out   jumps at the three places    videos with a jump whose commonest "
          "place is\n   at each start                                  the first of the three")
    for extra in range(5):
        total, agree, some = Counter(), 0, 0
        for number, places in enumerate(jumps):
            place = Counter(((count * number + places - extra) % 3).tolist())
            total += place
            if place:
                some += 1
                agree += place[0] == max(place.values())
        print(f"   {extra}                 {' '.join(f'{total[k]:5d}' for k in range(3))}"
              f"            {agree} of {some}")


if __name__ == "__main__":
    kind, names = (sys.argv[1], sys.argv[2:]) if len(sys.argv) > 2 else ("", [])
    if (kind, len(names)) not in (("SLIM", 4), ("FEND", 20)):
        sys.exit(__doc__)
    check_files(names)
    (test_slim if kind == "SLIM" else test_fend)(names)
