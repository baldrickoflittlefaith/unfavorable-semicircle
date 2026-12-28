"""Shows that the sound of JALVINSACH is two sounds played at once, each made so loud that its wave
has only two heights. Written to be read.

    python3 two_sounds.py JALVINSACH-H1YIGZS9Ozs.webm ZUFCHO-VVUJIxHRHUU.webm

HOW. 1. Heights. Two overloaded sounds of equal strength, added together, rest at three heights:
both up, both down, and near zero where one is up and the other down. A single one rests at two.
The program counts the heights in a minute in which both should play, and in one with a single
sound. 2. Repetition. One of the two sounds is played again later. The program takes 20 seconds at
10:00 and looks for them from 1:08:20 on. 3. Opposite heights. If the first play is S + X and the
second is S + Y, where S is the sound they share, both can be at full height only with S on the
same side. So wherever both are at full height, they must be on the same side, whatever X and Y
are. The program counts this over 15 minutes. 4. The handshake. ZUFCHO plays a sound of about one
second that the community calls the handshake. It is slowed 51.416 times (48,000 values a second
played at 933.57), and laid on every place of the first and the last minute. Only places where
JALVINSACH is at full height are compared, because there both of its sounds are on the same side
and the side of each is known.

GIVEN. The times of the parts, and the slowing. The distance of the two plays and the places of the
handshake are not given.

CONTROLS. The count with the second play moved by 55 seconds. The handshake played backward.

EXPECTED. With both sounds, three heights; at 1:00:00, with one sound, one distance from zero. The
second play comes 3,609.523 seconds after the first. At 9 million places both plays are at full
height, and at 0.00% of them on opposite sides; in the control at 52%. The handshake fits at 0.93
at both ends, and played backward at 0.47 and 0.49.

Needs Python 3, numpy and ffmpeg, and video_steps.py in the same folder.
"""
import subprocess
import sys

import numpy as np

from video_steps import check_files, sound

RATE = 48000
FULL = 0.79                                        # a height above this is a full one
FIRST = 600                                        # seconds: where the first play is read
SEARCH = 4100                                      # seconds: where the search begins
LENGTH = 900                                       # seconds that are counted
SLOWING = 51.416
COARSE = 4000                                      # heights a second for the handshake
HANDSHAKE = (2.71, 1.18)                           # its begin and length in ZUFCHO, seconds
ENDS = (("first minute", 0, 1.0, 24.5), ("last minute ", 8280, 20.4, 25.2))   # begin of the part,
#                                                    then begin and length of the piece within it


def minutes(video, start):
    """LENGTH seconds of the sound, one minute at a time, to spare the memory."""
    command = ["ffmpeg", "-nostdin", "-v", "fatal", "-ss", str(start), "-i", video, "-map",
               "0:a:0", "-t", str(LENGTH), "-ac", "1", "-ar", str(RATE), "-f", "f32le", "-"]
    with subprocess.Popen(command, stdout=subprocess.PIPE) as process:
        while len(data := process.stdout.read(4 * 60 * RATE)) == 4 * 60 * RATE:
            yield np.frombuffer(data, "<f4")


def find(piece, heights):
    """The place at which a piece fits a longer sound best."""
    size = 2 ** int(np.ceil(np.log2(len(heights) + len(piece))))
    products = np.fft.irfft(np.fft.rfft(heights - heights.mean(), size)
                            * np.conj(np.fft.rfft(piece - piece.mean(), size)), size)
    return int(products[:len(heights) - len(piece)].argmax())


def lay_on(piece, handshake):
    """The likeness of the known sides of a piece (1, -1, or 0 if not known) with every place of
    the handshake: the highest, and its time."""
    known = (piece != 0).astype(float)
    padded = np.pad(handshake, len(piece))
    size = 2 ** int(np.ceil(np.log2(len(padded) + len(piece))))

    def slide(row, small):
        return np.fft.irfft(np.fft.rfft(row, size) * np.conj(np.fft.rfft(small, size)),
                            size)[:len(padded) - len(piece)]

    power = np.maximum(slide(padded ** 2, known), 0)
    fits = slide(padded, piece) / np.sqrt(np.maximum(power, 0.2 * power.max()) * known.sum())
    best = int(fits.argmax())
    return fits[best], (best - len(piece)) / COARSE / SLOWING


def main(video, other):
    print("1. share of the wave by its distance from zero, in tenths of the largest")
    for start, words in ((600, "10:00, both sounds "), (3600, "1:00:00, one sound ")):
        heights = np.abs(sound(video, RATE, start=start, seconds=60))
        count = np.histogram(np.minimum(heights / 0.95, 0.999), np.arange(0, 1.01, 0.1))[0]
        print(f"   {words}", " ".join(f"{share:4.0%}" for share in count / len(heights)))

    piece = sound(video, RATE, start=FIRST, seconds=20)
    place = find(piece, sound(video, RATE, start=SEARCH, seconds=220))
    apart = SEARCH - FIRST + place / RATE
    print(f"2. the second play begins {apart:,.3f} s after the first")

    print("3. places where both plays are at full height, and the share on opposite sides")
    for moved, words in ((0, "in place             "), (55, "CONTROL, 55 s later  ")):
        full = opposite = 0
        for first, second in zip(minutes(video, FIRST), minutes(video, FIRST + apart + moved)):
            both = (np.abs(first) > FULL) & (np.abs(second) > FULL)
            full += both.sum()
            opposite += np.sum(first[both] * second[both] < 0)
        print(f"   {words} {full:11,}   {opposite / full:7.2%}")

    print("4. the handshake at both ends")
    begin, length = HANDSHAKE
    handshake = sound(other, round(COARSE * SLOWING), 1, start=begin, seconds=length)
    for words, start, first, long in ENDS:
        heights = sound(video, COARSE, start=start + first, seconds=long)
        piece = np.where(np.abs(heights) > FULL, np.sign(heights), 0)
        right, place = lay_on(piece, handshake)
        wrong, _ = lay_on(piece, handshake[::-1])
        print(f"   {words}: likeness {right:.2f}, from {begin + place:.3f} s of ZUFCHO on. CONTROL, "
              f"played backward: {wrong:.2f}")


if __name__ == "__main__":
    check_files(sys.argv[1:3], __doc__, least=2)
    main(sys.argv[1], sys.argv[2])
