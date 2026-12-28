"""Finds two pieces of computer files in the sound of the video BELT 20.

    python3 belt_files.py "BELT 20.mp4"

A sound is stored as a list of numbers, the heights of the wave, and a file is a list of numbers
too, its bytes. Any file can therefore be played as sound.

TEST 1, A LIST OF CONTENTS, at 4:34. For three quarters of a second the heights form 141 rows of 68
bytes. In a list of contents every entry names the SIZE of a part of the file and its POSITION,
and since the parts follow each other without a gap, position + size is the position in the next
row. The program is not told which of the 68 places hold the two numbers. It tries every pair and
counts the steps for which the rule holds to within a tenth of the range of a byte.
   GIVEN: the beginning and the length of a row, 5.2625 thousandths of a second. The volume is
   estimated from the place that varies most, because a byte that takes all values fills the range
   from 0 to 255. Seven volumes within 15% of the estimate are tried, also for the controls.
   CONTROLS: the rows from last to first, and in 200 random orders; and the rows in their order, but
   each with the size of another row. The sizes in this list are
   similar to each other, so in the reversed order more steps fit than by chance.

TEST 2, A NAME, at 4:41. The Unreal Engine, a program for making games, writes the word
FindInBlueprintManager into its files, each letter as two bytes, of which the second is 0. The
program draws the wave that these bytes make and lays it on every place of 0.6 seconds of sound.
LIKENESS is 1 for identical waves.
   GIVEN: the speed, 13,000.7 bytes a second.
   CONTROLS: the 22 letters in 2,000 other orders, each at its own best place; the name backward.
   All of these resemble the name, because every second byte is 0 in them too. What counts is
   that the name comes before all of them.

NEEDED. Python 3, numpy, ffmpeg and BELT 20 (6 MB). Nothing is downloaded here.

EXPECTED. Test 1: two places that are 4 apart, as in the lists of the Unreal Engine, and 140 of
140 steps; 102 with the rows reversed, 66 at most in random orders and 61 at most with the sizes
shuffled. Test 2: the name at 0.972, and the best other order at 0.959.
"""
import os
import subprocess
import sys

import numpy as np

RATE = 48000                                   # heights of the wave in a second
LIST_BEGINS, ROW_SECONDS = 274.45733, 0.0052625
ROWS, BYTES = 141, 68
VOLUMES = (0.85, 0.9, 0.95, 1, 1.05, 1.1, 1.15)
NAME, NAME_FROM, NAME_SECONDS = "FindInBlueprintManager", 281.0, 0.6
NAME_BYTES_A_SECOND = 13000.7


def load_left_side(video, start, seconds):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(start), "-t", str(seconds), "-i",
                          video, "-map", "0:a:0", "-ac", "2", "-ar", str(RATE), "-f", "f32le",
                          "-"], stdout=subprocess.PIPE, check=True).stdout
    return np.frombuffer(raw, "<f4").reshape(-1, 2)[:, 0].astype(float)


# ------------------------------------------------------------------ Test 1: the list of contents

def read_rows(wave, start):
    """The height of the wave in the middle of each byte, as 141 rows of 68."""
    places = np.arange(ROWS)[:, None] + (np.arange(BYTES) + 0.5) / BYTES
    moments = LIST_BEGINS - start + places * ROW_SECONDS
    rows = np.interp(moments, np.arange(len(wave)) / RATE, wave)
    low, high = np.percentile(rows, [2, 98], axis=0)
    # 96% of the values of a byte that takes all values lie within 96% of its range
    return rows / ((high - low).max() / 0.96 * 256 / 255)      # now 1 is the whole range


def steps_that_fit(rows, size, position):
    """In how many steps is position + size the next position? Only the lowest byte of each number
    is used, so the sum begins again at 0 when it passes 255. The level of silence is unknown and
    taken from the steps themselves.
    """
    error = rows[1:, position] - rows[:-1, position] - rows[:-1, size]
    turns = np.exp(2j * np.pi * error)
    error = np.angle(turns / np.exp(1j * np.angle(turns.mean()))) / (2 * np.pi)
    return int((np.abs(error) < 0.1).sum())


