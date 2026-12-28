"""Shows that the one-channel sound of REVI on Twitter is the two sides of a stereo recording added
together. Written to be read.

    python3 revi_sides.py REVI.mp4 REVI-stereo.mp4

REVI.mp4 is the video from Twitter. REVI-stereo.mp4 is a copy on YouTube,
https://youtu.be/UY7M225eQ8A.

HOW. Both sides of the stereo copy are far too loud, so that each rests high (up) or low (down).
If the sound on Twitter is left + right, halved, then it must be up where both are up, down where
both are down, and near zero where they are opposite. The two copies are laid on each other, all
places are sorted by the state of the two sides, and the average height of the one-channel sound
is printed for each of the four states.

GIVEN. Nothing but the two files. The delay between them is found by the program.

CONTROL. The same with a wrong delay of 1,000 places, 23 thousandths of a second.

EXPECTED. +0.97, 0.00, 0.00 and -0.97. In the control all four lie between -0.16 and +0.17.

Needs Python 3, numpy and ffmpeg, and video_steps.py in the same folder.
"""
import sys

import numpy as np

from video_steps import check_files, likeness, sound

RATE = 44100
CLEARLY = 0.5                                     # a side is up or down beyond this height


def delay_between(one, other):
    """By how many places the second sound comes later than the first."""
    size = 2 ** int(np.ceil(np.log2(len(one) + len(other))))
    products = np.fft.irfft(np.fft.rfft(other, size) * np.conj(np.fft.rfft(one, size)), size)
    best = int(products.argmax())
    return best if best < size // 2 else best - size


def main(one_channel, stereo):
    single = sound(one_channel, RATE)
    left, right = sound(stereo, RATE, 0), sound(stereo, RATE, 1)
    print(f"the two sides of the stereo copy: likeness {likeness(left, right):.2f} (1 would be the "
          "same sound)")
    delay = delay_between(single, left + right)
    for words, moved in ((f"in place, {delay} samples later", delay),
                         ("CONTROL, 1,000 samples more", delay + 1000)):
        first = max(0, -moved)
        count = min(len(single) - first, len(left) - first - moved)
        heights = single[first:first + count]
        sides = [side[first + moved:first + moved + count] for side in (left, right)]
        print(f"{words}\n   left   right    places     average height in the one-channel sound")
        for a in (1, -1):
            for b in (1, -1):
                here = (a * sides[0] > CLEARLY) & (b * sides[1] > CLEARLY)
                print(f"   {'up  ' if a > 0 else 'down'}   {'up  ' if b > 0 else 'down'}   "
                      f"{here.sum():9,}   {heights[here].mean():+.3f}")


if __name__ == "__main__":
    check_files(sys.argv[1:3], __doc__, least=2)
    main(sys.argv[1], sys.argv[2])
