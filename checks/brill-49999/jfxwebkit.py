"""Shows that the right side of the long BRILL 49999 plays the program library jfxwebkit.dll as
sound, forward and later backward. Written to be read.

    python3 jfxwebkit.py jfxwebkit.dll "♐BRILL 49999-D9X9r2QYFlc.webm"

The program does NOT fetch jfxwebkit.dll, only reads the reader's own copy as a list of numbers,
never runs it, and prints nothing from it.

WHERE THE FILE IS LAWFULLY FOUND. It is a part of Oracle's Java 8 update 66 for Windows, 64 bits
(jre/bin/jfxwebkit.dll, 39,310,400 bytes). Oracle offers old versions of Java in its archive.

HOW. The library is played with one byte for each height, 5,000 a second. From three parts of the
video, pieces of five seconds are read, one every 17 seconds. Each is laid on every place of the
whole file, 39 million, and the best is written down. If the library is played, the places lie on
one line in each part: 17 seconds later is 85,000 bytes further, or, where it is played backward,
85,000 bytes back.
Two Unreal files play at the same time and are not taken out, so some pieces may fail.

GIVEN. 5,000 bytes a second, and the three parts. The places are not given.

CONTROL. The same pieces in the wrong direction.

EXPECTED. 10 of 12, 12 of 15 and 4 of 5 pieces lie on one line, at a likeness of 0.18 to 0.70. In
the wrong direction no more than 2 agree.

Needs Python 3, numpy and ffmpeg, and video_steps.py in the same folder.
"""
import hashlib
import sys

import numpy as np

from video_steps import check_files, sound

SHA256 = "d68c75c489c3b8f0185c184fd6407ef80d9a843e28bfe30279932840d05dc769"
A_SECOND = 5000
PIECE = 5 * A_SECOND
EVERY = 17                                         # seconds
PARTS = (("forwards", 7, 195, 1), ("forwards", 296, 542, 1), ("backwards", 908, 988, -1))
PITCHES = (200, 2200)                              # hertz: what is compared
SIZE = 2 ** 20


def only_pitches(wave):
    """The wave without the pitches that are too low or too high."""
    spectrum = np.fft.rfft(wave)
    hertz = np.fft.rfftfreq(len(wave), 1 / A_SECOND)
    spectrum[(hertz < PITCHES[0]) | (hertz > PITCHES[1])] = 0
    return np.fft.irfft(spectrum, len(wave))


def search(pieces, data):
    """The best likeness of each piece with any place of the file, and the place."""
    spectra = [np.conj(np.fft.rfft(piece / np.linalg.norm(piece), SIZE)) for piece in pieces]
    best = [(-1.0, 0)] * len(pieces)
    for start in range(0, len(data) - PIECE, SIZE - PIECE):
        wave = only_pitches(data[start:start + SIZE].astype(float))
        power = np.r_[0, np.cumsum(wave ** 2)]
        power = np.sqrt(np.maximum(power[PIECE:] - power[:-PIECE], PIECE))
        spectrum = np.fft.rfft(wave, SIZE)
        for k, own in enumerate(spectra):
            scores = np.abs(np.fft.irfft(spectrum * own, SIZE)[:len(power)]) / power
            place = int(scores.argmax())
            best[k] = max(best[k], (float(scores[place]), start + place))
    return best


def on_a_line(times, places, way):
    """The largest number of pieces whose places move with the time as they must."""
    constants = np.array(places) - way * A_SECOND * np.array(times)
    return max(int((np.abs(constants - constant) <= 5).sum()) for constant in constants)


def main(library, video):
    with open(library, "rb") as file:
        data = file.read()
    if hashlib.sha256(data).hexdigest() != SHA256:
        print("NOTE: this is another version of the library. The figures may differ.")
    data = np.frombuffer(data, np.uint8)
    for name, first, last, way in PARTS:
        times = list(range(first, last + 1, EVERY))
        pieces = [only_pitches(sound(video, A_SECOND, 1, start=time, seconds=6)[:PIECE])
                  for time in times]
        right = search([piece[::way] for piece in pieces], data)
        wrong = search([piece[::-way] for piece in pieces], data)
        print(f"{name}, from {first // 60}:{first % 60:02d} to {last // 60}:{last % 60:02d}")
        for time, (score, place) in zip(times, right):
            print(f"   {time:5} s   byte {place:11,}   likeness {score:.2f}")
        print(f"   {on_a_line(times, [place for _, place in right], way)} of {len(times)} pieces "
              "lie on one line. CONTROL, in the wrong direction: "
              f"{on_a_line(times, [place for _, place in wrong], -way)}")


if __name__ == "__main__":
    check_files(sys.argv[1:3], __doc__, least=2)
    main(sys.argv[1], sys.argv[2])
