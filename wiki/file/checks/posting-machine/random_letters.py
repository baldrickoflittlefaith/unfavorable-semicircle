"""Shows that a random number generator chose the letters of five Twitter series. Written to be
read.

    python3 random_letters.py nil.txt          NIL, 30,009 letters and digits
    python3 random_letters.py nil.txt search   the same, and searches the starting number (minutes)
    python3 random_letters.py point.txt        likewise lee.csv, el.csv and ria.csv

The files are lists of the characters spoken in the clips. They are offered beside this program.
nil.txt and point.txt are transcripts by tomasfra, saved in 2016 and 2017. For them an "entry" is what
the transcript says of a clip, and not the clip itself. The three other lists were made by this
project from saved clips. The program downloads nothing. It needs Python 3 and numpy.

THE IDEA. A computer has no real chance. A "random number generator" is a calculation whose
results only look irregular: it begins with one whole number, the starting number, and the same
start always gives the same results. The generator tested here is the one in .NET, Microsoft's
platform for Windows programs. To choose one of 36 sound files, a program takes the next number
between 0 and 1, multiplies it by 36 and drops the fraction.

TEST 1 needs no starting number. In this generator each number is the one 55 places before it
minus the one 34 places before it (plus 1 if that is below 0). So the letters themselves must obey
this rule. TEST 2 calculates the whole series from its starting number and compares it with every
clip. THE SEARCH shows where the starting number comes from: .NET takes the time since the
computer was switched on, in steps of 1/64 second. All 137 million such steps are tried on the
first 14 characters.

GIVEN. For TEST 2, the starting numbers found by this project, and the order of the sound files: 0
to 9, then A to Z. EL and RIA have one more file between P and Q. Its sound is unknown, and it is
written "?".

EXPECTED for NIL: both tests agree at every entry. The controls agree at 5.6% and 2.7%, about as
often as chance gives. One saved clip of NIL, NIL 1, differs from its entry and from the calculation
(F instead of 5). This program does not see it, because it reads the transcript.
"""
import csv
import os
import sys

import numpy as np

FILES_36 = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
FILES_37 = "0123456789ABCDEFGHIJKLMNOP?QRSTUVWXYZ"
# the name of the list: its starting number and its sound files, in order
SERIES = {
    "nil": (205360484, FILES_36),
    "point": (74861000, FILES_36),
    "lee": (260636531, FILES_36),
    "el": (292334500, FILES_37),
    "ria": (194592234, FILES_37),
}
# the generator counts in whole numbers from 0 to M and divides by M
M = 2147483647
TICK = 15.625                    # milliseconds in one step of the Windows clock (1/64 second)


# ------------------------------------------------------------------ The lists

def read_list(name):
    """{number of the clip: number of its sound file}. Clips that nobody could read are left out.
    """
    files = SERIES[series_name(name)][1]
    if name.endswith(".csv"):
        with open(name, encoding="utf-8", newline="") as file:
            characters = {int(row["number"]): row["transcript"] for row in csv.DictReader(file)}
    else:
        with open(name, encoding="utf-8") as file:
            characters = dict(enumerate(file.read().strip()))
    return {number: files.index(character) for number, character in characters.items()
            if len(character) == 1 and character in files}


def series_name(name):
    return os.path.splitext(os.path.basename(name))[0].lower()


# ------------------------------------------------------------------ The generator of .NET

def wrap(number):
    """.NET counts in 32 bits. A result that is too large or too small runs over to the other end.
    """
    return (number + 2 ** 31) % 2 ** 32 - 2 ** 31


def subtract(one, other):
    difference = wrap(one - other)
    return np.where(difference < 0, wrap(difference + M), difference)


def first_55_numbers(starting_numbers):
    """The 55 numbers with which the generator begins. Works for many starting numbers at once."""
    table = np.zeros((56, len(starting_numbers)), np.int64)          # row 0 is not used
    current = wrap(161803398 - starting_numbers)
    table[55] = current
    following = np.ones(len(starting_numbers), np.int64)
    for i in range(1, 55):
        place = 21 * i % 55
        table[place] = following
        following = subtract(current, following)
        current = table[place]
    for _ in range(4):                                               # four rounds of mixing
        for i in range(1, 56):
            table[i] = subtract(table[i], table[1 + (i + 30) % 55])
    return table[1:]


def generate(starting_number, how_many, sound_files):
    """The numbers of the sound files that the generator chooses, one after another."""
    row = [int(number) for number in first_55_numbers(np.array([starting_number]))[:, 0]]
    for _ in range(how_many):
        row.append(int(subtract(row[-55], row[-34])))                # the rule of the generator
    return [int(number / M * sound_files) for number in row[55:]]


# ---------------------------------------------------- Test 1: the rule, without a starting number

def obeys(clips, sound_files, far=55, near=34):
    """A letter shows the number of its file only, without the fraction that was dropped. So the
    file must be the difference of the two earlier ones, or one less. Returns how often this
    holds, and of how many.
    """
    holds = total = 0
    for number, file in clips.items():
        if number - far in clips and number - near in clips:
            difference = clips[number - far] - clips[number - near]
            holds += file in (difference % sound_files, (difference - 1) % sound_files)
            total += 1
    return holds, total


