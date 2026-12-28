"""Shows by which rule the bytes of a file were turned into sound in the noises of season 15. Five
rules of the list that Audacity offers are told apart. Written to be read.

    python3 number_formats.py NOISE.mp4 [NOISE.mp4 ...]

THE RULES. A byte is a number from 0 to 255. Read as "unsigned 8 bit", 0 is the lowest height of the
wave and 255 the highest. Read as "signed 8 bit", 0 is the middle, 127 the highest and 128 the lowest.
"A-law" and "mu-law" are two tables used in telephones (ITU-T G.711). "Signed 16 bit" makes one
height of two bytes. The same file therefore sounds different under every rule.

TEST 1, for Unreal files. They begin with an alphabetical list of names. Each entry is the length
of the name with a closing zero, as four bytes, then the letters, then the zero. Three neighboring
names of the engine are turned into sound by every rule and laid on every place of the noise. The
LIKENESS (correlation) is 1 for equal waves and about 0 for unrelated ones; short pieces with many
zeros reach high values by chance. At the best place the program also gives the DISTANCE, the mean
difference between the wave and the heights expected, on a scale from -1 to 1. It is needed, because
unsigned and signed 8 bit give letters the same wave, one whole unit higher or lower. The right rule
has both the highest likeness and the least distance. Two runs of names are tried, because not
every file has the same ones.

TEST 2, for JPEG pictures. One layer of such a picture holds a single bit for each block and color.
Where brightness is 1 and both colors are 0, the bits run 100100100..., which are the bytes 146, 73
and 36 over and over. The program looks through the whole noise for the 48 heights that best repeat
every three heights and are not level, and compares their three means with what each rule makes of
the three bytes.

EXPECTED
    176309   test 1, signed 8 bit         990284   test 1, signed 16 bit
    150399   test 1, A-law                719594   test 1, signed 16 bit
    192733   test 2, unsigned 8 bit       958540   test 2, A-law
    657683   test 2, mu-law
CONTROL. The other four rules, and in test 1 the names in the opposite order of letters. The sixth
rule of season 15, GSM 6.10, turns 33 bytes into 160 heights and is shown by gsm_same_file.py.

GIVEN. That these noises were played at 44,100 heights a second, as nearly all of season 15. The
program does not use a place or a length found by another program.

Needs Python 3, numpy, ffmpeg and video_steps.py in the same folder.
"""
import sys

import numpy as np

from video_steps import check_files, sound

RATE = 44100
RUNS = [["EdGraphPin", "EdGraphPinType", "EdGraphSchema_K2", "EditedObject"],
        ["EdGraphPin", "EditedObject", "EEdGraphPinDirection"]]
ONE_AND_TWO_ZEROS = [146, 73, 36]                  # 10010010 01001001 00100100


def telephone_tables():
    """The two tables of ITU-T G.711: the height for each of the 256 bytes."""
    a_law, mu_law = np.zeros(256), np.zeros(256)
    for byte in range(256):
        turned = byte ^ 0x55
        size, step = (turned & 15) * 16 + 8, (turned >> 4) & 7
        size = size if step == 0 else (size + 256) << (step - 1)
        a_law[byte] = size if turned & 0x80 else -size
        turned = 255 - byte
        size = ((((turned & 15) << 3) + 132) << ((turned >> 4) & 7)) - 132
        mu_law[byte] = -size if turned & 0x80 else size
    return a_law / 32768, mu_law / 32768


A_LAW, MU_LAW = telephone_tables()
ONE_BYTE = {"unsigned 8 bit": (np.arange(256) - 128) / 128,
            "signed 8 bit": ((np.arange(256) + 128) % 256 - 128) / 128,
            "A-law": A_LAW, "mu-law": MU_LAW}


def as_heard(heights):
    """Without the pitches above 15,600 hertz, which the video does not keep."""
    around = np.arange(-12, 13)
    smooth = np.sinc(0.71 * around) * np.hamming(25)
    return np.convolve(heights, smooth / smooth.sum(), "same")


def readings(content):
    """The bytes as sound under every rule. Two bytes can be paired in two ways."""
    row = np.frombuffer(content, np.uint8)
    for name, table in ONE_BYTE.items():
        yield name, table[row]
    for first in (0, 1):
        pairs = row[first:first + (len(row) - first) // 2 * 2]
        yield "signed 16 bit", pairs.view("<i2") / 32768


def highest(noise, piece):
    """The highest likeness of the piece with any place of the noise, and the distance there."""
    piece = as_heard(piece)[2:-2]                  # the ends would need the bytes beside them
    windows = np.lib.stride_tricks.sliding_window_view(noise, len(piece))
    best = (0.0, 9.0)
    for part in np.array_split(windows, len(windows) // 20000 + 1):
        some = part - part.mean(axis=1, keepdims=True)
        fits = some @ (piece - piece.mean()) / np.sqrt(
            np.maximum((some ** 2).sum(axis=1), 0.02 * len(piece) * noise.var()) *
            ((piece - piece.mean()) ** 2).sum())
        top = int(fits.argmax())
        best = max(best, (fits[top], np.abs(part[top] - piece).mean()))
    return best


def names(noise):
    result = {}
    for run in RUNS:
        content = b"".join((len(name) + 1).to_bytes(4, "little") + name.encode() + b"\0"
                           for name in run)
        turned = b"".join((len(name) + 1).to_bytes(4, "little") + name[::-1].encode() + b"\0"
                          for name in run)
        for (rule, piece), (_, backwards) in zip(readings(content), readings(turned)):
            now = (*highest(noise, piece), highest(noise, backwards)[0])
            result[rule] = max(result.get(rule, (0, 0, 0)), now)
    return result


def three_heights(noise):
    """The three means of the 48 heights that best repeat every three heights."""
    windows = np.lib.stride_tricks.sliding_window_view(noise, 48).reshape(-1, 16, 3)
    means = windows.mean(axis=1)
    uneven = windows.std(axis=1).mean(axis=1)
    uneven[np.ptp(means, axis=1) < 0.3] = 9        # level places say nothing
    place = int(uneven.argmin())
    return means[place], uneven[place], place


def main(videos):
    for video in videos:
        noise = sound(video, RATE)
        loud = np.flatnonzero(np.abs(noise) > 0.02)
        # The first 1,600 heights hold the pause that the coding of the video puts in front
        noise = noise[1600:loud[-1]]
        print(f"{video}, {len(noise):,} heights")
        found = names(noise)
        print("   1. names of the engine, likeness, distance (CONTROL, letters turned):")
        print("      " + ";  ".join(f"{rule} {here:.2f}, {gap:.2f} ({turned:.2f})"
                                    for rule, (here, gap, turned) in found.items()))
        heights, uneven, place = three_heights(noise)
        print(f"   2. best row of three heights, at {place:,}: "
              + ", ".join(f"{h:+.2f}" for h in heights) + f" (uneven by {uneven:.2f})")
        apart = {}
        for rule, table in ONE_BYTE.items():
            three = table[ONE_AND_TWO_ZEROS]
            apart[rule] = min(np.abs(heights - np.roll(three, k)).mean() for k in range(3))
        print("      distance from the bytes 146, 73, 36: "
              + ";  ".join(f"{rule} {gap:.2f}" for rule, gap in apart.items()), flush=True)


if __name__ == "__main__":
    check_files(sys.argv[1:], __doc__)
    main(sys.argv[1:])
