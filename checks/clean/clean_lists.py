"""Reads the word GREET and the list of characters of MS-DOS in the sound of CLEAN 0.
Written to be read.

    python3 clean_lists.py "♐CLEAN 0-RqJooF8SNL8.webm" "♐CLEAN 0.mp4"

These are two copies of the same video, from the archives of 2019 and 2023. One of them is enough;
the second part uses the first name only.

WHAT IT SHOWS. Somebody opened text files as if they were sound recordings. In a text file every
character is a number (A is 65), and in a sound every number is the height of the wave at one
moment. So the heights of the wave are the numbers of the characters.
1. The right side of the sound opens with one word of five letters, 38 times: GREET.
2. The left side is a list of the characters of MS-DOS, one to a line, again and again, and at
lower and lower speeds.

HOW, PART 1. After the word comes a list of the characters from 0 to Z, one to a line. The program
lays this list on every moment of the first 1.3 seconds and keeps the best. The wave between the
characters is calculated too, so that the moment is exact to a hundredth of a character. The list
gives the moment of every character before it, and how a height becomes a number. The five letters are then
read as heights and averaged over the rounds. No letter of the word is given to the program.

HOW, PART 2. The left side repeats itself every 767 characters; 40 rounds are averaged. A line has
three characters: the sign and the two of the line end. The heights of 128 lines are compared with
the second half of the set of MS-DOS, called code page 437, as Windows writes the same signs. Only
signs that both systems have are used. Every place of the round is tried, forward and backward.
The first half has the letters of the alphabet in order, which any rising sound would fit, so it
is not used for the test. It is printed as text at the place that was found.

GIVEN. 500 characters a second on the right; on the left 3,125 from 0:11, 781 from 0:43 and 100 from
12:10; 767 characters in a round; and
the list from 0 to Z. The height 0 is the number 128, the middle of 0 to 255.

CONTROLS. 1: the list from 0 to Z at the best other moment, and the word read half a character too
late. 2: the best other place of the set of MS-DOS, and other sets of characters at the place
found.

EXPECTED. 1: 38 rounds of 70.8, 81.7, 68.8, 68.8 and 83.6, which is G R E E T (71, 82, 69, 69 and
84), nearly the same in both copies. Half a character later there is no word. In the first round
the G is blurred, because the sound sets in there. 2: likeness 0.99 at one place, 0.64 at most at
any other, and 0.55 at most for the other sets there.

Needs Python 3, numpy, ffmpeg and video_steps.py. The video is fetched with get_files.py.
"""
import sys

import numpy as np

from video_steps import check_files, likeness, sound

RATE = 44100
SILENCE = 128
STRETCHES = ((11.0, 3125), (43.0, 781), (730.0, 100))      # seconds, characters a second
OTHER_SETS = ("cp850", "cp852", "cp857", "mac_roman", "latin_1", "cp1250")


def as_numbers(wave):
    return wave * 128 + SILENCE


def at(wave, moments):
    """The height at moments that may lie between two samples."""
    whole = np.floor(moments).astype(int)
    part = moments - whole
    return wave[whole] * (1 - part) + wave[whole + 1] * part


def text(numbers):
    return "".join(chr(n) if 32 <= n < 127 else "?" for n in np.round(numbers).astype(int))


# ------------------------------------------------------------- Part 1, the right side

def pulse(distance, highest):
    """What one character does to the wave at a distance from its moment, counted in characters.
    A sound program lets the wave run smoothly through the numbers, which makes ripples beside
    them. `highest` is the highest pitch that is left, 1 for all that 500 characters a second can
    make. The ripples are followed for nine characters."""
    fading = np.cos(np.pi * np.clip(distance / 18, -0.5, 0.5)) ** 2
    return highest * np.sinc(highest * distance) * fading


def lay_list(wave, known, step, start, highest):
    """The wave that the known characters would make from this moment on, beside the real one.
    Gives the factor and the constant between both, and how far they differ."""
    inside = np.arange(10, len(known) - 10, 0.25)                 # not the edges
    made = pulse(inside[:, None] - np.arange(len(known)), highest) @ known
    real = at(wave, start + step * inside)
    use = real > 3                                                # below 0 the wave is cut off
    factor, constant = np.polyfit(real[use], made[use], 1)
    miss = factor * real[use] + constant - made[use]
    return np.sqrt((miss ** 2).mean()), start, factor, constant


