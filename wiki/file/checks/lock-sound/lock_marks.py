"""Counts the marks of file types in LOCK's sound, in the same sound backward, and in sounds without
any file. Written to be read.

    python3 lock_marks.py LOCK.mkv                 LOCK, LOCK backward, a deep hum
    python3 lock_marks.py LOCK.mkv BRING.webm      the same, and another soundtrack (or several)

WHAT IT IS ABOUT. Many files begin with a fixed mark. In April 2024 tukkek drew LOCK's sound as a
picture, turned every point into a 0 or a 1, and found such marks: 65 times that of a UTF-32 text, and
once each those of an icon and of a JPG picture. Of 32 fair coins each, one such mark would have
a chance of 1 in 5,400 in all of LOCK. Is that a sign of hidden files?

THE STEPS, as found by comparing the list of April 7, 2024, with the sound:
  1. the left side of the sound, reduced to one height for every 100 samples (480 a second)
  2. brightness = 1/2 - height/2, which is the picture with its colors inverted
  3. a bit is 1 if the brightness is 0.4 or more, and else 0
  4. every place is searched, not only every eighth

WHAT TO COMPARE. UTF-32's mark is 15 ones and then 17 zeros. If it stood for texts, other lengths, which
mean nothing, should be much rarer. And no mark should be found in a hum.

NOT SHOWN HERE. Where in LOCK the marks lie, and that none is the beginning of a file of that kind.

Needs Python 3, numpy and ffmpeg, no other file and no network.
"""
import os
import subprocess
import sys
import numpy as np

SAMPLES_TO_A_BIT = 100
CUT = 0.4
MARKS = {                                  # name: the first bytes of such a file
    "UTF-32 text": "ff fe 00 00",
    "icon": "00 00 01 00",
    "JPG picture": "ff d8 ff e0",
    "Windows program": "4d 5a",
    "GZIP": "1f 8b",
    "BZIP": "42 5a",
}
LONG = ["UTF-32 text", "icon", "JPG picture"]
KNOWN_PLACES = {"JPG picture": 206485, "icon": 740823}       # two places in tukkek's list


# ------------------------------------------------------------------ From the sound to bits

def left_side(video):
    """The heights of the wave of the left side, from -1 to 1, as many a second as the video has."""
    command = ["ffmpeg", "-nostdin", "-v", "error", "-i", video, "-map", "0:a:0",
               "-af", "pan=mono|c0=c0", "-f", "f32le", "-"]
    result = subprocess.run(command, stdout=subprocess.PIPE)
    heights = np.frombuffer(result.stdout, "<f4")
    if result.returncode or not len(heights):
        sys.exit(f"ffmpeg could not read the sound of {video!r}.")
    return heights


def one_in_a_hundred(heights):
    """
    Keeps one height of every 100. Everything faster than such a series can show is taken out before,
    as any sound program does. Each height becomes a weighted average of its 14,601 neighbors.
    """
    half = 7300
    distance = np.arange(-half, half + 1)
    limit = 0.9565 / SAMPLES_TO_A_BIT       # the highest tone kept, as a share of the highest possible
    weights = limit * np.sinc(limit * distance) * np.kaiser(len(distance), 10)
    weights = (weights / weights.sum()).astype(np.float32)
    padded = np.concatenate([np.zeros(half, np.float32), heights, np.zeros(half, np.float32)])
    windows = np.lib.stride_tricks.sliding_window_view(padded, len(weights))[::SAMPLES_TO_A_BIT]
    return np.concatenate([windows[i:i + 1000] @ weights for i in range(0, len(windows), 1000)])


def to_bits(heights):
    return 0.5 - heights / 2 >= CUT


# ------------------------------------------------------------------ Counting

def places(bits, pattern):
    """All places at which the pattern, a text of 0 and 1, begins."""
    text = bits.astype(np.uint8).tobytes()
    wanted = bytes(int(character) for character in pattern)
    found, place = [], text.find(wanted)
    while place >= 0:
        found.append(place)
        place = text.find(wanted, place + 1)
    return found


def as_bits(mark):
    return "".join(f"{int(byte, 16):08b}" for byte in mark.split())


def report(name, bits):
    print(f"\n{name}: {len(bits):,} bits, {bits.mean():.0%} of them ones")
    for kind, mark in MARKS.items():
        print(f"   {kind:16s}{len(places(bits, as_bits(mark))):6d}")
    lengths = [12, 13, 14, 15, 16, 17, 18]
    row = [len(places(bits, "1" * ones + "0" * (32 - ones))) for ones in lengths]
    print("   " + ", ".join(f"{ones} ones: {count}" for ones, count in zip(lengths, row)) +
          "   (each followed by zeros up to 32; only 15 ones is a mark)")
    return sum(len(places(bits, as_bits(MARKS[kind]))) for kind in LONG)


def main():
    if len(sys.argv) < 2 or sys.argv[1] in ("-h", "--help"):
        sys.exit(__doc__)
    for video in sys.argv[1:]:
        if not os.path.exists(video):
            sys.exit(f"There is no file {video!r}.\n{__doc__}")
    lock = to_bits(one_in_a_hundred(left_side(sys.argv[1])))
    totals = {"LOCK": report("LOCK", lock)}
    for kind, known in KNOWN_PLACES.items():
        answer = "yes" if known in places(lock, as_bits(MARKS[kind])) else "no"
        print(f"   the {kind} mark of tukkek's list, at bit {known:,}, is found again: {answer}")
    totals["LOCK backward"] = report("LOCK backward", lock[::-1])

    # The most regular sound without any content: one minute of a tone of ten waves a second
    hum = np.sin(2 * np.pi * 10 * np.arange(60 * 480) / 480 + 0.1)
    totals["the hum"] = report("One minute of a deep hum, ten waves a second", to_bits(hum))
    for video in sys.argv[2:]:
        name = os.path.basename(video)
        totals[name] = report(name, to_bits(one_in_a_hundred(left_side(video))))

    # Control that must fail: the same ones and zeros in a random order have no neighbours that are alike
    mixed = np.random.default_rng(1).permutation(lock)
    totals["LOCK's bits mixed"] = report("Control, LOCK's own bits in a random order", mixed)

    print("\nMARKS OF 32 BITS, all three kinds together")
    for name, count in totals.items():
        print(f"   {count:6d}  {name}")
    print("\nWhat it means. Marks appear where a sound stays high for a while and then low for a while.")
    print("A hum without any file has them too. Patterns without a meaning are as frequent as the mark.")
    print("Mixed bits have none, or hardly one: that is the case for which coin-toss odds are right.")


if __name__ == "__main__":
    main()
