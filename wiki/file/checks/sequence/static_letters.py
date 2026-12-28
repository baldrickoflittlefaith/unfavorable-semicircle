"""Reads the letters in the static of the Twitter series CAB and MUL. Written to be read.

    python3 static_letters.py CAB FOLDER      CAB, and the folder with its clips
    python3 static_letters.py MUL FOLDER      the same for MUL, about four times as many clips

WHAT IT SHOWS. The clips play only 19 different sounds. In 18 of them eight parts of about half a
second are either static or quiet, which gives the eight ones and zeros of one letter. A random
number generator chose one of the 19 sound files for each clip. Put in the order of their file
numbers, the letters spell "sequence" twice.

STEP 1 sorts the clips by sound: two clips belong together if their sounds are exactly the same.
STEP 2 reads each sound. All 256 patterns of eight parts are tried, with every start and every
length of a part from 0.46 to 0.56 seconds, and the one that fits the loudness best is kept.
Silence before the first burst or after the last cannot be counted, so 01100101 and 11001010 look
alike. The lowercase letter with the same bursts is printed.
STEP 3 calculates the number of the sound file for each clip. The generator is the one in .NET,
Microsoft's platform for Windows programs. For each file number the program takes the sound
that is heard most often, and counts the clips that agree. It is not told the word.

GIVEN. That there are 19 files, and the starting number of the generator, one for each series.
This project found them by trying all 2,147,483,648 possible numbers.

CONTROL. The generator's numbers moved by one clip. The file numbers then say nothing about the
sounds, and the letters spell nothing.

NEEDED. Python 3, numpy, ffmpeg and the clips (python3 get_files.py clips.tsv cab; the wiki's page
"Downloading the videos" explains it). Nothing is downloaded here.

EXPECTED. Every clip agrees, 1,009 of 1,009 for CAB and 3,979 of 3,979 for MUL, and the files read
s sequence sequence s and a last one without bits. The control agrees at 125 and 343 clips. One
of the 18 sounds, file 9, is unclear and is printed as "?". On the wiki it was read by eye as "s".
"""
import collections
import os
import re
import subprocess
import sys

import numpy as np

STARTING_NUMBER = {"CAB": 223081250, "MUL": 306479546}
FILES = 19
M = 2147483647                                     # the generator counts from 0 to M
RATE = 44100                                       # heights of the wave in a second
STEP = 441                                         # loudness is measured every 1/100 second
SHORTEST_PART, LONGEST_PART = 46, 56               # of one of the eight parts, in 1/100 second
PATTERNS = (np.arange(256)[:, None] >> np.arange(7, -1, -1)) & 1      # all bytes, bit by bit


# ------------------------------------------------------------------ Step 1: the different sounds

def load_sound(clip):
    """The left side of the sound, as whole numbers."""
    command = ["ffmpeg", "-v", "error", "-threads", "1", "-i", clip, "-map", "0:a:0", "-af",
               "aformat=channel_layouts=stereo,pan=mono|c0=c0", "-ar", str(RATE),
               "-f", "s16le", "-"]
    return subprocess.run(command, stdout=subprocess.PIPE, check=True).stdout


def sort_by_sound(name, folder):
    """{number of the clip: its sound}, where equal sounds are one and the same object."""
    sounds, clips = {}, {}
    for file in sorted(os.listdir(folder)):
        found = re.match(rf"\W*{name} (\d+)\b.*\.mp4$", file)
        if found:
            sound = load_sound(os.path.join(folder, file))
            clips[int(found[1])] = sounds.setdefault(sound, sound)
    return clips


# ------------------------------------------------------------------ Step 2: the bits of one sound