def opening_word(video):
    wave = as_numbers(sound(video, RATE, side=1, seconds=1.3))
    step = RATE / 500                                             # samples for each character
    known = np.array([n for sign in range(ord("0"), ord("Z") + 1) for n in (sign, 13, 10)], float)
    starts = np.arange(0, len(wave) - step * len(known) - 2)
    scores = np.array([likeness(at(wave, start + step * np.arange(len(known))), known)
                       for start in starts])
    near = starts[scores.argmax()]
    miss, start, factor, constant = min(
        lay_list(wave, known, step, near + move, highest)
        for move in np.arange(-20, 20.5, 0.5) for highest in np.arange(0.84, 1.001, 0.02))
    far = scores[np.abs(starts - start) > 1.5 * step].max()
    print(f'1. {video}\n   the list "0" to "Z" begins at {start / RATE:.4f} s, likeness '
          f"{scores.max():.4f}. Its wave is met within {miss:.2f}")
    print(f"      CONTROL, the best moment more than a character away: {far:.4f}")

    def rounds(shift):
        """Groups of five before the list. The two characters of a line end stand between."""
        places = np.arange(-2 - 5 * 50, -2) + shift
        places = places[start + step * places > 0]
        return factor * at(wave, start + step * places[len(places) % 5:]).reshape(-1, 5) + constant

    word = rounds(0)
    usual = np.median(word[-20:], axis=0)
    first = np.flatnonzero(np.median(np.abs(word - usual), axis=1) > 5)[-1] + 1
    middle = word[first + 1:-1].mean(axis=0)                      # not the two at the edges
    print(f"   before it stand {len(word) - first} rounds of the same five characters: "
          f"{text(middle)}")
    print("      their numbers    " + " ".join(f"{n:6.2f}" for n in middle))
    print("      from round to round "
          + " ".join(f"{n:6.2f}" for n in word[first + 1:-1].std(axis=0)))
    late = rounds(0.5)[first + 1:-1].mean(axis=0)
    print("      CONTROL, half a character later: " + " ".join(f"{n:.2f}" for n in late)
          + f", which would be {text(late)}")


# ------------------------------------------------------------- Part 2, the left side

def in_windows(name):
    """Where a set has a sign that Windows also has: its line from 128 on, and Windows' number."""
    lines, numbers = [], []
    for code in range(128, 256):
        try:
            number = bytes([code]).decode(name).encode("cp1252")[0]
        except UnicodeError:
            continue
        lines.append(code - 128)
        numbers.append(number)
    return np.array(lines), np.array(numbers, float)


def list_of_signs(video, start, characters_a_second):
    size, step = 767, RATE / characters_a_second
    wave = as_numbers(sound(video, RATE, side=0, start=start, seconds=41 * size * step / RATE))
    parts = 8                                                     # moments for each character
    moments = np.arange(size * parts) * step / parts
    a_round = np.mean([at(wave, moments + turn * size * step) for turn in range(40)], axis=0)

    def scores(name, direction):
        """The likeness of a set with the lines that begin at each moment of the round."""
        lines, numbers = in_windows(name)
        places = np.arange(len(a_round))[:, None] + direction * 3 * parts * lines
        heights = a_round[places % len(a_round)]
        heights = heights - heights.mean(axis=1, keepdims=True)
        numbers = numbers - numbers.mean()
        return heights @ numbers / np.linalg.norm(heights, axis=1) / np.linalg.norm(numbers)

    forwards, backwards = scores("cp437", 1), scores("cp437", -1)
    best = int(forwards.argmax())
    away = np.abs((np.arange(len(a_round)) - best + len(a_round) // 2) % len(a_round)
                  - len(a_round) // 2) > parts
    lines, numbers = in_windows("cp437")
    heights = a_round[(best + 3 * parts * lines) % len(a_round)]
    print(f"\n2. from {start:.1f} s, at {characters_a_second:,} characters a second")
    print(f"   the set of MS-DOS, {len(lines)} signs from number 128 on, as Windows writes them: "
          f"likeness {forwards[best]:.4f}")
    print(f"   the heights miss these numbers by {np.median(np.abs(heights - numbers)):.1f} in the "
          "middle; nothing was adjusted")
    print(f"   CONTROL, the best other place, forward or backward: "
          f"{max(forwards[away].max(), backwards.max()):.3f}")
    near = np.r_[best - parts:best + parts + 1] % len(a_round)
    print("   CONTROL, other sets at this place: "
          + ", ".join(f"{name} {scores(name, 1)[near].max():.2f}" for name in OTHER_SETS))
    before = a_round[(best + 3 * parts * (np.arange(48, 127) - 128)) % len(a_round)]
    print("   the lines 48 to 126, not used above, as text:")
    print("   " + text(before))
    print(f"   they miss the numbers 48 to 126 by "
          f"{np.median(np.abs(before - np.arange(48, 127))):.1f} in the middle")


if __name__ == "__main__":
    check_files(sys.argv[1:], __doc__)
    for name in sys.argv[1:]:
        opening_word(name)
    for start, characters_a_second in STRETCHES:
        list_of_signs(sys.argv[1], start, characters_a_second)
