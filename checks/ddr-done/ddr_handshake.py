"""Compares the handshakes of DDR DONE with that of ZUFCHO. Written to be read.

    python3 ddr_handshake.py ♐DDR_DONE.mp4 ZUFCHO-VVUJIxHRHUU.webm

WHAT IT SHOWS. DDR DONE begins with the handshake, the sound of one second that ZUFCHO has at 2.81
seconds, unchanged. The sound at its end is not an unchanged copy.

HOW. The handshake of ZUFCHO is laid on every place of the first and of the last three seconds of
DDR DONE. The likeness (correlation) is 1 if two waves are the same, 0 if they are unrelated. At
the beginning the four quarters of the handshake are then compared one by one, to show that all of
it is there and at the same speed.

GIVEN. The place of the handshake in ZUFCHO. Its places in DDR DONE are not given.

CONTROL. The handshake played backward, which has the same pitches and the same loudness.

EXPECTED. At the beginning 0.99, 0.23 seconds after the start, and every quarter near 1. At the end
no more than the control gives.

WHAT IT DOES NOT SHOW. That the sound at the end is the same recording squeezed and lowered; the
page of the handshake tells how this was found. Who made DDR DONE: ZUFCHO was public, and could be
copied.

Needs Python 3, numpy and ffmpeg, and video_steps.py and same_sound.py in the same folder.
"""
import sys

import numpy as np

from same_sound import slide
from video_steps import check_files, sound

RATE = 44100
BEGIN, LENGTH = 2.81, 0.98                         # the handshake in ZUFCHO, right channel, seconds


def main(video, zufcho):
    handshake = sound(zufcho, RATE, 1)[int(BEGIN * RATE):int((BEGIN + LENGTH) * RATE)]
    whole = sound(video, RATE)
    stretches = (("first three seconds", 0, whole[:3 * RATE]),
                 ("last three seconds", len(whole) - 3 * RATE, whole[-3 * RATE:]))
    for title, first, stretch in stretches:
        fits = slide(handshake, stretch)
        place = int(np.abs(fits).argmax())
        backwards = np.abs(slide(handshake[::-1], stretch)).max()
        print(f"{title}: likeness {abs(fits[place]):.2f} at {(first + place) / RATE:.2f} s. CONTROL, "
              f"backward: {backwards:.2f}")
        if first:
            continue
        there = stretch[place:place + len(handshake)]
        quarters = zip(np.array_split(handshake, 4), np.array_split(there, 4))
        print("   its four quarters at this place:",
              " ".join(f"{abs(np.corrcoef(one, other)[0, 1]):.2f}" for one, other in quarters))


if __name__ == "__main__":
    check_files(sys.argv[1:3], __doc__, least=2)
    main(*sys.argv[1:3])
