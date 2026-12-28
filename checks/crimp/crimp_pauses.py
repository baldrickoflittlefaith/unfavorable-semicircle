"""Shows that sound and picture of CRIMP go on after each pause where they stopped before it.
Written to be read.

    python3 crimp_pauses.py CRIMP-Oh5MZWl2S8o.webm

CRIMP is silent and black five times. Between the pauses the right side of the sound gives 1,000
pulses a minute, and their heights spell LIST: 50 pulses for each letter, 200 for the word. The
picture repeats every 42 frames.

HOW, SOUND. The six stretches with sound are found. Each is read by itself: the program finds the
beat of its pulses, the height of each pulse, and the place in the word, from 0 to 200, that
explains the heights best. If the sound stopped and went on, each stretch begins at the place where
the one before ended. If the pause only covered it, the word ran on in silence.
HOW, PICTURE. For each stretch the program measures how much the picture changes from one frame to
the next, averaged for each of the 42 places of the round. The frames of the pauses are left out of
the count. This course is compared with that of the next stretch, moved by 0 to 41 frames.

GIVEN. The four heights (75.8, 72.9, 82.7, 83.8 of 255: the letters L, I, S and T), 60
milliseconds from pulse to pulse, and the round of 42 frames. read_crimp.py on CRIMP's page finds
the first two.

CONTROL. The place that would be heard and seen if the word and the round had run on in the pause.

EXPECTED. Sound: all five stretches begin within 0.1 of a pulse of the place where the one before
ended; the control is 23 to 100 pulses away. Picture: at all five pauses the courses agree best if
moved by 0 frames, at 0.51 to 0.66. By luck this would happen once in 42 x 42 x 42 x 42 x 42 tries.

Needs Python 3, numpy and ffmpeg, and video_steps.py in the same folder.
"""
import sys

import numpy as np

from video_steps import check_files, likeness, pictures, sound

RATE = 48000
PULSE = 2880                                       # 60 milliseconds
WORD = 200                                         # pulses
LETTERS = np.repeat([75.8, 72.9, 82.66, 83.84], 50)
ROUND = 42                                         # frames
FRAMES_A_SECOND = 30


def stretches_with_sound(heights):
    """Begin and end of each stretch. A pause is 0.3 seconds or more close to the middle, 128."""
    quiet = np.abs(heights - 128) < 3
    edges = np.flatnonzero(np.diff(np.r_[0, quiet.astype(int), 0]))
    pauses = [(a, b) for a, b in edges.reshape(-1, 2) if b - a > 0.3 * RATE]
    return [(end, start) for (_, end), (start, _) in zip(pauses, pauses[1:])]


def place_in_word(heights):
    """The place in the word, 0 to 200, at which a stretch begins, and how well it fits."""
    whole = len(heights) // PULSE - 1

    def step(first):                               # how clearly pulses begin at this moment
        rows = heights[first:first + whole * PULSE].reshape(whole, PULSE)
        return np.mean(np.median(rows[:, 100:860], axis=1) - np.median(rows[:, 1100:2700], axis=1))

    first = max(range(0, PULSE, 24), key=step)
    count = (len(heights) - first) // PULSE
    pulses = heights[first:first + count * PULSE].reshape(count, PULSE)
    pulses = np.median(pulses[:, 240:720], axis=1)
    misses = [np.abs(pulses - LETTERS[(np.arange(count) + start) % WORD]).mean()
              for start in range(WORD)]
    start = int(np.argmin(misses))
    return (start - first / PULSE) % WORD, misses[start]



def course(frames, first, stop, taken_out):
    """How much the picture changes from frame to frame, for each of the 42 places in the round.
    The frames of the pauses before are not counted."""
    change = np.log(np.abs(np.diff(frames[first:stop], axis=0)).mean(axis=1) + 0.003)
    places = (np.arange(first, stop - 1) - taken_out) % ROUND
    return np.array([np.median(change[places == place]) for place in range(ROUND)])


def main(video):
    heights = 128 + 128 * sound(video, RATE, 1)
    parts = stretches_with_sound(heights)
    print("SOUND. Places in the word, 0 to 200 pulses")
    print("   from       to          begins at   the one before ended at   if it had run on")
    ended = last = None
    for begin, end in parts:
        place, miss = place_in_word(heights[begin:end])
        text = ""
        if ended is not None:
            ran_on = (ended + (begin - last) / PULSE) % WORD
            text = f"{ended:10.2f}               {ran_on:10.2f}"
        print(f"   {begin / RATE:6.2f} s   {end / RATE:6.2f} s   {place:7.2f}     {text}"
              f"     (heights miss by {miss:.2f})")
        ended, last = (place + (end - begin) / PULSE) % WORD, end

    print("\nPICTURE. The round of 42 frames in each stretch, compared with that in the next")
    frames = np.array([frame.ravel() for frame in pictures(video, 50, grey=True)], float)
    taken_out, rounds = 0, []
    for number, (begin, end) in enumerate(parts):
        first, stop = (round(place / RATE * FRAMES_A_SECOND) for place in (begin, end))
        if number:                                 # the frames of all pauses so far
            pause = (begin - parts[number - 1][1]) / RATE * FRAMES_A_SECOND
            taken_out += round(pause)
        rounds.append((course(frames, first + 1, stop - 1, taken_out), taken_out))
    for number, ((one, out), (other, out_later)) in enumerate(zip(rounds, rounds[1:]), 1):
        fits = np.array([likeness(one, np.roll(other, moved)) for moved in range(ROUND)])
        moved, ran_on = int(fits.argmax()), (out - out_later) % ROUND
        print(f"   {number} and {number + 1}: best if moved by {moved:2} frames, likeness "
              f"{fits.max():.2f}. CONTROL, if the round had run on: moved by {ran_on} frames, "
              f"likeness {fits[ran_on]:.2f}")


if __name__ == "__main__":
    check_files(sys.argv[1:2], __doc__)
    main(sys.argv[1])
