"""Shows that the noise in RUN is an echo that feeds itself upside down. Written to be read.

    python3 upside_down_echo.py RUN.mp4 PORT.mp4

HOW. If a sound contains its own copy, turned upside down and some time later, then the sound and
the same sound laid on it with that delay cancel each other. The program adds the sound to itself
with every delay from 5 milliseconds to 1 second and measures the loudness of the sum. Two
unrelated sounds of equal loudness give +3 decibels (dB). A cancellation gives less than 0.
If the echo is fed back into itself, the copy is copied again: at twice the delay the likeness
(correlation) must be positive, at three times negative, and so on, a little weaker each time.

GIVEN. Which seconds of RUN are read. The delay is not given.

CONTROL. The same with PORT, another video of the same channel.

EXPECTED. In RUN the deepest place lies between 375.9 and 377.4 milliseconds in every passage, at
-7.5 to +0.3 dB, and the signs of the likeness change from one multiple of the delay to the next.
In PORT no delay gives less than +1.5 dB.

Needs Python 3, numpy and ffmpeg, and video_steps.py in the same folder.
"""
import sys

import numpy as np

from video_steps import check_files, sound

RATE = 16000
SHORTEST, LONGEST = 0.005, 1.0                             # delays, seconds
PASSAGES = {"RUN": [(10.0, 4.5), (10.2, 13.5), (25.5, 6), (40, 4), (48.5, 46), (95.6, 12.4),
                    (116.4, 11.2), (129.5, 13.5)],         # begin and length in seconds
            "PORT, control": [(2, 20), (30, 20), (100, 20), (300, 20)]}


def compare_with_itself(heights):
    """For every delay up to 2 seconds: the likeness of the sound with the later sound, and the
    loudness of their sum against the later sound, in dB."""
    heights = heights - heights.mean()
    count, delays = len(heights), np.arange(min(2 * RATE, len(heights) // 2))
    size = 2 ** int(np.ceil(np.log2(2 * count)))
    products = np.fft.irfft(np.abs(np.fft.rfft(heights, size)) ** 2, size)[:len(delays)]
    power = np.r_[0, np.cumsum(heights ** 2)]
    later, earlier = power[count] - power[delays], power[count - delays]
    return (products / np.sqrt(later * earlier),
            10 * np.log10((later + earlier + 2 * products) / later))


def strongest_near(likeness, delay):
    """The strongest likeness within a millisecond of a delay, with its sign."""
    near = likeness[delay - RATE // 1000:delay + RATE // 1000 + 1]
    return near[np.abs(near).argmax()]


def main(videos):
    for (name, passages), video in zip(PASSAGES.items(), videos):
        print(f"{name}\n   seconds            delay     loudness of the sum   usual     "
              "likeness at 1, 2, 3, 4 times the delay")
        for start, length in passages:
            likeness, loudness = compare_with_itself(sound(video, RATE, start=start,
                                                           seconds=length))
            part = loudness[int(SHORTEST * RATE):int(LONGEST * RATE)]
            delay = int(part.argmin()) + int(SHORTEST * RATE)
            several = [strongest_near(likeness, delay * times) for times in (1, 2, 3, 4)
                       if delay * times < len(likeness) - 20]
            print(f"   {start:5.1f} to {start + length:5.1f}   {delay / RATE * 1000:7.2f} ms   "
                  f"{part.min():+9.2f} dB        {np.median(part):+.2f} dB   ",
                  " ".join(f"{value:+.2f}" for value in several))


if __name__ == "__main__":
    check_files(sys.argv[1:3], __doc__, least=2)
    main(sys.argv[1:3])
