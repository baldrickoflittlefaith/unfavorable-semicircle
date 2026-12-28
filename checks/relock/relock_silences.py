"""Shows that the sound of RELOCK is switched off 61 times a second, and that the silences were put
between pieces of the sound and not over it. Written to be read.

    python3 relock_silences.py RELOCK-9pV9mwnaeVA.webm

HOW. 1. THE BEAT. The loudness is averaged for each part of a round of 1/61 second (723 places at
44,100 a second), over the whole video. If the switch keeps its beat, the averages show one quiet
part. A beat that is wrong by a tenth smears it out. 2. INSERTED OR LAID OVER? A wave moves
further the longer one waits. Inside the sounding pieces the program measures how far the wave
moves over known gaps of 0 to 240 places. Then it measures how far it moves from the end of one
piece to the beginning of the next, and looks up which gap this equals. Four places on each side
of a silence are left out, because compression blurs them. So if the sound was stopped and went
on, the step equals a gap of 8 places. If silence was laid over a sound that ran on, it equals a
gap of 128. Each stretch of 150 seconds is read by itself, on both sides.

GIVEN. That there are about 61 silences a second and that they last about 120 places.

CONTROLS. 1. Beats of 60.9 and 61.1 a second. 2. A stretch counts only if gaps of 8 and of 128
places give clearly different steps in it, by a third or more. The others are marked "cannot
tell".

EXPECTED. At 61 a second 8 of the 48 parts of the round, one sixth, are quiet: 0.11 of the usual
loudness. At 60.9 and 61.1 none is. Of the 20 stretches that can tell, 17 equal a gap of 8 places
and one of 16. The two from 15:00 on give 48, so there the exact place is not settled. None comes
near 128.

Needs Python 3, numpy and ffmpeg, and video_steps.py in the same folder.
"""
import subprocess
import sys

import numpy as np

from video_steps import check_files

RATE = 44100
ROUND = RATE / 61
BEATS = (61.0, 60.9, 61.1)
HALF = 60.2                                        # half the length of a silence, in places
BLUR = 4                                           # places left out beside a silence
SHORT = 12                                         # places that are averaged for a height
GAPS = np.arange(0, 241, 8)
STRETCH = 150                                      # seconds


def in_stretches(video, side):
    """The sound, 150 seconds at a time with a second more at each end, so that it does not fill
    the memory. It is decoded in one run, because a jump into the video can miss the exact place.
    With each stretch come its first second and the place where the reading begins."""
    command = ["ffmpeg", "-nostdin", "-v", "fatal", "-i", video, "-map", "0:a:0", "-af",
               f"pan=mono|c0=c{side}", "-ar", str(RATE), "-f", "f32le", "-"]
    begin, origin, heights = 0, 0, np.zeros(0, np.float32)
    with subprocess.Popen(command, stdout=subprocess.PIPE) as process:
        while True:
            wanted = (begin + STRETCH + 1) * RATE - origin
            data = process.stdout.read(4 * (wanted - len(heights)))
            heights = np.concatenate([heights, np.frombuffer(data, "<f4")])
            if len(heights) <= begin * RATE - origin:
                return
            yield begin, origin, heights
            if len(heights) < wanted:
                return
            begin += STRETCH
            origin, heights = (begin - 1) * RATE, heights[(begin - 1) * RATE - origin:]


def quiet_parts(video, side):
    """For each beat the loudness at each of 48 parts of the round, as a share of the middle one."""
    sums, counts = np.zeros((len(BEATS), 48)), np.zeros((len(BEATS), 48))
    for begin, origin, heights in in_stretches(video, side):
        own = heights[begin * RATE - origin:][:STRETCH * RATE]
        places = np.arange(len(own)) + begin * RATE
        for k, a_second in enumerate(BEATS):
            part = (places * (a_second / RATE) % 1 * 48).astype(np.int8)
            sums[k] += np.bincount(part, np.abs(own), 48)
            counts[k] += np.bincount(part, minlength=48)
    loud = sums / counts
    return loud / np.median(loud, axis=1, keepdims=True)


def main(video):
    for side, name in ((0, "LEFT"), (1, "RIGHT")):
        print(f"{name}\n1. quietest and loudest of 48 parts of the round, 1 is the middle one")
        beats = quiet_parts(video, side)
        for a_second, loud in zip(BEATS, beats):
            print(f"   {'' if a_second == 61 else 'CONTROL, '}{a_second} a second: {loud.min():.2f} "
                  f"and {loud.max():.2f}; {np.sum(loud < 0.5)} parts of 48 under one half")
        five = sum(np.roll(beats[0], k) for k in range(-2, 3))
        middle = (int(five.argmin()) + 0.5) / 48 * ROUND

        print("2. which gap inside the sound equals the step across the silences?")
        chance = np.random.default_rng(1)
        for begin, origin, heights in in_stretches(video, side):
            total = np.r_[0, np.cumsum(heights.astype(float))]
            volume = np.r_[0, np.cumsum(np.abs(heights).astype(float))]
            height = lambda place: (total[place + SHORT] - total[place]) / SHORT
            # The middles of all silences of this stretch, counted from the start of the video
            centre = np.arange(2, int((begin + STRETCH + 1) * RATE / ROUND)) * ROUND + middle
            centre = centre[(centre >= begin * RATE) & (centre < (begin + STRETCH) * RATE)]
            stops = np.round(centre - HALF).astype(int) - BLUR - origin
            starts = np.round(centre + HALF).astype(int) + BLUR - origin
            inner = (stops >= 400) & (starts < len(heights) - 1000)
            stops, starts = stops[inner], starts[inner]
            sounding = ((volume[stops] - volume[stops - 400] > 0.03 * 400)
                        & (volume[starts + 400] - volume[starts] > 0.03 * 400))
            stops, starts = stops[sounding], starts[sounding]
            if len(stops) < 500:
                continue
            inside = starts + chance.integers(0, 290, len(starts))
            curve = np.array([np.median((height(inside + SHORT + gap) - height(inside)) ** 2)
                              for gap in GAPS])
            step = np.median((height(starts) - height(stops - SHORT + 1)) ** 2)
            nearest = GAPS[np.abs(curve[:17] - step).argmin()]
            can_tell = not 0.75 < curve[16] / curve[1] < 1.333
            print(f"   {begin // 60:2}:{begin % 60:02} on, {len(stops):5,} silences: a gap of "
                  f"{nearest:3} places{'' if can_tell else '   (cannot tell)'}")


if __name__ == "__main__":
    check_files(sys.argv[1:2], __doc__)
    main(sys.argv[1])
