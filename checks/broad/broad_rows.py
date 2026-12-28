"""Shows that the sound of BROAD holds tables: rows of equal length, one after another. Written to
be read.

    python3 broad_rows.py "♐BROAD 0-pyxlwyGrvPI.webm"

WHY. BROAD plays the bytes of computer files as heights of a wave, 4,419.19 a second. A list in
which every entry has the same number of bytes, as programs hold them, comes back to similar
heights after each entry. Its sound is therefore like itself at a distance of one row.

HOW. At each of the places in PLACES the program lays the sound on itself at every distance from 3
to 300 bytes, in steps of a fiftieth of a byte, and notes the distance with the highest likeness.
Before that all pitches are made equally loud, so that no hum decides.

GIVEN. The places, which a search of the whole sound found (analysis/table-rows), and the rate. Not
given is any length of a row.

THE TEST. A row of a table has a WHOLE number of bytes. The search knew nothing of the rate, so
whole numbers are a test of it: by luck one length in 10 lies within a twentieth of a whole number.

CONTROL. The same lengths counted at 400 other rates, up to 10% away.

EXPECTED. 19 of the 29 lengths lie within a twentieth of a whole number of bytes, and all others
within an eighth. At the 400 other rates it is 3 in the middle case and 11 at most. The length found
is often that of several rows, such as 128 bytes for rows of 32.

NOT SHOWN. Which files hold these tables, and the other places with short rows.

Needs Python 3, numpy and ffmpeg, and video_steps.py in the same folder.
"""
import sys

import numpy as np

from video_steps import check_files, sound

RATE = 44100
CLOCK = 4419.19                                    # bytes a second
SHORTEST, LONGEST, STEP = 3, 300, 0.02             # bytes
NEAR = 0.05                                        # how near a whole number a length must be
# seconds, from and to: all places of at least 1.4 seconds
PLACES = [(254.1, 257.5), (258.6, 262.5), (554.3, 557.3), (948.6, 951.4), (974.1, 975.6),
          (989, 994.9), (1070, 1074.4), (1079.6, 1085.6), (1086, 1087.4), (1107.9, 1110.1),
          (1119.6, 1121), (1145.1, 1148.3), (1157.9, 1159.5), (1355.3, 1361.2), (1361.7, 1374.3),
          (1373.1, 1419.2), (1420.7, 1433.3), (1451.2, 1453.7), (1453.4, 1463), (1464.5, 1468.2),
          (1575.2, 1579), (1615.6, 1617.2), (1758.8, 1764.7), (1775.9, 1778.1), (2124.8, 2133.3),
          (2929.1, 2942.4), (2943.2, 2946.1), (2946.1, 2948.4), (3065, 3067.3)]


def level_pitches(wave):
    """The wave with all pitches equally loud, up to the highest that the bytes can make."""
    size = 2 * len(wave)
    spectrum = np.fft.rfft(wave - wave.mean(), size)
    power = np.abs(spectrum) ** 2
    around = np.convolve(power, np.ones(301) / 301, "same")
    spectrum /= np.sqrt(around + around.max() / 1000)
    hertz = np.fft.rfftfreq(size, 1 / RATE)
    spectrum[(hertz < 60) | (hertz > CLOCK / 2)] = 0
    return spectrum


def best_row(wave):
    """The distance at which the wave is most like itself, in seconds, and the likeness."""
    spectrum = level_pitches(wave)
    alike = np.fft.irfft(np.abs(spectrum) ** 2)
    overlap = 1 - np.arange(len(alike)) / len(wave)          # less is compared at large distances
    distances = np.arange(SHORTEST, LONGEST, STEP) / CLOCK
    distances = distances[distances * RATE < len(wave) / 3]  # at least three rows
    places = distances * RATE
    scores = (np.interp(places, np.arange(len(alike)), alike)
              / np.interp(places, np.arange(len(alike)), overlap) / alike[0])
    return distances[scores.argmax()], scores.max()


def whole(lengths, clock):
    """How many of the lengths are whole numbers of bytes at this rate."""
    count = lengths * clock
    return int((np.abs(count - np.round(count)) < NEAR).sum())


def main(video):
    print("   from        to       row in milliseconds   in bytes   likeness")
    lengths = []
    for first, last in PLACES:
        seconds, score = best_row(sound(video, RATE, start=first, seconds=last - first))
        lengths.append(seconds)
        print(f"   {first:7.1f}   {last:7.1f} s   {seconds * 1000:12.3f}   {seconds * CLOCK:15.2f}"
              f"   {score:8.2f}")
    lengths = np.array(lengths)
    others = [whole(lengths, CLOCK * change) for change in np.linspace(0.9, 1.1, 400)
              if abs(change - 1) > 0.003]
    print(f"\nwhole numbers of bytes: {whole(lengths, CLOCK)} of {len(lengths)} rows")
    print(f"CONTROL, at 400 other rates: {np.median(others):.0f} in the middle case, "
          f"{max(others)} at most")


if __name__ == "__main__":
    check_files(sys.argv[1:], __doc__)
    main(sys.argv[1])
