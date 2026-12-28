"""Shows two things about HOLDOUT. Its 34 noises are slices of ONE long sound, cut in the order of the
letters. And this long sound is a computer file: the search index of an Unreal Engine Blueprint.
Written to be read.

    python3 read_holdout.py HOLDOUT.webm text.txt      reads the sound and saves the bare text
    python3 holdout_unreal.py HOLDOUT.webm text.txt BP_BrickSkySphere.uasset

BP_BrickSkySphere.uasset is a file of a public example game by another author. It is not the file of
HOLDOUT, only one of the same kind. The program only reads its bytes. It is at
https://raw.githubusercontent.com/AndrewScheidecker/BrickGame/HEAD/Content/Sky/BP_BrickSkySphere.uasset

STEP 1, the averages. HOLDOUT says a text with one noise a letter, 5,495 noises in all. text.txt
names the letter of each. All copies of a noise are laid over one another where they agree best,
and their mean is taken. The program also notes where each noise begins, against a steady clock, to
a fraction of a height of the wave.

STEP 2, the order. The square of the wave has a steady beat of 5,000 a second: the sound was made
from 5,000 values a second. If each noise began its own sound, the beat would stand anywhere in it.
If all are cut from one sound, letter number k begins k times 44,106.16 heights after a, and the
beat goes on through all of them. The program notes the place of the beat in each noise, takes away
what the number of the letter foretells, and prints how well the rest agree: 1 is perfect, 0 is
chance. The letters are numbered a to z, A to Z, space. Expected: 0.96. CONTROL: 1,000 random
orders of the same noises, which should reach 0.6 at most. The length of a slice is searched from
44,100 to 44,112, for the random orders as well.

STEP 3, the values. Of every four values the third is taken; the others belong to a silent channel
and to the small half of a number of two bytes. What remains is a smooth wave with 1,250 numbers a
second. It holds bytes, one to every 3.692 numbers. The program reads the wave of l, m and n at
these steps, as one row of about a thousand, and lays it on every place of the Unreal file.
CONTROLS: the row backward, and the noises in the order m, n, l. Expected: 0.67, against 0.53 and
0.21.

STEP 4, a test on what was not used. HOLDOUT's sound went through a filter. Its effect is measured
on l alone, at the place from step 3, as one mix of 17 neighboring numbers. With this mix m and n
are compared with the bytes that follow in the Unreal file, at the same distance. Expected: 0.73
and 0.80. CONTROLS: the same with every other place of the file, of which fewer than one in 10,000
do as well (the same list stands in the file several times), and the row backward, 0.67 and 0.69.

STEP 5. The program prints the letters that stand at this place in the public file. Each is stored
one higher and with a zero. Expected: FindInBlueprintManager, ClassName, NodeGuid, SchemaName.

GIVEN. The lengths of a noise and of a slice, 5,000 values a second and 3.692 numbers a byte, which
other programs measured, and which of the four values is taken.

NOT SHOWN. The name of the function AddMovementInput. It was read by a longer method that solves
for each byte (analysis/holdout-source). Nor which Blueprint it is.

Needs Python 3, numpy, ffmpeg and video_steps.py in the same folder. Memory: 2.3 GB.
"""
import sys

import numpy as np

from video_steps import check_files, decode

RATE = 44100
NOISE = 1.000139 * RATE                            # heights in one noise of the video
SLICE = 44106.16                                   # heights in one slice of the long sound
VALUE = RATE / 5000                                # heights for one value
A_BYTE = 0.2708476                                 # bytes for each number of the wave
LETTERS = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ "
EDGE = 100                                         # heights kept before and after a noise
MIX = 8                                            # neighbouring numbers on each side in step 4


def averages(video, text):
    """For each letter the mean of its copies, and by how much it begins late."""
    data = decode(video, "-map", "0:a:0", "-ac", "1", "-ar", str(RATE), "-c:a", "pcm_s16le",
                  "-f", "s16le")
    wave = np.frombuffer(data, "<i2")
    begin = np.flatnonzero(np.abs(wave) > 6554)[0]
    long, size = int(NOISE) + 2 * EDGE, 2 ** 17
    example, total, copies, late, place_of = {}, {}, {}, [], []
    for k, letter in enumerate(text):
        place = begin + round(k * NOISE) - EDGE
        if place < 60 or place + long + 60 > len(wave):
            continue
        shift = 0
        if letter in example:
            other = np.fft.rfft(wave[place:place + long].astype(float), size)
            fits = np.fft.irfft(np.conj(example[letter]) * other, size)
            shift = int(fits[2000 - 60:2000 + 61].argmax()) - 60
        else:
            example[letter] = np.fft.rfft(wave[place + 2000:place + long - 2000], size)
            total[letter], copies[letter] = np.zeros(long), 0
        total[letter] += wave[place + shift:place + shift + long]
        copies[letter] += 1
        place_of.append(letter)
        late.append(place + EDGE + shift - begin - k * NOISE)
    late, place_of = np.array(late), np.array(place_of)
    own = {letter: 0.0 for letter in total}
    for _ in range(30):                            # the slow drift of all, and the part of each
        rest = late - np.array([own[letter] for letter in place_of])
        drift = np.array([np.median(rest[max(0, k - 20):k + 21]) for k in range(len(rest))])
        own = {letter: np.median((late - drift)[place_of == letter]) for letter in total}
    return {letter: total[letter] / copies[letter] / 32768 for letter in total}, own


