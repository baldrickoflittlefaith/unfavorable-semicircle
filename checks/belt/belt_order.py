"""Shows that the soundtracks of BELT 4, 14, 15 and 9 follow one another. Written to be read.

    python3 belt_order.py "BELT 4.mp4" "BELT 14.mp4" "BELT 15.mp4" "BELT 2.mp4" "BELT 9.mp4"

The five files are given in this order.

THE DIFFICULTY. The music repeats itself every 4.5 seconds, so the beginning of one soundtrack can
resemble the end of another at any loop, although the two do not belong together. Likeness alone
therefore proves nothing.

WHAT COUNTS. If soundtrack B goes on where A stops, the beginning of B, found again near the end of
A, lies a whole number of loops before that end, less a short overlap. The files were all made in
one way, so the overlap must be the same at every true join. Two soundtracks that only share loops
can leave any remainder between 0 and the 4,545 thousandths of a second of a loop.

HOW. 1. The length of the loop is measured at the end of BELT 14: the displacement from 2 to 12
seconds at which the last 40 seconds resemble themselves best. If this is two loops, it is halved.
2. For 4 and 14, and for 14 and 15, seconds 0.5 to 3 of the later sound are laid on every place of
the last 40 seconds of the earlier one. Likeness is 1 for the same wave and 0 for unrelated ones.
The distance of the best place from the end is divided by the loop, and the remainder is printed.
3. BELT 15 and 9 do not fit each other directly. BELT 2 lies across this join: it begins inside 15
and goes on into 9. Its beginning is found in 15 and the beginning of 9 in it, which gives the
place of 9 against the end of 15 without any loop. Here the first 30 seconds are compared, because
a longer piece also shows which of the loops is meant.

4. Every file begins with a short silence. Its length is measured, up to the first height above
0.002, where 1 is full height.

CONTROL. Step 2 for the 15 other ordered pairs of 2, 4, 9, 14 and 15 that are no claimed join. Their remainders should be spread between 0 and 4,545.

EXPECTED. The three joins leave 55.2 thousandths each: the later file begins that long before the
end of the earlier one. Its first 46 to 47 thousandths are silent, so that the two sounds meet with
hardly any overlap, and nothing is missing between them. Of the 15 other pairs none comes within 80
thousandths of it. The four soundtracks together last 24 minutes 42 seconds, without the overlaps.

GIVEN. The order to be tested, which mnat published on December 25, 2026.

Needs Python 3, numpy and ffmpeg, and video_steps.py in the same folder.
"""
import sys

import numpy as np

from video_steps import check_files, sound

RATE = 22050
END = 40                                   # seconds at the end of a soundtrack that are searched
FIRST, LAST = 0.5, 3.0                     # part of the beginning that is looked for, in seconds


def slide(piece, whole):
    """The likeness of a piece with every place of a longer sound."""
    count, size = len(piece), len(whole) + len(piece)
    piece = piece - piece.mean()
    products = np.fft.irfft(np.fft.rfft(whole, size) * np.conj(np.fft.rfft(piece, size)), size)
    sums, squares = np.r_[0, np.cumsum(whole)], np.r_[0, np.cumsum(whole ** 2)]
    power = squares[count:] - squares[:-count] - (sums[count:] - sums[:-count]) ** 2 / count
    return products[:len(power)] / np.sqrt(np.maximum(power, 1e-9) * (piece @ piece))


def length_of_loop(wave):
    """The displacement at which the end of a sound resembles itself best, in heights."""
    end = wave[-END * RATE:] - wave[-END * RATE:].mean()
    products = np.fft.irfft(np.abs(np.fft.rfft(end, 2 * len(end))) ** 2)[:len(end)]
    products = products / (len(end) - np.arange(len(end)))         # fewer pairs at long distances
    best = 2 * RATE + int(products[2 * RATE:12 * RATE].argmax())
    return best / 2 if best > 8 * RATE else best


def begins_in(later, earlier, from_end, last=LAST):
    """Where the beginning of one sound lies in another, in heights from its start, and the
    likeness. Only the last `from_end` heights are searched. The piece ends at `last` seconds."""
    start = len(earlier) - from_end
    likeness = slide(later[int(FIRST * RATE):int(last * RATE)], earlier[start:])
    best = int(likeness.argmax())
    return start + best - int(FIRST * RATE), likeness[best]


def main(videos):
    names = [4, 14, 15, 2, 9]
    waves = {name: sound(video, RATE, 0).astype(float) for name, video in zip(names, videos)}
    loop = length_of_loop(waves[14])
    print(f"1. a loop lasts {loop / RATE:.4f} s")

    def remainder(earlier, later):
        place, likeness = begins_in(waves[later], waves[earlier], END * RATE)
        return (len(waves[earlier]) - place) % loop / RATE * 1000, likeness

    print("2. what is left when whole loops are taken off, in thousandths of a second")
    for earlier, later in ((4, 14), (14, 15)):
        rest, likeness = remainder(earlier, later)
        print(f"   {earlier} and {later}: {rest:.1f}, likeness {likeness:.2f}")
    in_15, likeness_15 = begins_in(waves[2], waves[15], END * RATE, 30)
    in_2, likeness_2 = begins_in(waves[9], waves[2], len(waves[2]), 30)
    overlap = (len(waves[15]) - in_15 - in_2) / RATE * 1000
    print(f"3. BELT 2 begins {in_15 / RATE:.4f} s into 15 (likeness {likeness_15:.2f}), and 9 "
          f"begins {in_2 / RATE:.4f} s into 2 ({likeness_2:.2f})\n"
          f"   15 and 9 therefore overlap by {overlap:.1f}")
    others = {}
    for earlier in names:
        for later in names:
            if earlier != later and (earlier, later) not in ((4, 14), (14, 15), (15, 9), (15, 2),
                                                             (2, 9)):
                others[earlier, later] = remainder(earlier, later)[0]
    print(f"   CONTROL, {len(others)} other pairs: "
          + ", ".join(f"{rest:.0f}" for rest in sorted(others.values())))
    silence = {name: np.flatnonzero(abs(waves[name]) > 0.002)[0] / RATE * 1000
               for name in (14, 15, 9)}
    print("4. silence at the beginning of the later files, in thousandths of a second: "
          + ", ".join(f"{name}: {length:.1f}" for name, length in silence.items()))
    total = sum(len(waves[name]) for name in (4, 14, 15, 9)) / RATE
    print(f"5. the four together last {total // 60:.0f} minutes {total % 60:.1f} seconds")


if __name__ == "__main__":
    check_files(sys.argv[1:], __doc__, 5)
    main(sys.argv[1:6])
