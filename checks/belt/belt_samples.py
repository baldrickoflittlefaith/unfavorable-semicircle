"""Shows that a sound of the video BELT 5 comes back much lower and slower: it is one recording,
played at several speeds.

    python3 belt_samples.py "BELT 5.mp4"

HOW. The sound at 6:02.83 lasts a fifth of a second. The program plays it faster, which also makes
it higher, and lays it as a wave on every place of the whole left side. The LIKENESS is 1 for
identical waves and about 0 for unrelated ones. 26 semitones are the distance of 26 neighboring
keys on a piano, or 4.49 times the speed. All steps from 23 to 29 semitones are tried, in halves.

CONTROLS. The half semitones, and the same sound backward. An instrument that plays a recording at
other pitches usually does so in whole semitones, so other WHOLE steps may fit as well.

NEEDED. Python 3, numpy, ffmpeg and BELT 5 (6 MB). Nothing is downloaded here.

EXPECTED. 26 semitones at 4:38.28, with a likeness of 0.98, as mnat reported on December 25, 2026.
The same recording also stands 28 semitones higher at 4:14.83 (0.97) and 29 at 5:08.56 (0.87).
The piece is short, so chance reaches high values: 0.63 for the half steps and the sound
backward, and 0.68 at 27 semitones.
"""
import os
import subprocess
import sys

import numpy as np

RATE = 44100
PLACE, LENGTH = 362.83, 0.2                    # seconds
LOWEST, HIGHEST = 300, 12000                   # pitches that are compared, in hertz


def load_left_side(video):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", video, "-map", "0:a:0", "-ac", "2",
                          "-ar", str(RATE), "-f", "f32le", "-"], stdout=subprocess.PIPE,
                         check=True).stdout
    return np.frombuffer(raw, "<f4").reshape(-1, 2)[:, 0].astype(float)


def keep_pitches(wave):
    pitches = np.fft.rfft(wave)
    height = np.fft.rfftfreq(len(wave), 1 / RATE)
    pitches[(height < LOWEST) | (height > HIGHEST)] = 0
    return np.fft.irfft(pitches, len(wave))


def play_faster(wave, semitones):
    length = round(len(wave) / 2 ** (semitones / 12))
    places = np.linspace(0, len(wave) - 1, length)
    return keep_pitches(np.interp(places, np.arange(len(wave)), wave))


class LongSound:
    """The whole sound, with what is needed to lay many pieces on it quickly."""

    def __init__(self, wave):
        self.size = 1 << int(np.ceil(np.log2(len(wave) + RATE)))
        self.pitches = np.fft.rfft(wave, self.size)
        self.energy = np.concatenate([[0], np.cumsum(wave ** 2)])

    def best_place(self, piece):
        """(highest likeness, its place in seconds)"""
        products = np.fft.irfft(self.pitches * np.conj(np.fft.rfft(piece, self.size)), self.size)
        loudness = self.energy[len(piece):] - self.energy[:-len(piece)]
        floor = 1e-3 * loudness.max()          # near silence nothing is alike
        likeness = np.abs(products[:len(loudness)])
        likeness /= np.sqrt(np.maximum(loudness, floor) * (piece @ piece))
        return float(likeness.max()), int(likeness.argmax()) / RATE


def main(video):
    whole = load_left_side(video)
    low = whole[round(PLACE * RATE):round((PLACE + LENGTH) * RATE)]
    sound = LongSound(keep_pitches(whole))
    print("The sound at 6:02.83, played faster and laid on the whole left side")
    print("semitones   likeness   place      CONTROL, backward")
    for semitones in np.arange(23, 29.5, 0.5):
        piece = play_faster(low, semitones)
        likeness, place = sound.best_place(piece)
        backwards, _ = sound.best_place(piece[::-1])
        print(f"   {semitones:4.1f}       {likeness:.3f}     {int(place // 60)}:{place % 60:05.2f}"
              f"    {backwards:.3f}", flush=True)


if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1] in ("-h", "--help"):
        sys.exit(print(__doc__))
    if not os.path.isfile(sys.argv[1]):
        sys.exit(f"There is no file {sys.argv[1]!r}. Without arguments the program prints help.")
    main(sys.argv[1])
