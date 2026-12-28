"""Finds a passage that a sound plays again and again. Written to be read.

    python3 sound_loop.py VIDEO              the left side of the sound
    python3 sound_loop.py VIDEO right        the right side

WHAT IT SHOWS. How long the passage is, and in which minutes the sound repeats what was heard one
passage earlier.

HOW. 1. The sound is read with 2,000 heights a second, and its slow and very loud changes are
taken off. 2. It is laid on itself, displaced by every length from 1 second to three quarters of
its own, and the length at which the two agree best is kept. 3. At that length every 10 seconds
are compared once more, with 48,000 heights a second, and moved by up to 5 milliseconds.
The measure is the likeness (correlation): 1 is the same wave, 0 is unrelated.

GIVEN. Nothing but the video.

CONTROL. The same 10 seconds compared at a displacement that is 1 second longer.

EXPECTED. PORT: a passage of 715.354 seconds. HOLDOUT: 705.098, in two long stretches, because the
parts of its sound were joined in a wrong order. FOND 0, left side: 258.196. JALVINSACH and GOLDEN
repeat stretches of unequal length at changing distances, which this program does not resolve.
A likeness close to 1 over ten seconds cannot come about by luck: a person who plays a passage
again never repeats the wave.

Needs Python 3, numpy and ffmpeg, and up to 2 GB of memory for the longest videos.
"""
import os
import shutil
import subprocess
import sys

import numpy as np

SLOW = 2000                          # heights a second for the search
FINE = 48000                         # heights a second for the comparison
PIECE = 10                           # seconds
WINDOW = 0.005                       # seconds by which a piece is moved to find its best place


def read_sound(video, side, rate, start=0.0, seconds=None):
    """One side of the sound as heights between -1 and 1."""
    command = ["ffmpeg", "-nostdin", "-v", "error", "-ss", f"{start:.6f}", "-i", video]
    if seconds:
        command += ["-t", f"{seconds:.6f}"]
    command += ["-map", "0:a:0", "-af", f"pan=mono|c0=c{side}", "-ar", str(rate),
                "-f", "f32le", "-"]
    result = subprocess.run(command, stdout=subprocess.PIPE)
    if result.returncode or not result.stdout:
        sys.exit(f"ffmpeg could not read the sound of {video!r}.")
    return np.frombuffer(result.stdout, "<f4")


def evened(sound):
    """The sound without slow changes, every stretch of half a second equally loud. Otherwise a
    few loud moments would decide the search."""
    sound = np.diff(sound, prepend=sound[:1]).astype(np.float32)
    window = SLOW // 2
    power = np.convolve(sound * sound, np.ones(window, np.float32) / window, "same")
    return sound / np.sqrt(np.maximum(power, 1e-9))


def best_length(sound):
    """The displacement at which the sound agrees best with itself."""
    count = len(sound)
    size = 2 ** int(np.ceil(np.log2(count * 1.75)))
    spectrum = np.fft.rfft(sound, size)
    products = np.fft.irfft(np.abs(spectrum) ** 2, size)[:count * 3 // 4]
    products /= products[0]
    products[:SLOW] = 0                                  # shorter than one second: neighbours
    return int(products.argmax()), products.max(), np.sort(np.abs(products))[-count // 1000]


def compare(video, side, start, length):
    """The likeness of ten seconds with the ten seconds one passage later, and the exact
    length."""
    edge = int(WINDOW * FINE)
    first = read_sound(video, side, FINE, start, PIECE).astype(float)
    later = read_sound(video, side, FINE, start + length - WINDOW, PIECE + 2 * WINDOW)
    later = later.astype(float)
    count = min(len(first), len(later) - 2 * edge)
    if count < FINE or first[:count].std() < 1e-4:
        return None
    first = first[:count] - first[:count].mean()
    size = 2 ** int(np.ceil(np.log2(2 * len(later))))
    products = np.fft.irfft(np.fft.rfft(later, size) * np.conj(np.fft.rfft(first, size)), size)
    move = int(products[:2 * edge + 1].argmax())
    match = later[move:move + count]
    if match.std() < 1e-4:
        return None
    return np.corrcoef(first, match)[0, 1], length + (move - edge) / FINE


def clock(seconds):
    seconds = round(seconds)
    return f"{seconds // 3600}:{seconds // 60 % 60:02d}:{seconds % 60:02d}"


def main(video, side):
    sound = evened(read_sound(video, side, SLOW))
    lasts = len(sound) / SLOW
    length, best, usual = best_length(sound)
    del sound
    length /= SLOW
    print(f"{os.path.basename(video)}, {'right' if side else 'left'} side, {lasts:,.1f} seconds")
    print(f"1. the sound agrees best with itself {length:.3f} seconds later, over all of it at "
          f"{best:.3f};\n   only 1 displacement in 1,000 gives more than {usual:.3f}")
    print(f"2. {PIECE} seconds at a time, compared with the same place one passage later")
    exact, held, others = [], [], []
    starts = np.arange(0, lasts - length - PIECE, max(PIECE, (lasts - length) / 60))
    for start in starts:
        found = compare(video, side, start, length)
        other = compare(video, side, start, length + 1)
        if not found or not other:
            continue
        others.append(other[0])
        held.append((start, found[0]))
        if found[0] > 0.9:
            exact.append(found[1])
    for start, value in held:
        print(f"   {clock(start)}  {value:5.2f}  {'#' * int(max(0, value) * 40)}")
    print(f"   {len(exact)} of {len(held)} places agree at more than 0.9")
    print(f"   CONTROL, one second further on: at most {max(others):.2f}")
    if exact:
        print(f"3. the passage lasts {np.median(exact):.4f} seconds; these places give "
              f"{min(exact):.4f} to {max(exact):.4f}")


if __name__ == "__main__":
    if len(sys.argv) not in (2, 3) or sys.argv[1] in ("-h", "--help"):
        sys.exit(__doc__)
    if not shutil.which("ffmpeg"):
        sys.exit("This program needs ffmpeg, a free program that decodes videos: "
                 "https://ffmpeg.org")
    if not os.path.isfile(sys.argv[1]):
        sys.exit(f"There is no file {sys.argv[1]!r} in this folder.")
    main(sys.argv[1], int(sys.argv[2:] == ["right"]))
