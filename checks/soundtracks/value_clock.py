"""Finds out whether a sound was made from a row of values at a steady rate. Written to be read.

    python3 value_clock.py DUAL.webm 5000          DUAL has 5,000 values a second
    python3 value_clock.py JALVINSACH.webm 933.57  JALVINSACH has 933.57
    python3 value_clock.py LONE.webm 2588          LONE has a tone of 1,294 hertz and no values

HOW. If a sound was made from values that follow one another at a steady rate, its wave bends most
where one value passes into the next. 1. The program measures how sharply the wave bends at every
moment. 2. It looks for a steady rhythm in this row of numbers: the strength of every rhythm within
5% of the rate named, divided by the usual strength of its neighbors. 3. It does this for ten
stretches of 40 seconds, spread over the video, each by itself.

GIVEN. Roughly which rate is looked for. A rate is accepted only if the strongest rhythm of the
stretches is the same to a hundredth.

CONTROLS. 1. The strongest other rhythm of the same stretch. 2. The rhythms 50 a second lower and
higher, because some coders leave traces at all multiples of 50. 3. A plain tone also bends its
wave regularly, twice in each swing. The last column gives the strength of a tone of half the rate
in the sound itself: a tone stands far above its neighbors, values do not make one.

EXPECTED. DUAL: 5,000.00 to 5,000.01 in nine of ten stretches; the last is nearly silent.
JALVINSACH: 933.58 in all ten. LONE:
2,588.00, but with a strong tone of 1,294 hertz, so the rhythm is that of the tone.

Needs Python 3, numpy and ffmpeg, and video_steps.py in the same folder.
"""
import subprocess
import sys

import numpy as np

from video_steps import check_files, sound

RATE = 48000
STRETCH = 40                                       # seconds
STRETCHES = 10


def strengths(numbers):
    """The strength of every rhythm in a row of numbers, and how many rhythms lie in 1 hertz."""
    numbers = (numbers - numbers.mean()) * np.hanning(len(numbers))
    return np.abs(np.fft.rfft(numbers)), len(numbers) / RATE


def above_neighbors(strength, places):
    """A strength as a multiple of the usual strength of the 2,000 rhythms around it."""
    return np.array([strength[place] / np.median(strength[max(0, place - 1000):place + 1000])
                     for place in np.atleast_1d(places)])


def main(video, wanted):
    lasts = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                  "-of", "csv=p=0", video], stdout=subprocess.PIPE).stdout)
    print("   from       strongest rhythm   strength   next other   50 less   50 more   "
          f"tone of {wanted / 2:,.0f} Hz")
    for start in np.linspace(2, max(2, lasts - STRETCH - 2), STRETCHES):
        heights = sound(video, RATE, 0, start=start, seconds=STRETCH)
        if len(heights) < STRETCH * RATE // 2 or heights.std() < 1e-3:
            print(f"   {start:7.0f} s   silent")
            continue
        strength, a_hertz = strengths(np.abs(np.diff(heights, 2)))
        places = np.arange(int(wanted * 0.95 * a_hertz), int(wanted * 1.05 * a_hertz))
        local = above_neighbors(strength, places)
        best = int(local.argmax())
        other = local[np.abs(np.arange(len(local)) - best) > a_hertz / 2].max()
        by_fifty = [above_neighbors(strength, places[best] + np.arange(-2, 3)
                                     + int(move * a_hertz)).max() for move in (-50, 50)]
        tone, _ = strengths(heights)
        half = places[best] // 2
        tone = above_neighbors(tone, np.arange(half - 3, half + 4)).max()
        print(f"   {start:7.0f} s   {places[best] / a_hertz:12,.2f}   {local[best]:10.1f}   "
              f"{other:9.1f}   {by_fifty[0]:8.1f}  {by_fifty[1]:8.1f}   {tone:12.1f}")


if __name__ == "__main__":
    check_files(sys.argv[1:2], __doc__)
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], float(sys.argv[2]))
