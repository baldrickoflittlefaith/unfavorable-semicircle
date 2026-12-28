"""Finds out from which public copy of a sound a third video was made. Written to be read.

    python3 which_copy.py ROOT "♐LOCUS 12-PZOFovTHi3c.webm" "♐LOCUS 12.mp4" ♐ROOT.webm
    python3 which_copy.py RUN ZUFCHO-VVUJIxHRHUU.webm ♐HARVEST-Zi0Xvn2AeFc.webm ♐RUN.mp4
            "♐DUAL 5-yRm1LNID5sc.mp4"                                       (the last two in one line)

BACKGROUND. YouTube compresses every video that it receives, and each compression adds small
errors of its own to the sound. ROOT, on the disputed third channel, has the sound of LOCUS 12, a
video of the second channel, which YouTube offered in two forms (WebM and MP4). RUN, on the same
disputed channel, begins with the noise with which ZUFCHO and HARVEST of the second channel begin.

THE TEST. If a video was made from YouTube's copy, it holds the errors of that copy. If it was made
from the author's own file, it holds the errors of neither.

HOW. The third sound is written as a x (first copy) + b x (second copy), with the a and b that fit
best. Made from the first copy: a = 1 and b = 0. Made from the author's file: the errors of both
copies are foreign to it, and it lies between them, near 0.5 and 0.5. The sounds are first laid on
each other, exactly to a hundredth of a sample.

GIVEN. The times of the pieces, and the pitches that are compared. For ROOT these are 500 to 3,000
hertz. Below 400 hertz the two copies are so nearly the same, and ROOT's lowest pitches were so
changed by a filter, that the shares come out unsteady, between 0.6 and 1.2.

CONTROLS. ROOT: the average of the two copies, which stands for the author's file, gives 0.5 and
0.5. RUN: the same noise in DUAL 5, a video of the accepted second channel.

EXPECTED. ROOT: a = 0.96 or a little more, b = 0.02. RUN: a = 0.95, DUAL 5: 0.55.
For ROOT the colors of the first 3,000 frames are compared as well: likeness 1.00.
The result shows that nothing unpublished was needed for ROOT and RUN. It does not show who made
them.

Needs Python 3, numpy, ffmpeg and video_steps.py. The videos are fetched with get_files.py; LOCUS
12 and ROOT are large.
"""
import sys

import numpy as np

from video_steps import check_files, colours, likeness, sound

# name: samples a second, seconds in a piece, the beginnings of the pieces in the first copy, how
#       many seconds earlier and later the others are searched, lowest and highest pitch, side of
#       the first copy and of the others
CASES = {
    "ROOT": (8000, 60, (3000, 11000, 19000, 25000), 2.0, 500, 3000, None, None),
    "RUN": (44100, 0.46, (3.32,), None, 150, 2500, 1, 0),
}


def lay_on(piece, wave, rate, low, high):
    """The stretch of the wave that fits the piece best, moved by parts of a sample and made
    equally loud, as pitches. Also its likeness with the piece."""
    length = len(piece)
    size = 2 ** int(np.ceil(np.log2(len(wave) + length)))
    products = np.fft.irfft(np.fft.rfft(wave, size) * np.conj(np.fft.rfft(piece, size)), size)
    squares = np.r_[0, np.cumsum(wave ** 2)]
    strength = np.sqrt(squares[length:] - squares[:-length]) + 1e-3
    place = int(np.argmax(np.abs(products[:len(strength)] / strength)))
    window = np.hanning(length)
    hertz = np.fft.rfftfreq(length, 1 / rate)
    band = (hertz > low) & (hertz < high)
    model = np.fft.rfft(piece * window)[band]
    found = np.fft.rfft(wave[place:place + length] * window)[band]
    # A move by part of a sample turns every pitch by an angle that grows with the pitch
    def turned(move):
        return found * np.exp(2j * np.pi * hertz[band] / rate * move)

    def agreement(move):
        return abs(np.vdot(model, turned(move)))

    move = max(np.linspace(-1, 1, 41), key=agreement)
    for finer in (0.01, 0.001):
        move = max(move + finer * np.arange(-5, 6), key=agreement)
    fit = agreement(move)
    found = turned(move)
    alike = fit / np.linalg.norm(found) / np.linalg.norm(model)
    # equally loud, and the same way up
    return found * (np.vdot(found, model) / np.vdot(found, found)).real, alike


def shares(third, first, second):
    """a and b in: third = a x first + b x second."""
    both = np.stack([first, second], axis=1)
    return np.linalg.lstsq(np.r_[both.real, both.imag], np.r_[third.real, third.imag],
                           rcond=None)[0]


def main(name, first, second, *thirds):
    rate, seconds, begins, around, low, high, side, other_side = CASES[name]
    if name == "ROOT":
        one, other = (colours(video, 3000).mean(axis=1) for video in (first, thirds[0]))
        moves = {move: likeness(one[60:2900], other[60 + move:2900 + move])
                 for move in range(-60, 61)}
        best = max(moves, key=moves.get)
        rest = max(value for move, value in moves.items() if abs(move - best) > 3)
        print(f"colors of the frames: likeness {moves[best]:.4f} at {best} frames later. "
              f"CONTROL, best more than 3 frames away {rest:.4f}")
    for begin in begins:
        piece = sound(first, rate, side, begin, seconds)
        window = np.hanning(len(piece))
        hertz = np.fft.rfftfreq(len(piece), 1 / rate)
        model = np.fft.rfft(piece * window)[(hertz > low) & (hertz < high)]

        def bring(video, which):
            if around is None:                                    # searched in the first 8 seconds
                wave = sound(video, rate, which, 0, 8)
            else:
                wave = sound(video, rate, which, begin - around, seconds + 2 * around)
            return lay_on(piece, wave, rate, low, high)

        other, alike = bring(second, other_side)
        print(f"piece at {begin} s; likeness of the two copies {alike:.4f}")
        for video in thirds:
            third, alike = bring(video, other_side)
            a, b = shares(third, model, other)
            print(f"   {video}: {a:.2f} x first copy + {b:.2f} x second copy; likeness with the "
                  f"first {alike:.4f}")
        middle = (model + other) / 2
        a, b = shares(middle, model, other)
        print(f"   CONTROL, the average of the copies: {a:.2f} and {b:.2f}")


if __name__ == "__main__":
    if len(sys.argv) < 5 or sys.argv[1] not in CASES:
        sys.exit(__doc__)
    check_files(sys.argv[2:], __doc__)
    main(*sys.argv[1:])