def best_pair(rows):
    """Places that hardly vary would fit with themselves, so both must use much of the range."""
    varied = [k for k in range(BYTES) if rows[:, k].std() > 0.15]
    pairs = [(steps_that_fit(rows * volume, size, position), size, position)
             for volume in VOLUMES
             for size in varied for position in varied if size != position]
    return max(pairs)


def test_the_list(video):
    rows = read_rows(load_left_side(video, 274, 2), 274)
    fits, size, position = best_pair(rows)
    print("1. A LIST OF CONTENTS. Steps in which position + size is the next position")
    print(f"   best of all pairs: {fits} of {ROWS - 1}, with the size at place {size + 1} and the "
          f"position at place {position + 1} of 68")
    print(f"   CONTROL, rows from last to first: {best_pair(rows[::-1])[0]}")
    random = np.random.default_rng(1)
    mixed = [best_pair(random.permutation(rows))[0] for _ in range(200)]
    print(f"   CONTROL, 200 random orders of the rows, best pair of each: {max(mixed)} at most")
    # The same positions with the sizes of other rows: the rule must fail if the sizes matter
    trials = []
    for _ in range(500):
        other = rows.copy()
        other[:, size] = random.permutation(rows[:, size])
        trials.append(max(steps_that_fit(other * volume, size, position) for volume in VOLUMES))
    print(f"   CONTROL, the sizes shuffled among the rows, 500 trials: {max(trials)} at most")
    print(f"   by chance about 1 step in 5 fits, or {(ROWS - 1) // 5}")


# ------------------------------------------------------------------ Test 2: the name

def without_low_pitches(wave):
    """The sound has nothing below 300 Hz, so this is taken from the calculated waves too."""
    pitches = np.fft.rfft(wave, axis=-1)
    pitches[..., np.fft.rfftfreq(wave.shape[-1], 1 / RATE) < 300] = 0
    return np.fft.irfft(pitches, wave.shape[-1], axis=-1)


def waves_of_single_letters():
    """One wave for each of the 22 places of a letter. A word is a sum of these waves."""
    margin = 2000                                              # silence on both sides
    count = 2 * len(NAME)
    moments = np.arange(-margin, int(count * RATE / NAME_BYTES_A_SECOND) + margin)
    places = moments / RATE * NAME_BYTES_A_SECOND
    waves = []
    for letter in range(len(NAME)):
        values = np.zeros(count)
        values[2 * letter] = 1
        waves.append(np.interp(places, np.arange(count), values, left=0, right=0))
    return without_low_pitches(np.array(waves))[:, margin:-margin]


def best_likeness(words, waves, sound):
    """For each word, as the numbers of its letters, the likeness at its best place."""
    length = waves.shape[1]
    products = np.array([np.correlate(sound, wave, "valid") for wave in waves])
    loudness = np.sqrt(np.convolve(sound ** 2, np.ones(length), "valid"))
    together = waves @ waves.T
    sizes = np.sqrt(np.einsum("wi,ij,wj->w", words, together, words))
    return np.array([(word @ products / loudness).max() / size
                     for word, size in zip(words, sizes)])


def test_the_name(video):
    sound = without_low_pitches(load_left_side(video, NAME_FROM, NAME_SECONDS))
    waves = waves_of_single_letters()
    name = np.array([ord(letter) for letter in NAME], float)
    random = np.random.default_rng(1)
    orders = np.array([random.permutation(name) for _ in range(2000)])
    right, backwards = best_likeness(np.array([name, name[::-1]]), waves, sound)
    others = best_likeness(orders, waves, sound)
    print(f"\n2. THE NAME {NAME}, {NAME_FROM:.1f} to {NAME_FROM + NAME_SECONDS:.1f} seconds")
    print(f"   likeness {right:.3f}")
    print(f"   CONTROL, 2,000 other orders of its letters: {others.max():.3f} at most, "
          f"{np.median(others):.3f} typically; {(others >= right).sum()} reach the name")
    print(f"   CONTROL, backward: {backwards:.3f}")


def main(video):
    test_the_list(video)
    test_the_name(video)


if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1] in ("-h", "--help"):
        sys.exit(print(__doc__))
    if not os.path.isfile(sys.argv[1]):
        sys.exit(f"There is no file {sys.argv[1]!r}. Without arguments the program prints help.")
    main(sys.argv[1])