def shuffled(clips):
    order = np.random.default_rng(1).permutation(list(clips.values()))
    return dict(zip(clips, (int(file) for file in order)))


def test_the_rule(clips, sound_files):
    print("1. THE RULE. Is each letter the one 55 places back minus the one 34 places back?")
    lines = [("as posted", obeys(clips, sound_files)),
             ("CONTROL, the same letters shuffled", obeys(shuffled(clips), sound_files))]
    lines += [(f"CONTROL, {far} and {near} places back", obeys(clips, sound_files, far, near))
              for far, near in ((54, 34), (56, 34), (55, 33), (55, 35))]
    for name, (holds, total) in lines:
        print(f"   {name}: yes at {holds:,} of {total:,} places ({holds / total:.1%})")
    print(f"   luck alone gives 2 in {sound_files}, or {2 / sound_files:.1%}")


# ------------------------------------------------------------------ Test 2: the whole series

def agreement(clips, chosen, moved=0):
    return sum(chosen[number + moved] == file for number, file in clips.items())


def test_the_series(clips, start, files):
    print(f"\n2. THE SERIES, calculated from the starting number {start}")
    length = max(clips) + 2
    chosen = generate(start, length, len(files))
    first = min(clips)
    print(f"   60 characters from number {first} on. - is a number without an entry")
    print("      calculated:", "".join(files[file] for file in chosen[first:first + 60]))
    print("      listed    :",
          "".join(files[clips[n]] if n in clips else "-" for n in range(first, first + 60)))
    lines = [("entry by entry", agreement(clips, chosen)),
             ("CONTROL, moved by one place", agreement(clips, chosen, moved=1)),
             ("CONTROL, the starting number one higher",
              agreement(clips, generate(start + 1, length, len(files))))]
    for name, count in lines:
        print(f"   {name}: {count:,} of {len(clips):,} agree ({count / len(clips):.1%})")
    print(f"   luck alone gives 1 in {len(files)}, or {1 / len(files):.1%}")
    differing = [n for n, file in clips.items() if chosen[n] != file]
    if differing:
        print("   the numbers of the entries that differ:", *differing[:10])


def show_the_clock(start):
    """Does the starting number lie on a step of the Windows clock? By luck 1 number in 16 does."""
    steps = int(np.ceil(start / TICK))
    print(f"\n   As milliseconds, {start} is {start / 3600000:.1f} hours. "
          f"Step {steps:,} of the clock is at"
          f"\n   {steps * TICK} ms, which without its fraction is {int(steps * TICK)}."
          "\n   If the two are equal, the clock can have given the starting number. "
          "By chance\n   1 number in 16 would do.")


# ------------------------------------------------------------------ The search

def search(clips, sound_files):
    """Try every step of the Windows clock, up to 2,147,483,647 milliseconds or 24.9 days."""
    print("\n3. THE SEARCH. Which steps of the clock give the first 14 characters?")
    known = [(number, file) for number, file in sorted(clips.items()) if number < 34][:14]
    if len(known) < 14:
        sys.exit("   too few of the first 34 clips are held, "
                 "so this list cannot be searched in this way")
    how_many, at_once, found = int(M / TICK), 200000, []
    for first in range(0, how_many, at_once):
        steps = np.arange(first, min(first + at_once, how_many))
        starts = (steps * TICK).astype(np.int64)
        table = first_55_numbers(starts)
        possible = np.ones(len(starts), bool)
        for number, file in known:           # the first 34 numbers come from the table alone
            chosen = subtract(table[number], table[number + 21]) / M * sound_files
            possible &= chosen.astype(int) == file
        found += [int(start) for start in starts[possible]]
        if first % (at_once * 100) == 0:
            print(f"   {first:,} of {how_many:,} tried", flush=True)
    chance = how_many / sound_files ** 14
    print(f"   found: {found}. By luck alone {chance:.0e} would be expected.")


# ------------------------------------------------------------------ All together

def main(name, with_search):
    clips = read_list(name)
    start, files = SERIES[series_name(name)]
    print(f"{series_name(name).upper()}: {len(clips):,} entries with a known character, "
          f"numbers {min(clips)} to {max(clips)}\n")
    test_the_rule(clips, len(files))
    test_the_series(clips, start, files)
    show_the_clock(start)
    if with_search:
        search(clips, len(files))
    print("\nLetters written by a person, or chosen by another method, would agree no more "
          "often than the\ncontrols do. One number therefore fixes the series, "
          "except for\nentries listed as differing, and its order holds no message.")


if __name__ == "__main__":
    if len(sys.argv) not in (2, 3) or sys.argv[1] in ("-h", "--help"):
        sys.exit(__doc__)
    if not os.path.isfile(sys.argv[1]) or series_name(sys.argv[1]) not in SERIES:
        sys.exit(f"{sys.argv[1]!r} is not one of the lists: "
                 "nil.txt, point.txt, lee.csv, el.csv, ria.csv."
                 "\nThey are on the wiki's page. Run the program without a file name for help.")
    if len(sys.argv) == 3 and sys.argv[2] != "search":
        sys.exit("The only word that can follow the list is: search")
    main(sys.argv[1], len(sys.argv) == 3)
