"""Shows that a row of 24 chords lies under the noise of RUN. Written to be read.

    python3 run_chords.py ♐RUN.mp4

HOW. From 48.7 seconds on the music changes its chord every 4.03 seconds. For each of 24 such
pieces the program measures how loud each note of the scale is. A note is counted in all octaves
from D sharp 2 to B 4, by the power on the note divided by the power a quarter tone beside it, so
that noise, which is as loud beside a note as on it, counts for nothing. Then each of the 24
common chords (12 major, 12 minor, of three notes each) gets a score: the mean of its three notes
less that of the other nine.

GIVEN. The beginning, the 4.03 seconds, and the row of chords in CHORDS. The row was found by
longer programs, which took out an echo first (analysis/run-song). Here nothing is taken out.

CONTROL. The same 24 chords in 10,000 random orders. If the pieces held no such chords, the listed
order would fit no better than these.

EXPECTED. The listed chord is the best of the 24 in 17 of 24 pieces, where luck gives one, and
among the best three in 23. The listed order fits at 312.1; the best of the random orders at 240.7.
All five chords (G flat, A flat, D flat, E flat minor, F minor) belong to the key of D flat major.

The program does not show which piece of music it is. That is unknown.

Needs Python 3, numpy and ffmpeg, and video_steps.py in the same folder.
"""
import sys

import numpy as np

from video_steps import check_files, sound

RATE = 4000                                        # samples a second, enough for these low notes
BEGIN, CHORD_LASTS = 48.7, 4.03                    # seconds
NAMES = "C Db D Eb E F Gb G Ab A Bb B".split()
CHORDS = ("Gb Ab Gb Fm  Db Ebm Db Ebm  Db Ebm Db Ebm  "
          "Gb Ab Gb Fm  Gb Ab Gb Fm  Gb Ab Gb Fm").split()
ALL_CHORDS = NAMES + [name + "m" for name in NAMES]       # m: minor


def notes_of(chord):
    """The three notes of a chord, as numbers from 0 (C) to 11 (B)."""
    root = NAMES.index(chord.rstrip("m"))
    third = 3 if chord.endswith("m") else 4
    return [root, (root + third) % 12, (root + 7) % 12]


def loudness_of_notes(piece):
    """How far each of the 12 notes stands above the sound a quarter tone beside it."""
    size = 1 << 16
    power = np.abs(np.fft.rfft(piece * np.hanning(len(piece)), size)) ** 2
    hertz = np.arange(len(power)) * RATE / size
    key = 69 + 12 * np.log2(np.maximum(hertz, 1) / 440)       # piano keys; 69 is A at 440 hertz
    loudness = np.zeros(12)
    for note in range(39, 72):                                # D sharp 2 to B 4
        away = np.abs(key - note)
        on = power[away < 0.2].max()
        beside = np.median(power[(away > 0.35) & (away < 0.65)])
        loudness[note % 12] += np.log(on / beside)
    return loudness - loudness.mean()


def main(video):
    wave = sound(video, RATE, start=BEGIN, seconds=97)
    scores = np.zeros((len(CHORDS), len(ALL_CHORDS)))
    for number in range(len(CHORDS)):
        first = int((number * CHORD_LASTS + 0.3) * RATE)      # without the change of chord itself
        last = int(((number + 1) * CHORD_LASTS - 0.1) * RATE)
        loudness = loudness_of_notes(wave[first:last])
        for place, chord in enumerate(ALL_CHORDS):
            own = np.isin(np.arange(12), notes_of(chord))
            scores[number, place] = loudness[own].sum() - loudness[~own].sum() / 3
    listed = np.array([ALL_CHORDS.index(chord) for chord in CHORDS])
    pieces = np.arange(len(CHORDS))
    print("   time   listed   best of all 24")
    for number, best in enumerate(scores.argmax(axis=1)):
        second = BEGIN + number * CHORD_LASTS
        print(f"  {second // 60:2.0f}:{second % 60:04.1f}   {CHORDS[number]:6s}   {ALL_CHORDS[best]}")
    better = (scores > scores[pieces, listed][:, None]).sum(axis=1)
    print(f"\nThe listed chord is the best in {(better == 0).sum()} of {len(CHORDS)} pieces, and "
          f"among the best three in {(better < 3).sum()}. By luck: 1 and 3.")
    fit = scores[pieces, listed].sum()
    random = np.random.default_rng(1)
    others = np.array([scores[pieces, random.permutation(listed)].sum() for _ in range(10000)])
    print(f"Fit of the listed order: {fit:.1f}")
    print(f"CONTROL, the same chords in 10,000 random orders: {others.mean():.1f} on average, "
          f"{others.max():.1f} at most; as good as the listed one: {(others >= fit).sum()}")


if __name__ == "__main__":
    check_files(sys.argv[1:], __doc__)
    main(sys.argv[1])
