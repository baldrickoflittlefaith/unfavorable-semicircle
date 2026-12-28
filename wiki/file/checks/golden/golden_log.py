"""Shows that GOLDEN's sound is made of the numbered records of a Windows event log. Written to be
read.

    python3 golden_log.py ♐GOLDEN-c2kTtzjAtf8.webm

THE FILE. Windows notes what its parts do in event logs. The layout of these files is public
(https://github.com/libyal/libevtx, "Windows XML Event Log (EVTX) format"). A log is a row of
records. Each record begins with the bytes 42 42 0 0, then its length as four bytes, then its
number as eight bytes, one higher than that of the record before. It ends with its length once
more. Lengths are multiples of 8. Its texts have two bytes for each letter, the letter and a zero.

THE SOUND. A file opened as sound gives one height of the wave for each byte: 0 is the lowest, 255
the highest. In GOLDEN the numbers follow each other at 171.474 a second, once a change of pitch
has been undone. That change cut the sound into pieces of 1,615.8475 heights and began each piece
about 506 heights further on, so that every part is heard about three times.

STEP 1. Pieces are laid back over one another where their waves agree best, at most 172 heights
from the expected place. The mean difference between a piece and what is already laid is printed,
in steps of 255. CONTROL: the same with every piece begun half a piece later.

FIRST STRETCH, from 13:50 to 18:30. Its records have equal lengths.
STEP 2. The laid sound is compared with itself at every distance from 100 to 3,000 numbers.
Expected: 832 is best, then twice and three times 832, and 832 is a multiple of 8. This step uses
nothing that is known about event logs.
STEP 3. Twelve bytes are laid down in advance: the length at the end of a record (64 3 0 0, which
is 832), the mark (42 42 0 0) and the length again. They are drawn as a smooth curve, as a sound
program does, and laid on the whole sound. Expected: 18 places closer than 7, all 832 apart, and
none other closer than 17. Then the byte that follows, the lowest of the record's number, is read
at each place as the value from 0 to 255 whose curve fits best, with seven zeros after it.
Expected: it rises by about one a record, with errors of up to 3. CONTROL: the length, read in the
same way as if it were unknown, stays the same.
STEP 4. The name Microsoft-Windows-SettingSync is laid on the sound. Expected: closer than 5 twice
in every record, that is, 36 times. CONTROLS: its letters in 200 other orders, and the name of the
other log.

SECOND STRETCH, from 1:16 to 6:54. Its records have different lengths.
STEP 5. The name Microsoft-Windows-AppReadiness/Operational is laid on the sound, with the same
controls. It stands once in a record. Expected: 15 places, and 11 of the 14 distances between them
are multiples of 8, where chance gives 2. The others lie across gaps.

GIVEN. The length of the pieces and the rate of the numbers, which other programs measured, and the
two stretches. The version of Windows and the date are not shown here.

Needs Python 3, numpy, ffmpeg and video_steps.py in the same folder. Memory: under 1 GB.
"""
import sys

import numpy as np

from video_steps import check_files, sound

RATE = 44100
FIRST_STRETCH, SECOND_STRETCH = (830, 280), (76, 338)          # beginning and length in seconds
PIECE, STEP = 1615.8475, 505.95                    # heights
FIRST, LAST = 145, 1535                            # the joins at both ends of a piece are left out
NUMBERS = 171.474                                  # a second
KEEP = 8                                           # every eighth height is compared
EDGE = 2                                           # numbers left out at both ends of a curve
FINE = 10                                          # heights that are kept for each number


def without_treble(heights):
    """The sound without the pitches above 1,500 hertz, the whine of the copies."""
    parts = np.fft.rfft(heights)
    parts[np.fft.rfftfreq(len(heights), 1 / RATE) > 1500] = 0
    return np.fft.irfft(parts, len(heights))


