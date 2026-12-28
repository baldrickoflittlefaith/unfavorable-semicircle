"""Shows that the left side of RECOVER's sound is one round of 1.73 seconds, played four times, and that
each of the two tones on the right begins together with a round. Written to be read.

    python3 recover_rounds.py "♐RECOVER-On5s_K6u104.webm"

HOW. 1. The left side is laid on itself, displaced by every time from 0.1 to 3.5 seconds. The
displacement at which it agrees best is the length of a round. 2. Each round begins with a jump, the
largest step of the wave within 8 heights. The program finds it in the first round and adds the length
of the round for the others. 3. On the right, a tone begins where silence ends.

CONTROLS. 1. The best displacement that is not a round. 2. How often would a tone that begins at a
random time come as near to the beginning of a round?

EXPECTED. 1: a round lasts 1.7294 seconds, with a likeness of 0.9966; the best other displacement
reaches 0.968, because the left side hums. The rounds agree at 0.9999 or more. 2: the tones begin
2.4 and 1.8 milliseconds before a round. By chance 0.28% and 0.21% of random times come as near.
Needs Python 3, numpy and ffmpeg, and video_steps.py in the same folder.
"""
import sys

import numpy as np

from video_steps import check_files, likeness, sound

RATE = 44100


def main(video):
    left, right = sound(video, RATE, 0), sound(video, RATE, 1)
    size = 2 ** 20
    products = np.fft.irfft(np.abs(np.fft.rfft(left, size)) ** 2, size)
    energy = np.r_[0, np.cumsum(left ** 2)]
    moves = np.arange(RATE // 10, int(3.5 * RATE))
    fits = products[moves] / np.sqrt(energy[len(left) - moves] * (energy[-1] - energy[moves]))
    length = int(moves[fits.argmax()])
    print(f"left: {len(left) / RATE:.3f} seconds. It agrees best with itself {length / RATE:.4f} "
          f"seconds later, at {fits.max():.4f}")
    off = np.abs((moves + length / 2) % length - length / 2) > RATE // 100
    print(f"   CONTROL, best displacement that is not a round: {fits[off].max():.3f}")
    step = np.abs(left[8:] - left[:-8])
    jump = int(step[:RATE // 5].argmax()) + 4
    rounds = [jump + k * length for k in range(5) if jump + k * length < len(left) - RATE // 10]
    for one, other in zip(rounds, rounds[1:]):
        long = min(length, len(left) - other)
        print(f"   round at {one / RATE:.4f} s and the next: likeness "
              f"{likeness(left[one:one + long], left[other:other + long]):.4f}")

    loud = np.abs(right) > 0.02
    quiet_before = np.r_[0, np.cumsum(loud)]
    begins = [k for k in np.flatnonzero(loud)
              if quiet_before[k] - quiet_before[max(0, k - RATE // 4)] == 0]
    print(f"right: {len(begins)} tones")
    chance = 1.0
    for begin in begins:
        apart = min((begin - r for r in rounds), key=abs)
        share = min(1.0, (2 * abs(apart) + 1) / length)
        chance *= share
        print(f"   a tone begins at {begin / RATE:.4f} s, {apart / RATE * 1000:+.1f} thousandths of a "
              f"second from the beginning of a round. CONTROL, so near at a random time: {share:.2%}")


if __name__ == "__main__":
    check_files(sys.argv[1:2], __doc__)
    main(sys.argv[1])
