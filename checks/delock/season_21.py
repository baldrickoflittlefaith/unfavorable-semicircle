"""Compares the three tones of season 21 with the sound of DELOCK. Written to be read.

    python3 season_21.py DELOCK CLIP CLIP CLIP

    DELOCK: "♐DELOCK.mp4"
    CLIPS:  ♐201540-TTHMxPt8v6s.mp4 ♐382728-ZfWrmHOeNUk.mp4 ♐480501-OwZiCIXjPA4.mp4

WHY THE WAVES ARE NOT COMPARED. The tones are very long and steady. If they are a moment of
DELOCK, stretched many times, only the pitches are left of it, each as loud as in that moment.

HOW. For each clip, and for every moment of 0.4 seconds in DELOCK, the loudness of 40 pitches is
measured, a half tone apart, from 200 to 2,000 Hz. The two rows of 40 numbers are compared.
The measure is the likeness (correlation): 1 is the same mixture of pitches, 0 unrelated.

GIVEN. Nothing but the videos.

CONTROL. The other moments of DELOCK, more than a second away.

EXPECTED. 201540 is most like DELOCK at 10.65 seconds, 382728 at 10.75 and 480501 at 10.90, each at
0.974 or more; moments more than a second away have 0.941 at most. This does not show the
stretching itself. Two clips of another series have the numbers 201540 and 480501 as well. They
reach 0.941 and 0.839, both at 28.05 seconds.

Needs Python 3, numpy and ffmpeg, and video_steps.py in the same folder.
"""
import sys

import numpy as np

from video_steps import check_files, likeness, sound

RATE = 16000
MOMENT = 0.4                                       # seconds
EDGES = 200 * 2 ** (np.arange(41) / 12)            # hertz


def pitches(wave):
    """The loudness of each of the 40 pitches, on the scale of the ear (logarithm)."""
    size = 2 ** 17
    power = np.abs(np.fft.rfft(wave * np.hanning(len(wave)), size)) ** 2
    hertz = np.fft.rfftfreq(size, 1 / RATE)
    return np.log10([power[(hertz >= low) & (hertz < high)].sum() + 1e-12
                     for low, high in zip(EDGES, EDGES[1:])])


def main(delock, *clips):
    wave = sound(delock, RATE)
    count = int(MOMENT * RATE)
    starts = [start for start in range(0, len(wave) - count, RATE // 20)
              if wave[start:start + count].std() > 1e-3]
    moments = np.array([pitches(wave[start:start + count]) for start in starts])
    times = np.array(starts) / RATE + MOMENT / 2
    for clip in clips:
        tone = sound(clip, RATE)[int(0.3 * RATE):-int(0.3 * RATE)]
        row = pitches(tone)
        scores = np.array([likeness(row, moment) for moment in moments])
        order = np.argsort(-scores)
        best = times[order[0]]
        far = np.abs(times - best) > 1
        print(f"{clip}: most like DELOCK at {best:.2f} s, {scores[order[0]]:.3f}. CONTROL, more "
              f"than 1 s away: {scores[far].max():.3f}, at {times[far][scores[far].argmax()]:.2f} s; "
              f"in the middle case {np.median(scores):.2f}")


if __name__ == "__main__":
    check_files(sys.argv[1:], __doc__, least=2)
    main(*sys.argv[1:])