def loudness(sound):
    """Loudness of the pitches from 6,500 to 10,000 Hz in decibels, where the static is clearest."""
    wave = np.frombuffer(sound, "<i2") / 32768
    wave = wave[:len(wave) // STEP * STEP]
    pitches = np.fft.rfft(wave)
    height = np.fft.rfftfreq(len(wave), 1 / RATE)
    pitches[(height < 6500) | (height > 10000)] = 0
    pieces = np.fft.irfft(pitches, len(wave)).reshape(-1, STEP)
    level = 20 * np.log10(np.sqrt((pieces ** 2).mean(axis=1)) + 1e-4)
    # more than 30 decibels below the loudest counts as silence
    return np.maximum(level, np.percentile(level, 98) - 30)


def fit_patterns(level):
    """For each of the 256 bytes the smallest error with which "loud" and "quiet" explain the sound.
    """
    padded = np.pad(level, 60, constant_values=level.min())
    sums = np.concatenate([[0], np.cumsum(padded)])
    total, squares = sums[-1], (padded ** 2).sum()
    errors = np.full(256, np.inf)
    for part in range(SHORTEST_PART, LONGEST_PART + 1):
        for start in range(len(padded) - 8 * part):
            parts = np.diff(sums[start + part * np.arange(9)])        # the sum in each part
            loud_count = PATTERNS.sum(axis=1) * part
            loud_sum = PATTERNS @ parts
            quiet_count = len(padded) - loud_count
            # the squared error left when loud and quiet stretches each have their own average
            explained = (loud_sum ** 2 / np.maximum(loud_count, 1) +
                         (total - loud_sum) ** 2 / quiet_count)
            errors = np.minimum(errors, squares - explained)
    return errors


def bursts(byte):
    return f"{byte:08b}".strip("0")


def read_letter(sound):
    """(letter, bits, how many times worse the best other pattern fits), or None if too short."""
    level = loudness(sound)
    if len(level) < 8 * SHORTEST_PART:
        return None
    errors = fit_patterns(level)
    best = int(errors.argmin())
    letters = [chr(b) for b in range(97, 123) if bursts(b) == bursts(best)]
    margin = min(errors[b] for b in range(1, 256) if bursts(b) != bursts(best)) / errors[best]
    letter = letters[0] if letters else "?"
    return letter, f"{ord(letter):08b}" if letters else bursts(best), margin


def read_all(clips):
    """Reads each different sound once and prints it, the most frequent first."""
    readings = {}
    print("\n2. THE LETTERS. The fit of the best other pattern is that many times worse")
    for sound, count in collections.Counter(clips.values()).most_common():
        reading = readings[sound] = read_letter(sound)
        first = min(number for number in clips if clips[number] is sound)
        seconds = len(sound) / 2 / RATE
        text = ("too short for eight parts, no bits" if reading is None
                else "%s  %s  %.1f times" % reading)
        print(f"   {count:4} clips, first {first:3}, {seconds:.1f} s: {text}")
    return {sound: "_" if reading is None else reading[0] for sound, reading in readings.items()}


# ------------------------------------------------------------------ Step 3: the numbers of the file

def random_numbers(start, how_many):
    """The numbers from 0 to M that Random of .NET gives, one after another."""
    table = [0] * 56                                                  # place 0 is not used
    current, following = 161803398 - start, 1
    table[55] = current
    for i in range(1, 55):
        place = 21 * i % 55
        table[place] = following
        following = (current - following) % M
        current = table[place]
    for _ in range(4):                                                # four rounds of mixing
        for i in range(1, 56):
            table[i] = (table[i] - table[1 + (i + 30) % 55]) % M
    row = table[1:]
    for _ in range(how_many):                      # each is the 55th before it less the 34th
        row.append((row[-55] - row[-34]) % M)
    return row[55:]


def compare_with_files(clips, letters, files):
    """files[n] is the calculated file of clip n. Returns the clips that agree and the letters."""
    heard = collections.defaultdict(collections.Counter)
    for number, sound in clips.items():
        heard[files[number]][sound] += 1
    agree, text = 0, ""
    for file in range(FILES):
        sound, count = heard[file].most_common(1)[0]
        agree += count
        text += letters[sound]
    return agree, text


# ------------------------------------------------------------------ All together

def main(name, folder):
    clips = sort_by_sound(name, folder)
    if len(clips) < 200:
        sys.exit(f"Only {len(clips)} clips of {name} are in {folder!r}. Too few for this test")
    print(f"{name}: {len(clips):,} clips held, numbers {min(clips)} to {max(clips)}")
    print(f"1. THE SOUNDS. {len(set(clips.values()))} different ones")
    letters = read_all(clips)
    numbers = random_numbers(STARTING_NUMBER[name], max(clips) + 2)
    files = [int(number / M * FILES) for number in numbers]
    print("\n3. THE FILES in the order of their numbers, 0 to 18. _ has no bits")
    for title, moved in (("calculated", files), ("CONTROL, moved by one clip", files[1:])):
        agree, text = compare_with_files(clips, letters, moved)
        print(f"   {title}: {text}   {agree:,} of {len(clips):,} clips agree")
    print("\nThe word lies in the order of the files. The order of the clips is random and holds "
          "no message.")


if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[1].upper() not in STARTING_NUMBER:
        sys.exit(print(__doc__))
    if not os.path.isdir(sys.argv[2]):
        sys.exit(f"There is no folder {sys.argv[2]!r}. Without arguments the program prints help.")
    main(sys.argv[1].upper(), sys.argv[2])
