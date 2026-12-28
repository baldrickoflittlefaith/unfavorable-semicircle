"""Shows how much of the programs of Hearthstone and Doom 3 the sound of LOCK holds.
Written to be read.

    python3 lock_shares.py LOCK.mkv DOOM3.exe

lock_doom3.py says where the file is lawfully found. It is only read as a list of numbers and never
run. For Hearthstone the share follows from what lock_hearthstone.py finds: at a given second the
byte 11,236,452 - 1,500 x seconds is played, of 11,631,664.

HOW. The left side of the sound is read at the speed of the file, one height for each byte. Forty
pieces of 4,096 heights, spread evenly from the beginning to the end, are each laid on every place of
the file played backward, and the best place is noted. If the file is played at a constant speed,
the places lie on one straight line. The line gives the first and the last byte that is played, and
so the share of the file.

GIVEN. One byte of Doom 3 lasts 32.697826 of LOCK's 48,000 samples a second. The line is not given.
It is the one on which most of the pieces lie.

CONTROL. The same forty pieces are sought in the file played forward.

EXPECTED. 28 of 40 pieces on the line in Doom 3, and 41% of the file. Forward one or two, because
every single piece is on some line. Pieces fail where Hearthstone, which is played at the same time,
is louder, or where the file repeats itself. Hearthstone: 21%.

Needs Python 3, numpy, Pillow and ffmpeg, and lock_letters.py and video_steps.py in the same folder.
"""
import sys

import numpy as np

from lock_letters import slide, without_slow_changes
from video_steps import check_files, sound

RATE, PIECE, PIECES = 48000, 4096, 40
LASTS = 32.697826                                        # samples for one byte of Doom 3


def on_one_line(heard, file):
    """For every piece the place in the file less the place in the sound. Equal numbers mean the
    same line. Gives the most frequent number, and how many pieces have it to within two bytes."""
    starts = np.linspace(100, len(heard) - PIECE - 100, PIECES).astype(int)
    leads = np.array([int(slide(heard[start:start + PIECE], file).argmax()) - start
                      for start in starts])
    counts = (np.abs(leads[:, None] - leads) <= 2).sum(axis=1)
    best = int(counts.argmax())
    return leads[best], counts[best]


def main(video, program):
    wave = np.convolve(sound(video, RATE, 0), np.ones(33) / 33, "same")
    data = np.fromfile(program, np.uint8)
    middles = (np.arange(int(len(wave) / LASTS)) + 0.5) * LASTS
    heard = without_slow_changes(np.interp(middles, np.arange(len(wave)), wave))
    lead, count = on_one_line(heard, without_slow_changes(data[::-1]))
    first, last = max(lead, 0), min(lead + len(heard), len(data))      # counted from the end
    print(f"Doom 3: {count} of {PIECES} pieces lie on one line. It begins {first:,} bytes before the "
          f"end of the file\n   and plays {last - first:,} of {len(data):,} bytes, "
          f"{(last - first) / len(data):.1%}")
    _, count = on_one_line(heard, without_slow_changes(data))
    print(f"   CONTROL, forward: {count} of {PIECES}")
    seconds = len(wave) / RATE
    print(f"Hearthstone, from the line of lock_hearthstone.py: {seconds:.1f} seconds x 1,500 = "
          f"{seconds * 1500:,.0f} of 11,631,664 bytes, {seconds * 1500 / 11631664:.1%}")


if __name__ == "__main__":
    check_files(sys.argv[1:], __doc__, 2)
    main(*sys.argv[1:3])
