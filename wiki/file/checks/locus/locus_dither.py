"""Shows that the WAV file heard in LOCUS was saved by the sound editor Audacity: the faint noise
that the program adds can be calculated in advance. Written to be read.

    python3 locus_dither.py libcef.dll "♐LOCUS 3-sQApUD4U2Hc.webm"

WHAT IS HEARD. The maker opened the file libcef.dll as sound, saved it as a WAV file, and opened
this again, one height for each byte (locus_library.py explains it and says where the file is
lawfully found). In a WAV file each height takes two bytes. The high byte is the byte of
libcef.dll. The low byte would always be 0, if the program had not added a faint noise, called
dither. Every second height of LOCUS is therefore noise alone, and this program calculates it.

HOW, by Audacity's published code. For each value two random numbers are drawn, added, and 1 is
subtracted. The last five rounding errors are added, times five fixed numbers, and the sum is
rounded. The new rounding error is kept. At every 220,500th value the program begins a new block
and forgets the errors, while the random numbers run on. They follow the rule of Microsoft's C
library: last number x 214,013 + 2,531,011, of which 32 bits are kept. One starting number thus
fixes every random number in all twelve soundtracks of LOCUS. The program calculates the first
1,500 values of every block in the video, and compares them with the sound.

GIVEN. The starting number, 1479098033, and the byte of the file with which each video begins.
Both were found by long searches.

CONTROLS. The random numbers shifted by one, the noise of the next value, no noise, and 20 other
starting numbers.

THE READING MOMENT. The exact beginning of a height is not known, and the noise can be read only near
the right moment. The rule for choosing it was changed twice while this program was written, each
time after a weaker result. The rule that stands here takes the moment at which the second heights
look most like those of a file without noise. The calculated noise plays no part in it, and the
controls are read at the same moment.

EXPECTED. For LOCUS 3 all 21 blocks agree with the calculation, in the middle case at 0.957.
Shifted by one 0.212, next value -0.144, no noise 0.324, other starting numbers 0.221 at most.
LOCUS 0, 1, 4, 8, 9, 12, 13 and 15 can be named in its place: 0.938 to 0.957, other starting
numbers 0.409 at most. SoX and FFmpeg calculate their noise by other rules. A program built from
Audacity's code would leave the same trace.

Needs Python 3, numpy and ffmpeg, and video_steps.py and locus_library.py in the same folder.
"""
import re
import sys

import numpy as np

from locus_library import a_law, recognise
from video_steps import check_files, likeness, sound

START_NUMBER = 1479098033
LIBRARY_BEGINS = 18_296_400          # place of libcef.dll in the WAV file, in values
# For each LOCUS: the byte of libcef.dll with which it begins, and which height of the sound,
# counted from 0, plays that byte
BEGINS = {"3": (1_810_548, 14), "1": (6_527_445, 15), "15": (11_244_341, 15),
          "12": (15_961_237, 14), "8": (20_678_133, 14), "0": (28_143_578, 14),
          "13": (42_294_341, 15), "4": (47_011_237, 14), "9": (56_445_030, 15)}
BLOCK = 220_500                      # values that Audacity saves at a time
COUNT = 1500                         # values compared in each block
RATE, A_SECOND = 8640, 360           # heights read, and heights of the WAV file's bytes a second
FEEDBACK = [np.float32(number) for number in (2.033, -2.165, 1.959, -1.590, 0.6149)]
LAW = np.array([a_law(byte) for byte in range(256)], float)


def random_after(number, draws):
    """The state of the random numbers after so many draws, without making them one by one."""
    times, plus, step_times, step_plus = 1, 0, 214013, 2531011
    while draws:
        if draws & 1:
            times, plus = times * step_times % 2**32, (plus * step_times + step_plus) % 2**32
        step_plus = (step_times + 1) * step_plus % 2**32
        step_times = step_times * step_times % 2**32
        draws >>= 1
    return (times * number + plus) % 2**32


