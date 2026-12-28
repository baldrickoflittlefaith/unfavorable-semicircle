"""Shows that a random number generator chose the sound of every DEPTH clip, and that the numbers of
the sound files follow the recording from which they were cut.

    python3 depth_files.py JOINED.mp4 DEPTH_composite.png 574016.mp4

NEEDED. Python 3, numpy, Pillow, ffmpeg and three files. Nothing is downloaded here.
  JOINED.mp4            661 clips, DEPTH 662 to 0, joined backward: youtu.be/EZjXKBDxSE0 (20 MB).
                        The longer video youtu.be/k77jUxAMAo0 (202 MB, 6,621 clips) works as well
  DEPTH_composite.png   the picture by Tomas F, tomasf.se/projects/semi/DEPTH_composite.png. It has
                        four pixels for each clip and is empty where a clip was not found, which
                        tells the numbers of the clips in the joined video
  574016.mp4            a Twitter video that plays the same recording without cuts

STEP 1 finds the clips. A clip shows four pictures in turn, and each has stray dots in other places,
so a change of picture is a change of the frame even where the color stays the same.
STEP 2 calculates a number from 0 to 100 for each clip with Random, the generator of .NET. The
starting number 27353390 is GIVEN; this project found it by trying all 2,147,483,648.
STEP 3 compares the sounds as waves. LIKENESS is 1 for identical waves and about 0 for unrelated
ones. If the numbers are those of the sound files, all clips with the same number sound alike.
STEP 4 looks for the files 0 to 8 in 574016. They were numbered without this video. If the
numbers follow the recording, they stand there one after another.

CONTROLS. Step 3 with the numbers moved by one clip. Step 4 with nine files whose numbers are in
random order, taken from the whole list.

EXPECTED. 560 of 560 comparisons agree, and 2 in the control. Each compares a clip with the first
clip of the same number. In 574016 the files 0 to 8 begin 2.3 seconds apart, with a likeness of 0.98
or more; the control reaches 0.37 at most. In the longer video 6,520 of 6,520 comparisons agree,
and 72 in the control; there the control of step 4 reaches 0.52.
"""
import os
import subprocess
import sys

import numpy as np
from PIL import Image

START, FILES = 27353390, 101
SILENT_FILE = 11
M = 2147483647                                     # the generator counts from 0 to M
RATE = 4000                                        # heights of the wave in a second
FRAMES = 30                                        # frames in a second
FIRST, LENGTH = 0.31, 1.8                          # the part of a clip that is compared, seconds
SHIFT = 0.15                                       # and how far it may be moved
ALIKE = 0.9


# ------------------------------------------------------------------ Step 1: the clips

def picture_starts(video):
    """The frames at which the picture changes. Pictures of the video are read one by one."""
    size = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                           "stream=width,height", "-of", "csv=p=0", video],
                          stdout=subprocess.PIPE, check=True, text=True).stdout
    width, height = (int(number) for number in size.strip().split(",")[:2])
    process = subprocess.Popen(["ffmpeg", "-v", "error", "-threads", "1", "-i", video, "-vf",
                                f"setpts=N/{FRAMES}/TB", "-fps_mode", "passthrough", "-pix_fmt",
                                "gray", "-f", "rawvideo", "-"], stdout=subprocess.PIPE)
    before, starts, count = None, [], 0
    while len(raw := process.stdout.read(width * height)) == width * height:
        frame = np.frombuffer(raw, np.uint8).astype(np.int16)
        # a dot that comes or goes changes several pixels by more than 40 levels of 255
        if before is None or (np.abs(frame - before) > 40).sum() >= 4:
            starts.append(count)
        before, count = frame, count + 1
    return starts + [count]


def clip_starts(changes):
    """The first frame of each clip. A clip has 3 pictures of 15 frames and one of 15, 24 or 25, so
    the picture changes 15, 30 and 45 frames after its beginning. The compression sometimes
    divides the last picture in two, and such an additional change is passed over.
    """
    known, starts = set(changes), []
    for change in changes:
        if starts and change - starts[-1] < 58:
            continue
        if all(known & set(range(change + k - 2, change + k + 3)) for k in (15, 30, 45)):
            starts.append(change)
    return starts


def numbers_of_clips(composite, count):
    """The numbers of the first `count` clips that the picture holds."""
    pixels = np.asarray(Image.open(composite).convert("RGBA"))
    present = (pixels[..., 3] > 0).reshape(-1, 4).all(axis=1)
    return np.flatnonzero(present)[:count]


# ------------------------------------------------------------------ Step 2: the generator of .NET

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


# ------------------------------------------------------------------ Steps 3 and 4: the sounds

def load_sound(video):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", video, "-map", "0:a:0", "-ac", "1",
                          "-ar", str(RATE), "-f", "f32le", "-"], stdout=subprocess.PIPE,
                         check=True).stdout
    return np.frombuffer(raw, "<f4")


