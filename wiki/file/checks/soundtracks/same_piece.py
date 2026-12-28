"""Looks for one piece of a sound everywhere in other videos, or elsewhere in its own.

    python3 same_piece.py VIDEO SIDE START SECONDS OTHER [OTHER ...]

    python3 same_piece.py ZUFCHO-VVUJIxHRHUU.webm right 3.43 0.42 LONE-k_HC_6gdnxk.webm
    python3 same_piece.py GOLDEN.webm left 175 60 GOLDEN.webm       the same video twice
    python3 same_piece.py --slowed 1.087 ZUFCHO.webm right 2.81 0.4 MOTH.webm

SIDE is left or right. START and SECONDS name the piece in the first video. With --slowed the piece
is first played so many times slower.

WHAT IT SHOWS. Where a piece of recorded sound is played again. Something that is said or played
twice makes two waves that differ in detail, so a wave that agrees closely was copied.

HOW. 1. Both sounds are read with 4,000 heights a second, and only pitches from 50 to 1,900 hertz
are kept. 2. The piece is laid on every place of the other video, on its left and on its right
side. The measure is the likeness (correlation): 1 is the same wave, 0 unrelated. 3. The best three
places are printed that lie at least one second apart. In the first video itself, the piece and
the second on either side of it are left out. A slowed piece is compared in the pitches that this
range becomes when it is slowed.

GIVEN. The piece and the slowing. The places are not given.

CONTROL. The same piece played backward. It has the same pitches and the same loudness, so its
best likeness is what luck and like pitches give. A steady tone resembles itself backward, so the
control is high for the handshake, which consists of steady tones.

Needs Python 3, numpy and ffmpeg, and same_sound.py in the same folder.
"""
import os
import shutil
import subprocess
import sys

import numpy as np

from same_sound import LEFT, RATE, RIGHT, read_sound, slide

PITCHES = (50, 1900)
BLOCK = 600                                            # seconds that are searched at a time


def length_of(video):
    answer = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                             "-of", "csv=p=0", video], stdout=subprocess.PIPE, text=True)
    return float(answer.stdout)


def has_two_sides(video):
    answer = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries",
                             "stream=channels", "-of", "csv=p=0", video],
                            stdout=subprocess.PIPE, text=True)
    return int(answer.stdout.strip().split("\n")[0].strip(",")) > 1


def best_places(piece, video, side, without, pitches):
    """The best three places of the piece in a video, as (likeness, second)."""
    seconds, lasts, found = len(piece) / RATE, length_of(video), []
    for start in np.arange(0, max(1, lasts - seconds), BLOCK):
        if lasts - start < seconds + 0.1:
            break
        sound = read_sound(video, side, (start, min(lasts, start + BLOCK + seconds)), pitches)
        if len(sound) <= len(piece) or sound.std() < 1e-6:                      # silence
            continue
        likeness = slide(piece, sound)
        if without is not None:                        # the piece itself is no other place
            times = start + np.arange(len(likeness)) / RATE
            likeness[np.abs(times - without) < seconds + 1] = 0
        for _ in range(3):
            place = int(likeness.argmax())
            found.append((likeness[place], start + place / RATE))
            likeness[max(0, place - RATE):place + RATE] = 0
    best = []
    for value, second in sorted(found, reverse=True):
        if all(abs(second - other) >= 1 for _, other in best):
            best.append((value, second))
    return best[:3]


def main(video, side, start, seconds, others, slowed):
    pitches = [pitch / slowed for pitch in PITCHES]
    chosen = {"left": LEFT, "right": RIGHT}[side]
    # A little more is read than is used, because the ends of a filtered piece are not exact
    before = min(1.0, start)
    piece = read_sound(video, chosen, (start - before, start + seconds + 1), pitches, slowed)
    piece = piece[round(before * slowed * RATE):][:round(seconds * slowed * RATE)]
    print(f"{seconds:g} seconds of {os.path.basename(video)}, {side} side, from {start:g} s"
          + (f", slowed {slowed:g} times" if slowed != 1 else ""))
    for other in others:
        print(os.path.basename(other))
        for name, code in (("left", LEFT), ("right", RIGHT)):
            if name == "right" and not has_two_sides(other):
                continue
            without = start if os.path.samefile(video, other) else None
            places = best_places(piece, other, code, without, pitches)
            wrong = best_places(piece[::-1], other, code, without, pitches)
            if not places:
                print(f"   {name:5}  silent")
                continue
            print(f"   {name:5}  " + ", ".join(f"{value:.3f} at {second:,.3f} s"
                                               for value, second in places)
                  + f".  CONTROL, backward {wrong[0][0]:.3f}", flush=True)


if __name__ == "__main__":
    SLOWED = 1.0
    if sys.argv[1:2] == ["--slowed"]:
        SLOWED = float(sys.argv[2])
        del sys.argv[1:3]
    if len(sys.argv) < 6 or sys.argv[2] not in ("left", "right"):
        sys.exit(__doc__)
    if not shutil.which("ffmpeg"):
        sys.exit("This program needs ffmpeg, a free program that decodes videos: "
                 "https://ffmpeg.org")
    for file_name in [sys.argv[1], *sys.argv[5:]]:
        if not os.path.isfile(file_name):
            sys.exit(f"There is no file {file_name!r} in this folder.")
    main(sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4]), sys.argv[5:],
         SLOWED)
