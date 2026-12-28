"""Shows that the sound of the long BRILL 49999 was joined from equal blocks, and tests the published
order of these blocks. Written to be read.

    python3 blocks.py "♐BRILL 49999-D9X9r2QYFlc.webm" placed.tsv jfxwebkit.dll

The program does NOT find the order. It tests one that a longer search found: placed.tsv, from
analysis/brill-blocks. Each line of it names a stretch of blocks, the places they take in the uncut
sound, and whether they are played backward. The library jfxwebkit.dll is part of Java 8 update 66
for Windows, 64 bits (Oracle's archive). The program reads it as numbers, and never runs it.

STEP 1, the blocks. The right side of the sound is divided every 0.78331644 seconds from 0.71512
seconds on, 1,690 times. Each block is compared with all others, forward and backward. Expected:
711 have a twin with a likeness of at least 0.9. CONTROL: the blocks compared with pieces that
begin a third of a block later, of which next to none should be a twin. So the sound was copied and
turned in units of exactly these blocks. This uses only the video.

STEP 2, the order, without the library. When placed.tsv puts two blocks on one place of the uncut
sound, they should be equal, or mirror images where only one is backward. The program counts how
many of the twins of step 1 the table explains. Expected: 445 of 456. CONTROL: the same table with
the places of all stretches exchanged at random.

STEP 3, the order, with the library. The library plays at 5,000 bytes a second. Each stretch is
laid as one piece, with the loudness evened, on every place of the whole file, 39 million bytes,
forward and backward. The likeness at the place from the table is given, and as CONTROL the best
at any other place. Counted are the stretches that reach 1.25 times the best other place. Expected:
30 of the 31 stretches lie better at their own place than at any other: all but blocks 296 to 311,
which the table calls OPEN. 1,539 blocks lie in stretches with 1.25 times.

GIVEN. The length and the beginning of a block, the table, 5,000 bytes a second, and byte
16,362,787 of the library at the first moment of the video.

NOT SHOWN. That nothing but known files sounds: in 153 blocks something else may, and 43 blocks
have no place. The two Unreal files that play at the same time are only named in the table's log.

Needs Python 3, numpy, ffmpeg and video_steps.py in the same folder. Memory: 2.5 GB.
"""
import sys

import numpy as np

from video_steps import check_files, sound

A_SECOND = 5000
BEGIN, BLOCK, COUNT = 0.71512, 0.78331644, 1690    # seconds, seconds, blocks
LONG = int(BLOCK * A_SECOND)                       # heights compared in each block
FIRST_BYTE = 16362787
PITCHES = (200, 2200)                              # hertz: what is compared
NEAR = 5                                           # heights around the place from the table
FINER = 4                                          # places tried for each height, in step 1
SHIFTS = range(-6, 7, 2)


def only_pitches(wave, rate):
    """The wave without the pitches that are too low or too high, with a middle power of 1."""
    size = 2 ** int(np.ceil(np.log2(len(wave))))
    spectrum = np.fft.rfft(wave.astype("f4"), size)
    hertz = np.fft.rfftfreq(size, 1 / rate)
    spectrum[(hertz < PITCHES[0]) | (hertz > PITCHES[1])] = 0
    result = np.fft.irfft(spectrum, size)[:len(wave)].astype("f4")
    return result / result.std()


