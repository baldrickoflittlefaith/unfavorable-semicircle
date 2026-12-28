"""Shows that REDLOC and DELOCK play one recording, at different speeds. Written to be read.

    python3 redloc_delock.py "♐DELOCK.mp4" "REDLOC-xYmtkMeqjxk.webm"

WHY THE WAVES ARE NOT COMPARED. REDLOC's sound is longer and lower, and longer by another factor
than it is lower. A program that changes length and pitch apart from each other lays short pieces
of the wave anew, so the waves no longer agree. What stays is when each pitch is loud.

HOW. 1. For each sound a table is made: 10 columns a second for the times, and rows for the
pitches, two to a half tone, from 100 to 6,000 Hz. Each number is the loudness of a pitch at
a time, less the average of its row and of its column. 2. DELOCK from 0:40 to 2:40 is cut into
eight pieces of 15 seconds. 3. Each piece is laid on REDLOC's table, at every time and with every
shift of the pitch by up to an octave, for 41 lengthenings from 1.3 to 1.7. The lengthening that
suits all eight best is kept. 4. If it is one recording, all pieces give one shift, and their
places lie on one line.

GIVEN. The range of the lengthening. The place and the shift are not given.

CONTROL. DELOCK's pieces backward.

EXPECTED. All eight pieces give the same shift, 8.5 half tones lower, and places on one line,
REDLOC = 1.524 x DELOCK + 3.2 seconds, within 0.06 seconds. The likeness is low, 0.07 to 0.22, and
backward 0.086 at most. What decides is that eight separate searches give one line.

Needs Python 3, numpy and ffmpeg, and video_steps.py in the same folder.
"""
import sys

import numpy as np

from video_steps import check_files, sound

RATE = 16000
A_SECOND = 10                                      # columns of the table
STEPS = 2                                          # rows for each half tone
LOWEST, HALF_TONES = 100, 70
START, PIECE, PIECES = 40, 15, 8                   # seconds
SHIFT = 12 * STEPS


def table(wave, a_second):
    """The loudness of each pitch, `a_second` times a second. Rows: pitches; columns: times."""
    size = 4096
    window = np.hanning(size)
    starts = (np.arange(0, (len(wave) - size) / RATE, 1 / a_second) * RATE).astype(int)
    pitches = LOWEST * 2 ** (np.arange(HALF_TONES * STEPS) / STEPS / 12)
    places = pitches * size / RATE
    whole, share = places.astype(int), places % 1
    columns = []
    for start in starts:
        loud = np.log(np.abs(np.fft.rfft(wave[start:start + size] * window)) + 1e-4)
        columns.append(loud[whole] * (1 - share) + loud[whole + 1] * share)
    return np.array(columns, np.float32).T


def even(part):
    """Less the average of each row and each column, all numbers together of length 1."""
    part = part - part.mean(axis=1, keepdims=True)
    part = part - part.mean(axis=0, keepdims=True)
    return part / np.linalg.norm(part)


def search(piece, other):
    """The highest likeness of a piece with the other table, its shift in rows and its column."""
    rows, columns = piece.shape
    best = (-1.0, 0, 0)
    inner = even(piece[SHIFT:rows - SHIFT])
    size = 2 ** int(np.ceil(np.log2(other.shape[1] + columns)))
    spectra = np.conj(np.fft.rfft(inner, size, axis=1))
    centred = other - other.mean(axis=1, keepdims=True)
    centred = centred - centred.mean(axis=0, keepdims=True)
    others = np.fft.rfft(centred, size, axis=1)
    power = np.cumsum(np.pad(centred ** 2, ((0, 0), (1, 0))), axis=1)
    power = power[:, columns:] - power[:, :-columns]
    for shift in range(-SHIFT, SHIFT + 1):
        part = slice(SHIFT + shift, rows - SHIFT + shift)
        products = np.fft.irfft((others[part] * spectra).sum(axis=0), size)[:power.shape[1]]
        scores = products / np.sqrt(power[part].sum(axis=0))
        place = int(scores.argmax())
        best = max(best, (float(scores[place]), shift, place))
    return best


def main(delock, redloc):
    first = table(sound(delock, RATE, start=START, seconds=PIECE * PIECES + 1), A_SECOND)
    wide = PIECE * A_SECOND
    pieces = [first[:, k * wide:(k + 1) * wide] for k in range(PIECES)]
    wave = sound(redloc, RATE, seconds=900)
    results = []
    for longer in np.arange(1.30, 1.701, 0.01):
        other = table(wave, A_SECOND / longer)
        found = [search(piece, other) for piece in pieces]
        results.append((np.mean([score for score, _, _ in found]), longer, found, other))
        results = sorted(results, key=lambda result: -result[0])[:1]
    average, longer, found, other = results[0]
    print(f"REDLOC lasts about {longer:.2f} times as long. Each piece on its own:")
    print("   DELOCK            REDLOC      pitch, half tones   likeness   backward")
    times, wrong = [], []
    for k, (score, shift, place) in enumerate(found):
        times.append(place * longer / A_SECOND)
        wrong.append(search(pieces[k][:, ::-1], other)[0])
        print(f"   {START + k * PIECE:3} to {START + (k + 1) * PIECE:3} s   {times[-1]:8.1f} s   "
              f"{shift / STEPS:10.1f}   {score:18.3f}   {wrong[-1]:9.3f}")
    line = np.polyfit(np.arange(PIECES) * PIECE + START, times, 1)
    off = np.array(times) - np.polyval(line, np.arange(PIECES) * PIECE + START)
    print(f"the line through the eight places: REDLOC = {line[0]:.3f} x DELOCK {line[1]:+.1f} s; "
          f"the farthest place is {np.abs(off).max():.2f} s from it")
    print(f"CONTROL, backward: {max(wrong):.3f} at most")


if __name__ == "__main__":
    check_files(sys.argv[1:3], __doc__, least=2)
    main(sys.argv[1], sys.argv[2])