def saved(data, first, start_number=START_NUMBER, draws_late=0):
    """The WAV file's values for these bytes, the first of which begins a block."""
    state = random_after(start_number, 2 * first + draws_late)
    errors, result = [np.float32(0)] * 5, []
    one, half = np.float32(32767), np.float32(0.5)
    for byte in data.tolist():
        noise = np.float32(0)
        for _ in range(2):
            state = (state * 214013 + 2531011) % 2**32
            noise += np.float32(state >> 16 & 32767) / one - half
        wanted = np.float32((byte - 128) * 256)
        for number, error in zip(FEEDBACK, errors):
            wanted = wanted + error * number
        value = int(np.rint(wanted + noise))
        errors = [wanted - np.float32(value)] + errors[:4]
        result.append(max(value, -32768))
    return np.array(result)


def without_slow_changes(heights):
    """A video does not keep very low tones: each height less the average of the 9 around it."""
    average = np.convolve(heights, np.ones(9) / 9, "same")
    return (heights - average)[8:-8]


def heard_as(values):
    """Low byte and high byte of each value, one after the other, as heights by A-law."""
    pairs = np.stack([LAW[values & 255], LAW[values >> 8 & 255]], axis=1)
    return without_slow_changes(pairs.ravel())


def main(library, video):
    data = np.frombuffer(recognise(library)[0], np.uint8)
    name = re.search(r"LOCUS (\d+)", video)
    if not name or name[1] not in BEGINS:
        sys.exit("The video must be LOCUS " + ", ".join(sorted(BEGINS, key=int)) + ".")
    first_byte, first_height = BEGINS[name[1]]
    begins = LIBRARY_BEGINS + first_byte           # the video's first byte, in the WAV file
    blocks = range(BLOCK * (begins // BLOCK + 1), begins + 4_700_000, BLOCK)
    print("   time in the video   the noise, as calculated   shifted by a draw   of the next value"
          "   without it")
    results, others = [], []
    for block in blocks:
        height = first_height + 2 * (block - begins) - 1        # its low byte
        second = height / A_SECOND
        place = block - LIBRARY_BEGINS
        part = data[place:place + COUNT]
        wave = sound(video, RATE, 0, second - 0.1, COUNT * 2 / A_SECOND + 0.3)
        step = RATE // A_SECOND
        # The exact beginning of a height is known to within two heights. Between two heights the
        # sound is a mixture, in which the loud high bytes drown the noise. So the moment is
        # taken at which the second heights look most like those of a file without noise. The
        # calculated noise plays no part in this choice
        plain = heard_as(np.array([(int(byte) - 128) * 256 for byte in part]))
        starts = range(round(0.1 * RATE) - 2 * step, round(0.1 * RATE) + 2 * step + 1)
        readings = [without_slow_changes(wave[start::step][:2 * COUNT]) for start in starts]
        first_low = slice(0, None, 2)              # the noise stands at every second height
        readings = [heights for heights in readings if likeness(heights, plain) > 0.5]
        if not readings:
            print(f"   {second:12.2f} s   the file was not recognized here")
            continue
        reading = max(readings, key=lambda heights: likeness(heights[first_low],
                                                             plain[first_low]))

        def score(values):
            return likeness(heard_as(values)[first_low], reading[first_low])

        row = [score(saved(part, block)), score(saved(part, block, draws_late=1)),
               score(saved(part, block + 1)), likeness(plain[first_low], reading[first_low])]
        results.append(row)
        print(f"   {second:12.2f} s   {row[0]:15.3f} {row[1]:23.3f} {row[2]:19.3f} {row[3]:14.3f}",
              flush=True)
        if len(others) < 60:
            chance = np.random.default_rng(len(results))
            others += [score(saved(part, block, int(number)))
                       for number in chance.integers(1, 2**31, 20)]
    if not results:
        sys.exit("The file was not recognized in this video.")
    results = np.array(results)
    middle = np.median(results, axis=0)
    print(f"in the middle case {middle[0]:.3f}; shifted {middle[1]:.3f}, next value {middle[2]:.3f},"
          f" no noise {middle[3]:.3f}")
    print(f"CONTROL, 20 other starting numbers in three blocks: {max(others):.3f} at most")


if __name__ == "__main__":
    check_files(sys.argv[1:3], __doc__, least=2)
    main(sys.argv[1], sys.argv[2])
