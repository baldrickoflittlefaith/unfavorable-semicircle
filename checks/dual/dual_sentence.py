"""Reads the sentence in the quiet parts of the sound of DUAL 5. Written to be read.

    python3 dual_sentence.py download   fetches DUAL 5 (60 MB) from the Internet Archive
    python3 dual_sentence.py FILE       uses a copy of DUAL 5 (MP4) that is already there

WHAT IT SHOWS. Between bursts of noise the wave of DUAL's sound does not swing. It rests at one
height for about two seconds and then steps to the next. Each height is the number of a letter, as
computers store it: A is 65, B is 66, C is 67 and so on.

HOW. 1. Every place where the wave rests is found and its height measured. 2. If the heights are
letters, all of them are whole multiples of one small step, counted from silence. The program
tries 5,500 sizes of the step and keeps the one that fits best. It is given no letter. 3. The
multiples are written as letters.

WHAT IT IS GIVEN. Silence is the number 128, the middle of 0 to 255. Step 4 shows what other
values give.

EXPECTED. THEREISALWAYSMORE, 22 times, in two of them with a burst of noise in the middle. Near
the end, after 58 minutes, the sound is cut up and only parts of the sentence are left. The
control replaces the heights by random ones, 200 times. The best step then always fits worse.

SECOND CONTROL. The first 17 heights are turned into letters with every step and every value of
silence that give capitals only. Each result is compared with the 1,000 commonest words of the book
in neo.txt, Pride and Prejudice. Only the sentence should consist of such words, and random heights
should give none. This step is left out if neo.txt is not in the folder.
The loud noise between the quiet parts is not examined here.

The MP4 copy is needed. In the WebM copy of the same video the heights are slightly shifted. Needs
Python 3, numpy and ffmpeg.
"""
import collections
import hashlib
import os
import re
import shutil
import subprocess
import sys
import urllib.parse
import urllib.request

import numpy as np

ADDRESS = "https://archive.org/download/unfavorablesemicircle_201912/youtube2/"
NAME = "\u2650DUAL 5-yRm1LNID5sc.mp4"
# the checksum that the Internet Archive states
SHA1 = "4bcfe5f58daccbb87ed46df313ddc742c3736f73"

# heights a second: enough for a wave that rests for a second or more
RATE = 200
SHORTEST_REST = 120              # heights, that is 0.6 seconds
# two heights closer than this count as the same (full height is 1)
SAME_HEIGHT = 0.004
SILENCE = 128
STEPS = np.arange(0.001, 0.012, 0.000002)               # the sizes of the step that are tried


def read_wave(video):
    """The left side of the sound. Both sides are the same. Silence is 0 here, and full height is
    1."""
    command = ["ffmpeg", "-nostdin", "-v", "error", "-i", video, "-map", "0:a:0",
               "-af", "pan=mono|c0=c0", "-ar", str(RATE), "-f", "f32le", "-"]
    result = subprocess.run(command, stdout=subprocess.PIPE)
    if result.returncode or not result.stdout:
        sys.exit(f"ffmpeg could not read the sound of {video!r}.")
    wave = np.frombuffer(result.stdout, "<f4").astype(float)
    return np.convolve(wave, np.ones(10) / 10, "same")   # smoothed over 0.05 seconds


def find_rests(wave):
    """Every stretch in which the wave stays level: (when it begins in seconds, its height)."""
    rests = []
    start = 0
    while start + SHORTEST_REST <= len(wave):
        end = start + SHORTEST_REST
        if np.ptp(wave[start:end]) > SAME_HEIGHT:        # the highest less the lowest
            start += 5
            continue
        height = np.median(wave[start:end])
        while end < len(wave) and abs(wave[end] - height) < SAME_HEIGHT:
            end += 1
        rests.append((start / RATE, np.median(wave[start + 15:end - 15])))
        start = end
    # silence is left out
    return [(when, height) for when, height in rests if abs(height) > 0.02]


def average_miss(heights, step):
    """How far the heights lie from whole multiples of a step: 0 is exact, and luck gives 0.25."""
    multiples = heights / step
    return np.abs(multiples - np.round(multiples)).mean()


def find_step(heights):
    """The step that fits best, with its miss, and the best miss of a step that is not related to
    it."""
    misses = np.array([average_miss(heights, step) for step in STEPS])
    best = STEPS[np.argmin(misses)]
    # If all heights are multiples of a step, they are also multiples of its half, its third and
    # so on. Such steps would fit too and are no rivals, so only the others are compared
    unrelated = [miss for step, miss in zip(STEPS, misses)
                 if abs(best / step - round(best / step)) > 0.01]
    return best, misses.min(), min(unrelated)


def control_with_random_heights(heights, step, tries=200):
    """There are only a few different heights, and few heights are easier to fit than many. So
    each control has as many different ones, used as often, but at random places between the
    lowest and the highest.
    """
    letters, which = np.unique(np.round(heights / step), return_inverse=True)
    chance = np.random.default_rng(1)
    misses = []
    for _ in range(tries):
        places = chance.uniform(heights.min(), heights.max(), len(letters))
        misses.append(find_step(places[which])[1])
    return len(letters), min(misses), np.median(misses)


def common_words(name):
    """The 1,000 commonest words of a book. Of the words of one letter only A and I are kept."""
    with open(name, encoding="latin-1") as file:
        words = collections.Counter(re.findall("[A-Z]+", file.read().upper()))
    commonest = [word for word, _ in words.most_common() if len(word) > 1 or word in "AI"]
    return set(commonest[:1000])


