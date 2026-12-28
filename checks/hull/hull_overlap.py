"""Shows that two pieces of one file are played at the same time in HULL, from 12.1 to 15.9 seconds.
Written to be read.

    python3 hull_overlap.py HULL.webm 150399.mp4

BACKGROUND. hull_file.py finds the file of HULL in the clip 150399: up to 0:12.1 one piece of it
is played, and from 0:15.95 another. This program asks what is heard in between.

HOW. Each piece has a line: so many seconds in HULL are so many bytes in the file. Both lines are
continued into the time between the pieces. For every half second the sound is read at the clock of the
piece and compared with the bytes that the line names (correlation: 1 for the same wave, 0 for an
unrelated one). If both pieces go on, both agree there, each less well than alone, because the other
disturbs it.

GIVEN. The clock, 1,829.725 bytes a second, and the times of the two pieces, from hull_file.py.

CONTROL. The stretch between the pieces is laid on every other place of the file.

EXPECTED. Alone, the pieces reach about 0.6 and 0.7. In between both reach 0.15 to 0.5 at the place
that their own line names. For both this place is the best of the whole file, by 0.23 to 0.20 for the
first piece, which is narrow, and by 0.30 to 0.14 for the second. Before and after, the
piece that is not played yet or no longer has about 0.

Needs Python 3, numpy and ffmpeg, and hull_file.py in the same folder.
"""
import os
import sys

import numpy as np

import hull_file as steps

SAMPLES, RATE = steps.SAMPLES, steps.RATE
BETWEEN = 12.2, 15.85                                     # seconds


def start_of_clock(wave, begin, end):
    """The first moment of the clock, in seconds: the one at which the heights differ most."""
    count = int((end - begin) * RATE)
    starts = begin + np.arange(0, 1, 0.05) / RATE
    return max(starts, key=lambda start: read(wave, start, np.arange(count)).std())


def read(wave, start, numbers):
    return np.interp((start + numbers / RATE) * SAMPLES, np.arange(len(wave)), wave)


def main(hull, clip):
    wave, file = steps.wave_of(hull), steps.wave_of(clip)
    file = np.maximum(file, np.median(file))           # as in hull_file.py
    for name, begin, end in (("first piece, 0.85 to 12.1 s", 0.85, 12.1),
                             ("second piece, 15.95 to 20.3 s", 15.95, 20.3)):
        start = start_of_clock(wave, begin, end)
        piece = read(wave, start, np.arange(int((end - begin) * RATE)))
        place = int(steps.likeness_at_every_place(file, piece).argmax())
        print(name + ", its line continued. Likeness in each half second from")
        values = []
        for second in np.arange(11, 17, 0.5):
            numbers = np.arange(np.ceil((second - start) * RATE),
                                (second + 0.5 - start) * RATE).astype(int)
            values.append(np.corrcoef(read(wave, start, numbers), file[place + numbers])[0, 1])
        print("   " + "  ".join(f"{second:g}: {value:.2f}"
                                for second, value in zip(np.arange(11, 17, 0.5), values)))
        numbers = np.arange(np.ceil((BETWEEN[0] - start) * RATE),
                            (BETWEEN[1] - start) * RATE).astype(int)
        everywhere = steps.likeness_at_every_place(
            file, np.clip(read(wave, start, numbers), -1, 0.3))      # peaks add up in both pieces
        best = int(everywhere.argmax())
        _, other = steps.best_places(everywhere, everywhere.max() - 1e-9, 200)
        print(f"   12.2 to 15.85 s as a whole: best at {best:,} with {everywhere[best]:.2f}; the line "
              f"names {place + numbers[0]:,}. CONTROL, best other place {other:.2f}")


if __name__ == "__main__":
    if len(sys.argv) != 3 or not all(os.path.isfile(name) for name in sys.argv[1:]):
        sys.exit(__doc__)
    main(*sys.argv[1:3])
