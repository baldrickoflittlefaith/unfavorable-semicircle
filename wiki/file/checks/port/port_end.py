"""Shows that the last 13.6 seconds of PORT's sound do not belong to the passage that it repeats.
Written to be read.

    python3 port_end.py "♐PORT.mp4"

HOW. PORT plays one passage of 715.354 seconds again and again (sound_loop.py measures its
length). The last 45 seconds are compared, second by second, with the sound one passage earlier.
The measure is the likeness (correlation): 1 is the same wave, 0 unrelated. Each second may move
by up to 5 thousandths of a second. The end of the video is also sought in all the rest of it.

GIVEN. The length of the passage.

CONTROL. The seconds before the change, which are compared in the same way.

EXPECTED. Up to 15 seconds before the end each second agrees with the passage at 0.967 or more,
and in the last 13 at 0.043 at most. The last 13 seconds are found nowhere else: 0.045 at most.
Four seconds from before the change are found at 0.985.

Needs Python 3, numpy and ffmpeg, and video_steps.py in the same folder.
"""
import sys

import numpy as np

from video_steps import check_files, likeness, sound

RATE = 8000
PASSAGE = 715.354                                  # seconds
MOVE = RATE // 200                                 # 5 thousandths of a second


def products(piece, wave, size):
    """The product of the piece with every place of the wave."""
    return np.fft.irfft(np.fft.rfft(wave, size) * np.conj(np.fft.rfft(piece, size)), size)


def best_anywhere(piece, wave):
    """The highest likeness of the piece with any place of the wave."""
    count, best = len(piece), 0.0
    piece = piece - piece.mean()
    size = 2 ** 20
    for start in range(0, len(wave) - count, size - count):
        part = wave[start:start + size]
        found = products(piece, part, size)[:len(part) - count]
        power = np.cumsum(np.r_[0, part ** 2])
        power = (power[count:] - power[:-count])[:len(found)]
        best = max(best, float((found / np.sqrt(np.maximum(power, 1e-6) * (piece @ piece))).max()))
    return best


def main(video):
    wave = sound(video, RATE, 0)
    end = len(wave) / RATE
    print(f"PORT's sound lasts {end:,.2f} seconds")
    changed = None
    print("   seconds before the end   likeness with one passage earlier")
    for before in range(45, 0, -1):
        start = len(wave) - before * RATE
        piece = wave[start:start + RATE]
        earlier = wave[start - round(PASSAGE * RATE) - MOVE:][:RATE + 2 * MOVE]
        score = max(likeness(piece, earlier[k:k + RATE]) for k in range(2 * MOVE + 1))
        if score < 0.5 and changed is None:
            changed = before
        print(f"   {before:10}   {score:20.3f}")
    last = wave[-13 * RATE:]
    rest = wave[:-14 * RATE]
    pieces = [last[k * RATE:(k + 4) * RATE] for k in (0, 4, 8)]
    print(f"the likeness falls below 0.5 in the second that begins {changed} s before the end")
    print("Three pieces of 4 seconds from the last 13, sought in all the rest: at most "
          f"{max(best_anywhere(piece, rest) for piece in pieces):.3f}")
    known = wave[-40 * RATE:-36 * RATE]
    print("CONTROL, 4 seconds from before the change, sought in the same way: "
          f"{best_anywhere(known, rest[:-60 * RATE]):.3f}")


if __name__ == "__main__":
    check_files(sys.argv[1:2], __doc__)
    main(sys.argv[1])
