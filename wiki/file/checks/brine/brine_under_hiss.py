"""Shows that BRINE hides pieces of DEPTH's recording under its hiss. Written to be read.

    python3 brine_under_hiss.py JOINED.mp4 DEPTH_composite.png "BRINE 8-....webm" [more of BRINE]

JOINED.mp4 is https://youtu.be/EZjXKBDxSE0, 661 clips of DEPTH one behind the other, and
DEPTH_composite.png the picture that depth_files.py needs as well.

HOW. 1. The hiss of BRINE is one sound, louder on the left by one fixed factor. The recording
under it is not. So right - left / factor takes out the hiss and leaves the recording. The program
finds the factor from the video: the one that leaves the least. 2. depth_files.py gives each clip
of DEPTH the number of its sound file, 0 to 100, with the random number generator of .NET. One
clip is taken for each file. 3. Each of the 100 sounds is laid on every place of BRINE without the
hiss. If BRINE plays DEPTH's recording, files that follow one another by number lie one behind the
other, 2.3 seconds apart, because this is the length of a piece.

GIVEN. The numbers of the files, which were found without BRINE.

CONTROLS. The same 100 sounds played backward, and the same on the left side as it is, with the
hiss.

EXPECTED. 14 files are found at a likeness of 0.82 or more, 2.2 to 2.4 seconds apart:
    BRINE 8   31 32 33          BRINE 2   52 53       BRINE 7   54 55 56
    BRINE 9   75 76             BRINE 3   90          BRINE 0   91 92 93
All others reach 0.76 at most, backward 0.66, with the hiss 0.46. They reach so much because the
recording has a steady hum. The limit of 0.8 was set after the likenesses had been seen; the order
of the numbers does not depend on it. Pieces that BRINE plays only in part, such as 30, 51 and 89,
are not found. BRINE 5 hides nothing: 0.09 at most.

Needs Python 3, numpy, Pillow, ffmpeg, and video_steps.py and depth_files.py in the same folder.
"""
import os
import sys

import numpy as np

import depth_files as depth
from video_steps import check_files, sound

RATE = depth.RATE                                 # 4,000 heights a second
LOWEST, HIGHEST = 150, 1700                       # hertz: the pitches that are compared
FOUND = 0.8                                       # likeness from which a file counts as found


def only_pitches(heights):
    spectrum = np.fft.rfft(heights)
    hertz = np.fft.rfftfreq(len(heights), 1 / RATE)
    spectrum[(hertz < LOWEST) | (hertz > HIGHEST)] = 0
    return np.fft.irfft(spectrum, len(heights))


def sounds_of_depth(joined, composite):
    """One clip for each of the 100 files that are not silent: number and wave."""
    starts = depth.clip_starts(depth.picture_starts(joined))
    numbers = depth.numbers_of_clips(composite, len(starts))
    if len(starts) < 1000:                        # the short video runs backwards
        numbers = numbers[::-1]
    row = depth.random_numbers(depth.START, int(max(numbers)) + 2)
    whole = only_pitches(depth.load_sound(joined).astype(float))
    pieces = {}
    for number, start in zip(numbers, starts):
        file = int(row[number] / depth.M * depth.FILES)
        if file != depth.SILENT_FILE and file not in pieces:
            pieces[file] = depth.cut(whole, start / depth.FRAMES + depth.FIRST, depth.LENGTH)
    return pieces


def without_hiss(video):
    """The right side less the left side at the factor that leaves the least."""
    left, right = (only_pitches(sound(video, RATE, side)) for side in (0, 1))
    factors = np.arange(1.3, 2.0, 0.01)
    # The middle of the loudness of many short pieces, so that the recording itself does not count
    def rest(factor):
        remains = right - left / factor
        pieces = remains[:len(remains) // RATE * RATE].reshape(-1, RATE)
        return np.median((pieces ** 2).mean(axis=1))
    factor = min(factors, key=rest)
    return right - left / factor, left, factor


def main(joined, composite, videos):
    pieces = sounds_of_depth(joined, composite)
    print(f"{len(pieces)} different sounds of DEPTH")
    for video in videos:
        clean, left, factor = without_hiss(video)
        print(f"\n{os.path.basename(video)}: the hiss is {factor:.2f} times louder on the left")
        results = {file: depth.best_place(piece, clean) for file, piece in pieces.items()}
        found = sorted((file for file in results if results[file][0] >= FOUND),
                       key=lambda file: results[file][1])
        for file in found:
            print(f"   file {file:3}: likeness {results[file][0]:.2f} at "
                  f"{results[file][1] - depth.FIRST:7.2f} s")
        others = [value for file, (value, _) in results.items() if file not in found]
        backwards = max(depth.best_place(piece[::-1], clean)[0] for piece in pieces.values())
        hiss = max(depth.best_place(piece, left)[0] for piece in pieces.values())
        print(f"   the other {len(others)} files: {max(others):.2f} at most. CONTROLS: backward "
              f"{backwards:.2f}, with the hiss {hiss:.2f}")


if __name__ == "__main__":
    check_files(sys.argv[1:], __doc__, least=3)
    main(sys.argv[1], sys.argv[2], sys.argv[3:])
