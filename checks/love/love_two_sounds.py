"""Shows that the sound of LOVE is two sounds added together, each made so loud that its wave has
only two heights, and takes them apart. Written to be read.

    python3 love_two_sounds.py LOVE-y7FTAXLzWzg.webm "♐BRING-XmpxptOVfi4.mp4"
    python3 love_two_sounds.py LOVE-y7FTAXLzWzg.webm "♐BRING-XmpxptOVfi4.mp4" write
                                                         also saves the two sounds of LOVE

HOW. A sound that is made far too loud is cut off at the top and at the bottom, and its wave jumps
between two heights. Two such sounds added together give four heights: both down, one up, the
other up, both up. The two steps can then be measured in two ways each, and both must agree:
    highest - third  = second - lowest            (the step of the louder sound)
    highest - second = third - lowest             (the step of the quieter sound)
1. The program collects all places where the wave is level, which means that it moves by less than
0.03 to either side, and counts how often each height occurs. 2. It takes the four most frequent
heights, at least 0.1 apart. 3. It compares the steps. 4. It writes down, for every level place,
whether each of the two sounds is up or down.

THE RIVAL. A single sound whose wave rings after each jump could also rest at four heights. Then
the smaller step would depend on the larger one: the quieter sound would be up more often in one
state of the louder sound than in the other. Step 4 counts this.

GIVEN. That there are four heights. Their places are not given.

CONTROL. BRING, whose sound is a single one made far too loud. It should have two heights only.

EXPECTED. LOVE: heights -0.59, -0.41, -0.11 and 0.07. Steps 0.48 and 0.48, 0.18 and 0.18. The
quieter sound is up for 13.4% of the time in one state of the louder one and for 12.4% in the
other. 49% of the wave rests at one of the four heights; the rest is damaged or on its way from
one height to another, and there the program keeps the last sure height. BRING: two heights, and
every other height is rare.

Needs Python 3, numpy and ffmpeg, and video_steps.py in the same folder.
"""
import sys
import wave

import numpy as np

from video_steps import check_files, sound

RATE = 44100
LEVEL = 0.03                                # a level wave moves less than this from place to place
NEAR = 0.05                                 # a place belongs to a height if it is this close
APART = 0.1                                 # two heights are at least this far apart
WIDTH = 0.01                                # width of a class in the count of heights


def level_places(heights):
    """True where the wave does not move, neither from the place before nor to the next."""
    still = np.abs(np.diff(heights)) < LEVEL
    return np.r_[False, still[1:] & still[:-1], False]


def frequent_heights(heights, number):
    """The most frequent heights, from the lowest to the highest, and their shares."""
    count, edges = np.histogram(heights, np.arange(-1.3, 1.3, WIDTH))
    count = np.convolve(count, np.ones(3) / 3, "same")
    middle = (edges[1:] + edges[:-1]) / 2
    middle_is_silent = np.abs(middle) < 0.02              # the pauses rest at 0 and are left out
    count[middle_is_silent] = 0
    found = []
    while len(found) < number:
        best = int(count.argmax())
        found.append(middle[best])
        count[np.abs(middle - middle[best]) < APART] = 0
    found = np.sort(found)
    return found, np.array([np.mean(np.abs(heights - height) < NEAR) for height in found])


def save(name, sound_heights):
    with wave.open(name, "wb") as file:
        file.setnchannels(1)
        file.setsampwidth(2)
        file.setframerate(RATE)
        file.writeframes((sound_heights * 6000).astype("<i2").tobytes())
    print("saved", name)


def main(video, control, write):
    heights = sound(video, RATE)
    level = level_places(heights)
    print(f"{video}: {len(heights) / RATE:.1f} seconds, {level.mean():.0%} of the wave is level")

    four, shares = frequent_heights(heights[level], 4)
    print("\n1. the most frequent heights:", ", ".join(f"{h:.2f} ({s:.0%})"
                                                       for h, s in zip(four, shares)))
    low, second, third, high = four
    print("2. the steps between them")
    print(f"   louder sound : {third - low:.2f} and {high - second:.2f}")
    print(f"   quieter sound: {second - low:.2f} and {high - third:.2f}")

    # Which of the four heights is it? Even numbers: the quieter sound is down. 2 and 3: the
    # louder one is up. Where no height is near, the last sure one is kept.
    distance = np.abs(heights[:, None] - four)
    state = distance.argmin(axis=1)
    sure = level & (distance.min(axis=1) < NEAR)
    last_sure = np.maximum.accumulate(np.where(sure, np.arange(len(heights)), 0))
    state = state[last_sure]
    louder, quieter = state >= 2, state % 2 == 1
    print(f"3. {sure.mean():.0%} of the wave rests at one of the four heights")
    up, down = quieter[sure & louder].mean(), quieter[sure & ~louder].mean()
    print(f"   the quieter sound is up for {up:.1%} of the time while the louder one is up, and "
          f"for {down:.1%} while it is down")

    if write:
        save("louder.wav", np.where(louder, 1.0, -1.0))
        save("quieter.wav", np.where(quieter, 1.0, -1.0))


    heights = sound(control, RATE)
    heights = heights[level_places(heights)]
    found, shares = frequent_heights(heights, 4)
    print(f"4. CONTROL, {control}, a single overloaded sound. The four most frequent heights:\n   ",
          ", ".join(f"{h:.2f} ({s:.1%})" for h, s in zip(found, shares)))


if __name__ == "__main__":
    check_files(sys.argv[1:3], __doc__, least=2)
    main(sys.argv[1], sys.argv[2], "write" in sys.argv[3:])