def lay_back(heights, begin, count, before=None):
    """The pieces laid over one another. In a second around each is laid on the mean of the others."""
    length = int(count * STEP + 3 * PIECE)
    if before:
        total, times, old = before[0].copy(), before[1].copy(), before[2]
    else:
        total, times, old = np.zeros(length), np.zeros(length), None
    places, misses = [], []
    for k in range(count):
        first, part = divmod(begin + k * PIECE + FIRST, 1)
        piece = heights[int(first):int(first) + LAST - FIRST + 1]
        piece = piece[:-1] * (1 - part) + piece[1:] * part
        around = int(round(k * STEP))
        if old:
            total[old[k] + FIRST:old[k] + LAST] -= piece
            times[old[k] + FIRST:old[k] + LAST] -= 1
        shift = 172
        if k or old:
            here = slice(around + FIRST, around + LAST + 344)
            laid = np.lib.stride_tricks.sliding_window_view(total[here], LAST - FIRST)[:, ::KEEP]
            often = np.lib.stride_tricks.sliding_window_view(times[here], LAST - FIRST)[:, ::KEEP]
            there = often > 0.5
            miss = np.where(there, np.abs(laid / np.maximum(often, 1) - piece[::KEEP]), 0)
            many = there.sum(axis=1)
            miss = np.where(many > 300 // KEEP, miss.sum(axis=1) / np.maximum(many, 1), 9)
            shift = int(miss.argmin())
            misses.append(miss[shift])
        place = around + shift
        total[place + FIRST:place + LAST] += piece
        times[place + FIRST:place + LAST] += 1
        places.append(place)
    return total, times, places, np.median(misses)


def laid_sound(heights):
    """The sound with the change of pitch undone, ten heights for each number of the file."""
    from_piece = 500                               # the first pieces belong to the stretch before
    tries = [(lay_back(heights, begin + from_piece * PIECE, 100)[3], begin)
             for begin in np.arange(0, PIECE, 40)]
    best, begin = min(tries)
    count = int((len(heights) - begin) / PIECE) - 2
    result = lay_back(heights, begin, count)
    for _ in range(3):
        result = lay_back(heights, begin, count, result)
    total, times, places, miss = result
    wrong = lay_back(heights, begin + PIECE / 2, 400)[3]
    print(f"1. {count:,} pieces of the sound laid back: they differ by {128 * miss:.2f} of 255 in the "
          f"middle case; CONTROL, begun half a piece later, {128 * wrong:.2f}")
    known = np.flatnonzero(times > 0.5)
    laid = np.interp(np.arange(known[0], places[-1]), known, total[known] / times[known])
    return np.interp(np.arange(0, len(laid) - 1, RATE / NUMBERS / FINE), np.arange(len(laid)), laid)


def equal_lengths(laid):
    wave = laid - laid.mean()
    size = 2 ** int(np.ceil(np.log2(2 * len(wave))))
    products = np.fft.irfft(np.abs(np.fft.rfft(wave, size)) ** 2, size)[:len(wave)]
    alike = products / products[0] / (1 - np.arange(len(wave)) / len(wave))
    alike[:100 * FINE] = alike[3000 * FINE:] = 0
    found = []
    for place in np.argsort(-alike):
        if all(abs(place - other) > 20 * FINE for other, _ in found):
            found.append((place, alike[place]))
        if len(found) == 5:
            break
    print("2. Distances, in numbers, at which the sound is most like itself:")
    print("   " + ", ".join(f"{place / FINE:,.1f} ({fits:.2f})" for place, fits in found))


def in_two_bytes(text):
    return [value for letter in text for value in (ord(letter), 0)]


def curve(numbers):
    """The smooth curve through some numbers, ten heights for each, without its uncertain ends:
    from number EDGE to number len - EDGE."""
    apart = np.arange(EDGE * FINE, (len(numbers) - EDGE) * FINE)[:, None] / FINE
    apart = apart - np.arange(len(numbers))
    weights = 0.955 * np.sinc(0.955 * apart) * np.cos(np.pi * apart / 2 / len(numbers)) ** 2
    heights = (np.array(numbers, float) - 128) / 128
    return weights @ heights / weights.sum(axis=1)


def distance(laid, row):
    """The distance of the curve from the sound at every place, in steps of 255. The sound cannot
    go below -1, so the curve is cut off there as well."""
    row = np.maximum(row, -1)
    result = []
    windows = np.lib.stride_tricks.sliding_window_view(laid, len(row))
    for some in np.array_split(windows, len(windows) // 20000 + 1):
        result.append(np.sqrt(((some - row) ** 2).mean(axis=1)))
    return 128 * np.concatenate(result)


def close_places(apart, limit):
    """The places closer than the limit, one for each group, and the closest of all others."""
    found = []
    for place in np.argsort(apart):
        if apart[place] > limit:
            break
        if all(abs(place - other) > 10 * FINE for other in found):
            found.append(int(place))
    rest = np.ones(len(apart), bool)
    for place in found:
        rest[max(0, place - 10 * FINE):place + 10 * FINE] = False
    return sorted(found), apart[rest].min()


def read_one(laid, places, before, after):
    """At each place: the number from 0 to 255 that fits best between the known ones."""
    rows = np.maximum([curve(before + [n] + after) for n in range(256)], -1)
    result = []
    for place in places:
        fits = [((rows - laid[k:k + rows.shape[1]]) ** 2).mean(axis=1)
                for k in range(max(0, place - 4), place + 5) if k + rows.shape[1] <= len(laid)]
        if fits:
            result.append(int(np.min(fits, axis=0).argmin()))
    return result


def records(laid):
    length, mark = [64, 3, 0, 0], [42, 42, 0, 0]
    places, other = close_places(distance(laid, curve(length + mark + length)), 7)
    apart = np.diff(places) / FINE
    print(f"3. The beginning of a record: {len(places)} places closer than 7, the closest other "
          f"{other:.1f}. Distances: {apart.min():.1f} to {apart.max():.1f} numbers")
    count = read_one(laid, places, length + mark + length, [0] * 7)
    print("   the number that follows: " + " ".join(map(str, count)))
    print(f"   it rises by {np.polyfit(np.arange(len(count)), count, 1)[0]:.2f} a record")
    print("   CONTROL, the length read in the same way: "
          + " ".join(map(str, read_one(laid, places, length + mark, [3, 0, 0]))))


def name(laid, text, other_text, limit):
    places, other = close_places(distance(laid, curve(in_two_bytes(text))), limit)
    chance = np.random.default_rng(1)
    mixed = min(distance(laid[::3], curve(in_two_bytes("".join(chance.permutation(list(text)))))[::3])
                .min() for _ in range(200))
    print(f"   {text}: {len(places)} places closer than {limit}, the closest other {other:.1f}")
    print(f"   CONTROL, its letters in 200 other orders: {mixed:.1f} at best; {other_text}: "
          f"{distance(laid, curve(in_two_bytes(other_text))).min():.1f}")
    return places


def main(video):
    for number, (start, seconds) in enumerate((FIRST_STRETCH, SECOND_STRETCH)):
        print(f"FROM {start // 60}:{start % 60:02}")
        laid = laid_sound(without_treble(sound(video, RATE, None, start, seconds)))
        if number == 0:
            equal_lengths(laid)
            records(laid)
            print("4. The name")
            name(laid, "Microsoft-Windows-SettingSync", "Microsoft-Windows-AppReadiness", 5)
        else:
            print("5. The name")
            places = name(laid, "Microsoft-Windows-AppReadiness/Operational",
                          "Microsoft-Windows-SettingSync/Operational", 5)
            apart = np.diff(places) / FINE
            whole = np.abs((apart + 4) % 8 - 4) < 0.5
            print("   distances: " + ", ".join(f"{d:,.0f}" for d in apart))
            print(f"   {whole.sum()} of {len(whole)} are multiples of 8; by chance "
                  f"{len(whole) / 8:.1f}")


if __name__ == "__main__":
    check_files(sys.argv[1:2], __doc__)
    main(sys.argv[1])