def cut(sound, second, length):
    first = max(0, round(second * RATE))
    piece = sound[first:first + round(length * RATE)]
    return np.pad(piece, (0, round(length * RATE) - len(piece)))


def best_place(piece, sound):
    """Lays the piece on every place of the sound: (highest likeness, its place in seconds)."""
    size = 1 << int(np.ceil(np.log2(len(sound) + len(piece))))
    products = np.fft.irfft(np.fft.rfft(sound, size) * np.conj(np.fft.rfft(piece, size)), size)
    places = len(sound) - len(piece) + 1
    energy = np.concatenate([[0], np.cumsum(sound.astype(float) ** 2)])
    loudness = np.sqrt(np.maximum(energy[len(piece):] - energy[:places], 1e-6))
    values = products[:places] / (loudness * max(np.linalg.norm(piece), 1e-3))
    return float(values.max()), int(values.argmax()) / RATE


def likeness(sound, one, other):
    """Of two clips that begin at these seconds."""
    piece = cut(sound, one + FIRST, LENGTH)
    around = cut(sound, other + FIRST - SHIFT, LENGTH + 2 * SHIFT)
    return best_place(piece, around)[0]


def is_silent(sound, second):
    return np.abs(cut(sound, second + FIRST, LENGTH - 0.2)).max() < 0.01


def compare_groups(sound, seconds, files):
    """Each clip with the first other clip of the same number. Returns (agree, compared, lowest)."""
    first, agree, values = {}, 0, []
    for second, file in zip(seconds, files):
        if file not in first:
            first[file] = second
        elif is_silent(sound, second) or is_silent(sound, first[file]):
            values.append(float(is_silent(sound, second) == is_silent(sound, first[file])))
        else:
            values.append(likeness(sound, first[file], second))
    return sum(value > ALIKE for value in values), len(values), min(values), first


def highest_between(sound, first):
    """The highest likeness of two clips with different numbers, one clip for each number."""
    clips = [second for second in first.values() if not is_silent(sound, second)]
    return max(likeness(sound, one, other) for k, one in enumerate(clips) for other in clips[:k])


def find_in(other_video, sound, first):
    print("\n4. FILES 0 TO 8 IN 574016. Place in the video and likeness")
    whole = load_sound(other_video)
    mixed = np.random.default_rng(1).permutation([f for f in first if f > 9 and f != SILENT_FILE])
    for title, files in (("in the order of the numbers", range(9)), ("CONTROL", mixed[:9])):
        found = [best_place(cut(sound, first[f] + FIRST, LENGTH), whole)
                 for f in files if f in first]
        print(f"   {title}, files " + " ".join(str(f) for f in files if f in first))
        print("      seconds: ", " ".join(f"{place - FIRST:5.2f}" for _, place in found))
        print("      likeness:", " ".join(f"{value:5.2f}" for value, _ in found))


# ------------------------------------------------------------------ All together

def main(video, composite, other_video):
    starts = clip_starts(picture_starts(video))
    numbers = numbers_of_clips(composite, len(starts))
    if len(starts) < 1000:                         # the short video runs backwards
        numbers = numbers[::-1]
    print(f"1. {len(starts):,} clips, DEPTH {numbers[0]} to {numbers[-1]}")
    row = random_numbers(START, int(max(numbers)) + 2)
    sound, seconds = load_sound(video), np.array(starts) / FRAMES
    silent = [int(n) for n, second in zip(numbers, seconds) if is_silent(sound, second)]
    expected = sorted(int(n) for n in numbers if int(row[n] / M * FILES) == SILENT_FILE)
    print(f"2. The generator gives the silent file {len(expected)} times. "
          f"{len(silent)} clips are silent, and "
          + ("they are the same" if sorted(silent) == expected else "they are NOT the same"))
    print("\n3. DO CLIPS WITH THE SAME NUMBER SOUND ALIKE? Each is compared with the first of them")
    for title, moved in (("as calculated", 0), ("CONTROL, moved by one clip", 1)):
        files = [int(row[n + moved] / M * FILES) for n in numbers]
        agree, compared, lowest, first_clips = compare_groups(sound, seconds, files)
        print(f"   {title}: {len(set(files))} numbers, {agree:,} of {compared:,} clips alike, "
              f"lowest likeness {lowest:.2f}")
        if moved == 0:
            first = first_clips
            highest = highest_between(sound, first)
            print(f"      clips with DIFFERENT numbers: likeness {highest:.2f} at most")
    find_in(other_video, sound, first)


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit(print(__doc__))
    for name in sys.argv[1:]:
        if not os.path.isfile(name):
            sys.exit(f"There is no file {name!r}. Without arguments the program prints help.")
    main(*sys.argv[1:])
