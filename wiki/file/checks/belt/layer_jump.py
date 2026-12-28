"""Shows that the high layer of BELT jumps by one round where video 14 goes over into 15, and the
low layer goes on. Written to be read.

    python3 layer_jump.py "⊕BELT 14.mp4" "⊕BELT 15.mp4"

WHY. The music repeats a loop of 4.54526 seconds, but not everything in it repeats at once. The
layer above 5,000 hertz comes back in the same form after three loops, the layer from 100 to 1,000
hertz after four. If 15 goes on where 14 stops, its beginning must lie a whole number of these
rounds after an equal passage in 14.

HOW. The sound of each layer is cut into pieces of one second. Each piece is laid on the sound one,
two, three and more loops earlier. The distances that are the same place in the round are averaged,
and each piece names its best. This is done inside 14, and again for the beginning of 15 laid on
the end of 14.

GIVEN. The length of the loop, the lengths of the two rounds, and that the files overlap by 0.0552
seconds. All were measured before (analysis/mnat-round19).

CONTROL. The same count inside 14, where nothing jumps.

EXPECTED. High layer: inside 14 three loops back is best for 21 of 24 pieces; from 14 to 15 two
loops back, for 21 of 24. The round is off by one loop. Low layer: four loops back is best in both, for 14
and 13 of 24, which is less clear.

NOT SHOWN. Why the layer jumps. One loop later and two loops earlier are the same in a round of
three.

Needs Python 3, numpy and ffmpeg, and video_steps.py in the same folder.
"""
import sys

import numpy as np

from video_steps import check_files, sound

RATE = 44100
LOOP, OVERLAP = 4.54526, 0.0552                    # seconds
LAYERS = (("5,000 to 15,000 hertz", 5000, 15000, 3), ("100 to 1,000 hertz", 100, 1000, 4))
STARTS = np.arange(12) * 0.95                      # when the 12 pieces begin, in seconds
# Loops back that are tried. The first 11 seconds of 15 are laid on 14, so that three loops, or 13.6
# seconds, are the least that keep every piece inside 14
INSIDE, ACROSS = np.arange(1, 7), np.arange(3, 9)
SLACK = 0.004                                      # seconds by which a place may be off


def only_pitches(wave, low, high):
    spectrum = np.fft.rfft(wave)
    hertz = np.fft.rfftfreq(len(wave), 1 / RATE)
    spectrum[(hertz < low) | (hertz > high)] = 0
    return np.fft.irfft(spectrum, len(wave))


def cut(wave, second, seconds=1.0):
    begin = int(second * RATE)
    return wave[begin:begin + int(seconds * RATE)]


def alike_near(piece, wave, second):
    """The best likeness of the piece with the wave within the slack around this second."""
    there = cut(wave, second - SLACK, 1 + 2 * SLACK)
    products = np.correlate(there, piece, "valid")
    power = np.convolve(there ** 2, np.ones(len(piece)), "valid")
    return (products / np.sqrt(power * (piece @ piece) + 1e-12)).max()


def votes(rows, distances, round_of):
    """How many pieces fit best 1, 2, 3 ... loops back, counted within one round."""
    means = np.array([[row[distances % round_of == rest].mean() for rest in range(round_of)]
                      for row in rows])
    count = np.bincount(means.argmax(axis=1), minlength=round_of)
    return "   ".join(f"{rest or round_of}: {count[rest]}" for rest in [*range(1, round_of), 0])


def main(before, after):
    for title, low, high, round_of in LAYERS:
        inside, across = [], []
        for side in (0, 1):
            one, other = sound(before, RATE, side), sound(after, RATE, side, seconds=75)
            one = only_pitches(one[-75 * RATE:], low, high)
            other = only_pitches(other, low, high)
            end = len(one) / RATE
            for start in STARTS:
                piece = cut(one, end - 1.2 - start)
                inside.append([alike_near(piece, one, end - 1.2 - start - loops * LOOP)
                               for loops in INSIDE])
                piece = cut(other, 0.3 + start)
                across.append([alike_near(piece, one, end - OVERLAP + 0.3 + start - loops * LOOP)
                               for loops in ACROSS])
        print(f"{title}, a round of {round_of} loops. Pieces that fit best so many loops back:")
        inside = votes(np.array(inside), INSIDE, round_of)
        across = votes(np.array(across), ACROSS, round_of)
        print(f"   CONTROL, inside 14:   {inside}   of {2 * len(STARTS)}")
        print(f"   from 14 to 15:        {across}   of {2 * len(STARTS)}")


if __name__ == "__main__":
    check_files(sys.argv[1:], __doc__, least=2)
    main(sys.argv[1], sys.argv[2])