def even(wave):
    """The wave with the same loudness everywhere: each height divided by the strength of the block
    around it. Otherwise a few loud passages would decide."""
    sums = np.r_[0, np.cumsum(wave.astype(float) ** 2)]
    places = np.arange(len(wave))
    begin, end = np.maximum(places - LONG // 2, 0), np.minimum(places + LONG // 2, len(wave))
    return (wave / np.sqrt((sums[end] - sums[begin]) / (end - begin) + 1e-4)).astype("f4")


def blocks(fine, later, shift=0):
    """All blocks as rows of heights with a length of 1, so that products are likenesses."""
    places = np.round((BEGIN + BLOCK * (np.arange(COUNT) + later)) * A_SECOND * FINER).astype(int)
    rows = np.zeros((COUNT, LONG), "f4")
    for k, place in enumerate(places + shift):
        some = fine[place:place + LONG * FINER:FINER]
        rows[k, :len(some)] = some
    return rows / np.maximum(np.linalg.norm(rows, axis=1, keepdims=True), 1e-3)


def twins(fine, later):
    """The likeness of every block with every other, forward and with one of them backward. The
    others can be cut a part of a block later."""
    first = blocks(fine, later)
    result = []
    for row in (first, first[:, ::-1].copy()):
        alike = np.full((COUNT, COUNT), -1, "f4")
        for shift in SHIFTS:
            np.maximum(alike, blocks(fine, 0, shift) @ row.T, out=alike)
        alike[np.abs(np.arange(COUNT)[:, None] - np.arange(COUNT)) < 2] = -1
        result.append(alike)
    return result


def read_table(name):
    table = []
    with open(name, encoding="utf-8") as file:
        for line in list(file)[1:]:
            first, last, begin, _, turned, state = line.split()
            table.append((int(first), int(last), float(begin), int(turned), state))
    return table


def explained(table, pairs):
    """How many of the pairs of twins stand on one place of the uncut sound."""
    place = {first + k: (begin + (-k if turned else k), turned)
             for first, last, begin, turned, _ in table for k in range(last - first + 1)}
    known = [(place[a], place[b], mirror) for a, b, mirror in pairs if a in place and b in place]
    good = sum(abs(a[0] - b[0]) < 0.01 and (a[1] != b[1]) == mirror for a, b, mirror in known)
    return good, len(known)


def in_library(wave, data, table):
    """For each stretch as one long piece: its likeness at its own place, and at the best other."""
    longest = max(last - first + 1 for first, last, *_ in table) * BLOCK * A_SECOND + 1
    part, size = 2 ** 23 - int(longest), 2 ** 23
    starts = range(0, len(data), part)
    spectra = [np.fft.rfft(data[start:start + size], size) for start in starts]
    power = np.r_[0, np.cumsum(data.astype(float) ** 2)]
    result = []
    for first, last, begin, turned, _ in table:
        count = last - first + 1
        long = int(count * BLOCK * A_SECOND)
        place = round((BEGIN + BLOCK * first) * A_SECOND)
        piece = wave[place:place + long]
        # Played backwards, the stretch ends where its first block begins in the uncut sound
        blocks_on = begin - (count - 1 if turned else 0)
        wanted = FIRST_BYTE + A_SECOND * (BEGIN + BLOCK * blocks_on)
        own = rival = -1.0
        for way in (0, 1):
            row = piece[::-1] if way else piece
            other = np.conj(np.fft.rfft(row, size)) / np.linalg.norm(row)
            for start, spectrum in zip(starts, spectra):
                stop = min(part, len(data) - long - start)
                if stop <= 0:
                    continue
                fits = np.fft.irfft(spectrum * other, size)[:stop]
                energy = power[start + long:start + long + stop] - power[start:start + stop]
                fits = fits / np.sqrt(np.maximum(energy, long / 10))
                near = int(round(wanted)) - start
                if way == turned and -NEAR < near < stop + NEAR:
                    here = slice(max(0, near - NEAR), near + NEAR + 1)
                    own = max(own, float(fits[here].max(initial=-1)))
                    fits[here] = -1
                rival = max(rival, float(fits.max()))
        result.append((own, rival))
    return np.array(result).T


def main(video, table_name, library):
    fine = only_pitches(sound(video, A_SECOND * FINER, 1), A_SECOND * FINER)
    table = read_table(table_name)
    pairs = []
    for name, later in (("the blocks", 0), ("CONTROL, against pieces cut a third later", 1 / 3)):
        straight, mirrored = twins(fine, later)
        found = np.maximum(straight.max(axis=1), mirrored.max(axis=1)) >= 0.9
        print(f"1. {name}: {found.sum():,} of {COUNT:,} have a twin of 0.9 or more")
        if later == 0:
            for alike, mirror in ((straight, False), (mirrored, True)):
                pairs += [(a, b, mirror) for a, b in np.argwhere(alike >= 0.9) if a < b]
    good, known = explained(table, pairs)
    chance = np.random.default_rng(1)
    begins = [line[2] for line in table]
    random = max(explained([(*line[:2], begin, *line[3:]) for line, begin
                            in zip(table, chance.permutation(begins))], pairs)[0]
                 for _ in range(200))
    print(f"2. The table puts {good} of {known} pairs of twins on one place, in the right direction; "
          f"CONTROL, stretches exchanged, 200 times: {random} at most")
    with open(library, "rb") as file:
        data = only_pitches(np.frombuffer(file.read(), np.uint8), A_SECOND)
    own, rival = in_library(even(fine[::FINER]), even(data), table)
    print("3. first   last  place  way        likeness  best other place, CONTROL   in the table")
    clear = 0
    for (first, last, begin, turned, state), here, other in zip(table, own, rival):
        clear += (last - first + 1) * (here >= 1.25 * other)
        print(f"   {first:5}  {last:5}  {begin:7.1f}  {'backwards' if turned else 'forward ':9} "
              f"{here:6.3f}   {other:6.3f}   {state}")
    print(f"   {clear:,} blocks of {COUNT:,} lie in stretches with 1.25 times the best other place")


if __name__ == "__main__":
    check_files(sys.argv[1:4], __doc__, least=3)
    main(*sys.argv[1:4])
