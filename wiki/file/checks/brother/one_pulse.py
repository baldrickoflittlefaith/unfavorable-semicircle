"""Shows that BROTHER 9 and BROTHER 3 are two pieces of one recording: a pulse runs on across the
cut without losing its beat. Written to be read.

    python3 one_pulse.py "BROTHER 9-....webm" "BROTHER 3-....webm"

HOW. The right side has a pulse now and then: the wave rests at its lowest height for more than 0.06
seconds, jumps to the highest and rests there as long. 1. The program writes down every such jump.
2. It fits one beat to the jumps of each video. 3. It lays the second video behind the first. If the
recording was cut in two, the distance from the last pulse of the first to the first pulse of the
second is a whole number of beats.

GIVEN. The shape of a pulse. The beat is not given.

CONTROL. The videos in the wrong order.

EXPECTED. Every 5.578 seconds in both. BROTHER 9 has 14 pulses on 24 places of the beat, because
some are weaker than the program asks for; BROTHER 3 has 38 on 38. Across the join the beat is
missed by 5 thousandths of a second, and by 2 seconds in the wrong order. A random cut would come
so near about once in 600 times.

Needs Python 3, numpy and ffmpeg, and video_steps.py in the same folder.
"""
import sys

import numpy as np

from video_steps import check_files, sound

RATE = 44100
REST = int(0.06 * RATE)                       # places before and after the jump
JUMP = int(0.003 * RATE)                      # places that the jump may take
HEIGHT = 0.35


def pulses(heights):
    """The times of the jumps, in seconds."""
    low, high = (np.r_[0, np.cumsum(side)] for side in (heights < -HEIGHT, heights > HEIGHT))
    places = np.arange(REST + JUMP, len(heights) - REST - JUMP)
    before = low[places - JUMP] - low[places - JUMP - REST]
    after = high[places + JUMP + REST] - high[places + JUMP]
    found = places[(before > 0.95 * REST) & (after > 0.95 * REST)]
    if not len(found):
        sys.exit("No pulse was found. Is this the right video?")
    times = []
    for group in np.split(found, np.flatnonzero(np.diff(found) > 100) + 1):
        start = group[0] - JUMP
        times.append(start + int(np.diff(heights[start:group[-1] + 2 * JUMP]).argmax()))
    return np.array(times) / RATE


def beat_of(times):
    """The beat, the time of its first place, and the place of each pulse."""
    beat = np.median(np.diff(times))
    for _ in range(3):
        places = np.round((times - times[0]) / beat)
        beat, first = np.polyfit(places, times, 1)
    return beat, first, places


def main(videos):
    found = []
    for video in videos:
        heights = sound(video, RATE, 1)
        times = pulses(heights)
        beat, first, places = beat_of(times)
        miss = np.abs(times - first - beat * places).max()
        print(f"{video}: {len(times)} pulses on {int(places[-1]) + 1} places, {times[0]:.2f} to "
              f"{times[-1]:.2f} s, one beat {beat:.4f} s, farthest off {miss * 1000:.1f} ms")
        found.append((len(heights) / RATE, beat, first))
    for name, (one, other) in (("in this order", found), ("CONTROL, the other way around",
                                                          found[::-1])):
        lasts, beat, first = one
        beats = (lasts + other[2] - first) / beat
        print(f"{name}: {beats:.3f} beats between the first pulses, "
              f"{(beats - round(beats)) * beat * 1000:+.0f} ms from a whole number")


if __name__ == "__main__":
    check_files(sys.argv[1:3], __doc__, least=2)
    main(sys.argv[1:3])
