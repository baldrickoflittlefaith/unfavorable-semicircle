"""Finds the tones of HARVEST a second time in its soundtrack, 70.56 times slower. Written to be
read.

    python3 harvest_slow.py ♐HARVEST-Zi0Xvn2AeFc.webm

WHAT IT SHOWS. Under the other sounds of HARVEST runs a recording that is also played at normal
speed. There it is 70.56 times too slow, so that 8 minutes fill 9 hours 24 minutes.

HOW. 1. The whole soundtrack is played 70.56 times as fast. 2. A play of the first tones at normal
speed (2:52:49, 170 seconds) is cut into 17 pieces of 10 seconds. 3. A few loud tones would decide
every comparison, so each pitch from 40 to 950 hertz is given the same strength. 4. Each piece is
laid on every place of the fast soundtrack. If the play is contained there, the pieces fit best one
after the other, 10 seconds apart: all lead to the same starting place. The number that do so
within 0.01 second is counted.

GIVEN. The speed: the slow layer buzzes at 625 hertz, and a sound of 44,100 values a second slowed
70.56 times has 625. The time of the play at normal speed. The places in the slow layer are not
given.

CONTROLS. Two wrong speeds, 70.2 and 72. The pieces played backward.

EXPECTED. 16 of 17 pieces in line at 70.56, and 1 of 17, the least possible, at the two others. The
likeness is negative, because the slow layer is upside down, which sounds the same.

WHAT IT DOES NOT SHOW. What the tones are, or by which program they were slowed. The format of the
slow layer is tested by harvest_vox.py, which the page gives.

WRITES harvest-fast.wav, the soundtrack 70.56 times as fast, to listen to. Needs Python 3, numpy
and ffmpeg, and video_steps.py in the same folder.
"""
import sys
import wave

import numpy as np

from video_steps import check_files, decode

RATE = 2205                                        # heights a second that are kept
SPEED, WRONG = 70.56, (70.2, 72)
PLAY, PIECES, LENGTH = 10368.906, 17, 10           # second of the play; pieces; seconds in each
LOWEST, HIGHEST = 40, 950
SIZE = 2 ** 21


def read(video, speed, start=0, seconds=None):
    """The sound, played so many times as fast."""
    part = ["-t", str(seconds)] if seconds else []
    data = decode(video, "-vn", *part, "-ac", "1", "-af",
                  f"asetrate={round(44100 * speed)},aresample={RATE}", "-f", "f32le", start=start)
    return np.frombuffer(data, "<f4").astype(float)


def equal_pitches(heights):
    """Divides each pitch by the average strength of those within 5 hertz of it."""
    pitches = np.fft.rfft(heights, SIZE)
    hertz = np.arange(len(pitches)) * RATE / SIZE
    width = round(10 * SIZE / RATE) // 2 * 2
    power = np.cumsum(np.pad(np.abs(pitches) ** 2, width // 2))
    pitches /= np.sqrt((power[width:] - power[:-width]) / width) + 1e-9
    pitches[(hertz < LOWEST) | (hertz > HIGHEST)] = 0
    return np.fft.irfft(pitches, SIZE)[:len(heights)]


def best_place(whole, piece):
    """The second at which a piece fits best, and its likeness there."""
    long = len(piece)
    power = np.cumsum(whole ** 2)
    strength = np.sqrt(power[long:] - power[:-long] + power[-1] / len(whole)) * np.linalg.norm(piece)
    products = np.fft.irfft(np.fft.rfft(whole, SIZE) * np.fft.rfft(piece, SIZE).conj(), SIZE)
    result = products[:len(strength)] / strength
    place = np.abs(result).argmax()
    return place / RATE, result[place]


def save(heights):
    even = heights - np.convolve(heights, np.ones(55) / 55, "same")
    even = (even / even.std() / 5).clip(-1, 1)
    with wave.open("harvest-fast.wav", "wb") as file:
        file.setnchannels(1)
        file.setsampwidth(2)
        file.setframerate(RATE)
        file.writeframes((even * 20000).astype("<i2").tobytes())


def main(video):
    fast = read(video, SPEED)[:480 * RATE]
    save(fast)
    play = read(video, 1, PLAY, PIECES * LENGTH)
    pieces = [equal_pitches(piece) for piece in
              play[:PIECES * LENGTH * RATE].reshape(PIECES, LENGTH * RATE)]
    for speed in (SPEED, *WRONG):
        times = np.arange(0, len(fast), speed / SPEED)
        whole = equal_pitches(np.interp(times, np.arange(len(fast)), fast))
        found = [best_place(whole, piece) for piece in pieces]
        start = np.array([place - LENGTH * k for k, (place, _) in enumerate(found)])
        in_line = max((np.abs(start - each) < 0.01).sum() for each in start)
        backwards = max(abs(best_place(whole, piece[::-1])[1]) for piece in pieces)
        print(f"{'' if speed == SPEED else 'CONTROL, '}{speed} times as fast: {in_line} of {PIECES} pieces "
              f"in line, likeness {np.median([fit for _, fit in found]):.2f}; played backward "
              f"{backwards:.2f} at most")


if __name__ == "__main__":
    check_files(sys.argv[1:2], __doc__)
    main(sys.argv[1])