def beats(means, late):
    """The place of the beat in each noise, as a part of one value, and the letters' numbers."""
    places, numbers = [], []
    for letter, mean in means.items():
        square = mean[2000:42000] ** 2
        times = np.arange(2000, 42000) - EDGE + late[letter]
        turn = np.sum((square - square.mean()) * np.exp(-2j * np.pi * times / VALUE))
        places.append(turn / abs(turn))
        numbers.append(LETTERS.index(letter))
    return np.array(places), np.array(numbers)


def order(places, numbers):
    lengths = np.arange(44100, 44112, 0.02)

    def agreement(some):
        turned = places * np.exp(-2j * np.pi * lengths[:, None] * some / VALUE)
        fits = np.abs(turned.mean(axis=1))
        return fits.max(), lengths[fits.argmax()]
    best, length = agreement(numbers)
    print(f"2. The beat of 5,000 a second goes on through {len(numbers)} noises in the order of the "
          f"letters: {best:.3f}, for slices of {length:,.2f} heights")
    chance = np.random.default_rng(1)
    random = max(agreement(chance.permutation(numbers))[0] for _ in range(1000))
    print(f"   CONTROL, 1,000 random orders: {random:.3f} at most")


def numbers_of(letter, slot, means, late, first):
    """The smooth wave of one noise as if it stood in the slice of the letter `slot`."""
    start = LETTERS.index(slot) * SLICE
    count = np.arange(int((start + 450) / VALUE / 4) + 1, int((start + 43700) / VALUE / 4))
    places = count * 4 * VALUE + first + 2 * VALUE
    mean = means[letter]
    return count, np.interp(places - start - late[letter] + EDGE, np.arange(len(mean)), mean)


def at_bytes(count, wave, spread=0):
    """The wave read once for each byte, with `spread` neighboring numbers on both sides."""
    which = np.arange(int((count[0] + spread) * A_BYTE) + 2, int((count[-1] - spread) * A_BYTE) - 1)
    return which, np.array([np.interp((which + 0.5) / A_BYTE + step, count, wave)
                            for step in range(-spread, spread + 1)]).T


def everywhere(row, data):
    """The likeness of a row with every place of the file. Places with hardly any change are 0."""
    row = row - row.mean()
    long, size = len(row), 2 ** int(np.ceil(np.log2(len(data) + len(row))))
    products = np.fft.irfft(np.fft.rfft(data, size) * np.conj(np.fft.rfft(row, size)), size)
    sums, squares = np.r_[0, np.cumsum(data)], np.r_[0, np.cumsum(data ** 2)]
    spread = squares[long:] - squares[:-long] - (sums[long:] - sums[:-long]) ** 2 / long
    fits = products[:len(spread)] / np.sqrt(np.maximum(spread, 1) * (row @ row))
    return np.where(spread > 64 * long, fits, 0)


def main(video, text_name, package):
    with open(text_name, encoding="utf-8") as file:
        text = file.read().strip("\n")
    with open(package, "rb") as file:
        raw = file.read()
    data = np.frombuffer(raw, np.int8).astype(float)
    means, late = averages(video, text)
    print(f"1. {len(text):,} noises, {len(means)} letters")
    places, numbers = beats(means, late)
    order(places, numbers)
    middle = (places * np.exp(-2j * np.pi * numbers * SLICE / VALUE)).mean()
    first = -np.angle(middle) / 2 / np.pi * VALUE  # where the values of the long sound stand

    def joined(letters, slots="lmn"):
        parts = [numbers_of(letter, slot, means, late, first)
                 for letter, slot in zip(letters, slots)]
        which, rows = at_bytes(np.concatenate([part[0] for part in parts]),
                               np.concatenate([part[1] for part in parts]))
        return which, rows[:, 0]
    which, row = joined("lmn")
    fits = everywhere(row, data)
    place = int(fits.argmax())
    print(f"3. l, m and n on the Unreal file: likeness {fits.max():.2f} at byte {place:,}")
    print(f"   CONTROL, backward: {everywhere(row[::-1], data).max():.2f}; in the order m, n, l: "
          f"{everywhere(joined('mnl')[1], data).max():.2f}")
    distance = place - which[0]
    which, rows = at_bytes(*numbers_of("l", "l", means, late, first), MIX)
    rows, wanted = rows - rows.mean(axis=0), data[which + distance]
    square = rows.T @ rows
    mix = np.linalg.solve(square + 0.05 * np.trace(square) / len(square) * np.eye(len(square)),
                          rows.T @ (wanted - wanted.mean()))
    print("4. With the filter measured on l alone, at the same distance:")
    for letter in "mn":
        which, rows = at_bytes(*numbers_of(letter, letter, means, late, first), MIX)
        fits = everywhere(rows @ mix, data)
        here = fits[which[0] + distance]
        print(f"   {letter}: likeness {here:.2f}; CONTROL, {(fits >= here).mean():.4%} of all places "
              f"of the file do as well; backward {everywhere((rows @ mix)[::-1], data).max():.2f}")
    begin = distance + int(LETTERS.index("l") * SLICE / VALUE / 4 * A_BYTE)
    stored = raw[begin:begin + int(3 * SLICE / VALUE / 4 * A_BYTE)]
    letters = "".join(chr(byte - 1) if 48 < byte < 124 else " " for byte in stored if byte)
    names = [name for name in letters.split() if len(name) > 7]
    print("5. The public file says there: " + ", ".join(dict.fromkeys(names)))


if __name__ == "__main__":
    check_files(sys.argv[1:4], __doc__, least=3)
    main(*sys.argv[1:4])