def is_words(text, words):
    """Whether the whole text can be cut into at most six of the words."""
    fewest = [0] + [99] * len(text)
    for end in range(1, len(text) + 1):
        for begin in range(max(0, end - 14), end):
            if text[begin:end] in words:
                fewest[end] = min(fewest[end], fewest[begin] + 1)
    return fewest[-1] <= 6


def readings(heights):
    """Everything that the heights can spell in capitals, with any step and any value of silence."""
    found = set()
    for step in STEPS[::5]:
        numbers = np.round(heights / step).astype(int)
        for silence in range(65 - numbers.min(), 91 - numbers.max()):
            found.add("".join(chr(silence + number) for number in numbers))
    return found


def control_with_words(heights, step, book, tries=300):
    words = common_words(book)
    found = readings(heights)
    made_of_words = sorted(text for text in found if is_words(text, words))
    print(f"5. with any step and any silence the 17 heights spell {len(found):,} different rows of "
          f"capitals.\n   Made of at most six common words: {', '.join(made_of_words) or 'none'}")
    letters, which = np.unique(np.round(heights / step), return_inverse=True)
    chance = np.random.default_rng(1)
    hits = []
    for _ in range(tries):
        places = chance.uniform(heights.min(), heights.max(), len(letters))
        hits += [text for text in readings(places[which]) if is_words(text, words)]
    print(f"   CONTROL, {tries} times 17 random heights that repeat at the same places: {len(hits)} "
          f"such rows {' '.join(hits[:3])}")


def as_text(numbers):
    return "".join(chr(number) if 32 <= number < 127 else "?" for number in numbers)


def print_passages(rests, numbers):
    """A pause of more than ten seconds begins a new line. There the loud noise is heard."""
    text, began, last = "", rests[0][0], rests[0][0]
    for (when, _), letter in zip(rests, as_text(numbers)):
        if when - last > 10:
            print(f"   {int(began // 60):2d}:{began % 60:04.1f}  {text}")
            text, began = "", when
        text += letter
        last = when
    print(f"   {int(began // 60):2d}:{began % 60:04.1f}  {text}")


def main(video):
    rests = find_rests(read_wave(video))
    heights = np.array([height for _, height in rests])
    print(f"1. the wave rests {len(rests)} times. The first 17 heights, where full height is 1:")
    print("  ", *[f"{height:.4f}" for height in heights[:17]])

    kinds = 0 if len(heights) < 17 else 1 + np.sum(np.diff(np.sort(heights)) > SAME_HEIGHT / 2)
    if kinds < 6:
        sys.exit(f"There are {len(heights)} rests with {kinds} different heights. At least 17 rests and 6 heights "
                 "are needed: a few heights\nfit some step by luck. This sound holds no text of the kind that is "
                 "read here.")

    step, miss, unrelated = find_step(heights)
    print(f"2. the heights are whole multiples of {step:.6f}")
    print(f"   they miss by {miss:.3f} of a step on average; the best unrelated step misses by "
          f"{unrelated:.3f}, and luck gives 0.25")
    different, best_control, middle_control = control_with_random_heights(heights, step)
    print(f"   CONTROL, random heights in place of the {different} different ones, 200 times:")
    print(f"      the best step misses by {middle_control:.3f} (middle) and "
          f"{best_control:.3f} (lowest)")

    multiples = heights / step
    print(f"3. counted from silence at {SILENCE}, the first 17 are")
    print("  ", *[f"{SILENCE + multiple:.1f}" for multiple in multiples[:17]])
    numbers = np.round(multiples).astype(int)
    print("   and as letters, a line for each quiet part:")
    print_passages(rests, SILENCE + numbers)
    text = as_text(SILENCE + numbers)
    print(f"   THEREISALWAYSMORE occurs {text.count('THEREISALWAYSMORE')} times. Where a line ends"
          "\n   inside it, a burst of noise interrupts it")

    print("4. the one thing that is given. With silence at another number, the first 17 would be")
    for silence in (126, 127, 128, 129, 130):
        print(f"   {silence}: {as_text(silence + numbers[:17])}")
    if os.path.isfile("neo.txt"):
        control_with_words(heights[:17], step, "neo.txt")
    else:
        print("5. left out, because neo.txt is not in this folder")
    print("\nThe reading is right if one step fits far better than all others and better than "
          "every\ncontrol, and if the letters then form words. The program "
          "is given no word of the sentence.")


def download():
    if not os.path.exists(NAME):
        address = ADDRESS + urllib.parse.quote(NAME)
        print(f"downloading {address} (60 MB)", flush=True)
        try:
            urllib.request.urlretrieve(address, NAME + ".part")
        except OSError as error:
            sys.exit(f"The download failed: {error}\n"
                     "The file can be saved by hand from that address.")
        os.rename(NAME + ".part", NAME)
    return NAME


if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1] in ("-h", "--help"):
        sys.exit(__doc__)
    if not shutil.which("ffmpeg"):
        sys.exit("This program needs ffmpeg, a free program that decodes videos: "
                 "https://ffmpeg.org")
    file_name = download() if sys.argv[1] == "download" else sys.argv[1]
    if not os.path.isfile(file_name):
        sys.exit(f"There is no file {file_name!r}. Run the program without a file name for help.")
    with open(file_name, "rb") as file:
        if hashlib.sha1(file.read()).hexdigest() != SHA1:
            print("NOTE: this is not the copy that the published figures come from. "
                  "They may differ.")
    main(file_name)
