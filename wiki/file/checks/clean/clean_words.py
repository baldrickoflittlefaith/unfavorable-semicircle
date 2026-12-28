"""Reads the words in the right side of the sound of CLEAN 0. Written to be read.

    python3 clean_words.py download   fetches CLEAN 0 (8 MB) from the Internet Archive and reads it
    python3 clean_words.py FILE       the same with a copy of CLEAN 0 that is already there

WHAT IT SHOWS. Somebody opened a text file as if it were a sound recording. In a text file every
character is a number (a is 97, a period 46), and in a sound every number is the height of the
wave at one moment. So the heights of the wave are the numbers of the characters.

HOW. The text comes around again and again, so 20 rounds are averaged. Two things are not known:
the exact moment at which each character stands, and how much of the highest pitches the video has
lost. The program tries 5,000 combinations and keeps the one whose heights lie closest to WHOLE
numbers, because characters are whole numbers. It is given no word and no letter.

WHAT IT IS GIVEN. 300 characters a second, and that silence is the number 128 (the middle of 0 to
255).

EXPECTED. The words "stabilitory", "hold", "testing" and "no_results". Rows of periods stand
between them; one is printed as "-", because its height falls just below the limit. The line of
the interruption goes on into the next loop, so "no_results" is followed by one more s. The
control, which is the
same sound with its pitches displaced at random, gives only a jumble. Needs Python 3, numpy and
ffmpeg.
"""
import hashlib
import os
import shutil
import subprocess
import sys
import urllib.parse
import urllib.request

import numpy as np

ADDRESS = "https://archive.org/download/unfavorablesemicircle_201912/youtube2/"
NAME = "\u2650CLEAN 0-RqJooF8SNL8.webm"
# the checksum that the Internet Archive states
SHA1 = "157653294c7ba5cd3a37e57c96ab2a37669442b1"

CHARACTERS_A_SECOND = 300
HEIGHTS_PER_CHARACTER = 8                               # so 2,400 heights a second
RATE = CHARACTERS_A_SECOND * HEIGHTS_PER_CHARACTER
SILENCE = 128
ROUNDS = 20                                             # how many rounds of the text are averaged
REACH = 80                                              # a character disturbs this many neighbours


# ------------------------------------------------------------- Step 1. From the video to the wave

def read_right_channel(video):
    """The right side of the sound, as numbers from 0 to 255 with silence at 128."""
    command = ["ffmpeg", "-nostdin", "-v", "error", "-i", video, "-map", "0:a:0",
               "-af", "pan=mono|c0=c1", "-ar", str(RATE), "-f", "f32le", "-"]
    result = subprocess.run(command, stdout=subprocess.PIPE)
    if result.returncode or not result.stdout:
        sys.exit(f"ffmpeg could not read the sound of {video!r}.")
    wave = np.frombuffer(result.stdout, "<f4").astype(float) * 128
    # 300 characters a second cannot make a pitch above 150 Hz. What lies above is noise of the
    # video
    pitches = np.fft.rfft(wave)
    pitches[np.fft.rfftfreq(len(wave), 1 / RATE) > CHARACTERS_A_SECOND / 2] = 0
    return np.fft.irfft(pitches, len(wave)) + SILENCE


# -------------------------------------------------------- Step 2. How often does the text repeat?

def likeness(one, other):
    """1 is identical, 0 is unrelated."""
    return np.corrcoef(one, other)[0, 1]


def find_repeats(heights):
    """Lay the sound over itself, moved by 2, 3, 4 ... characters, and see where it agrees best."""
    piece = heights[:45000]
    score = {move: likeness(piece, heights[move:move + len(piece)]) for move in range(2, 20001)}
    short = max(range(2, 101), key=score.get)
    long = max(range(101, 20001), key=score.get)
    print("2. the sound repeats itself")
    print(f"   after {short} characters, at a likeness of {score[short]:.4f}")
    print(f"   after {long} characters, at a likeness of {score[long]:.4f}: "
          "this is one whole round")
    return short, long


# --------------------------------------------------- Step 3. Where is the short loop interrupted?

def find_interruptions(text_round, loop):
    """Nearly everywhere a height equals the one 21 characters away. The places where it does not
    are the interruptions. Returns the round, turned so that it begins with plain loop, and the
    places.
    """
    def differs(heights):
        later = np.abs(heights - np.roll(heights, -loop))
        earlier = np.abs(heights - np.roll(heights, loop))
        return np.flatnonzero(np.minimum(later, earlier) > 2)

    places = differs(text_round)
    distance_to_next = np.diff(np.append(places, places[0] + len(text_round)))
    # inside the longest stretch of plain loop
    start = places[np.argmax(distance_to_next)] + 100
    text_round = np.roll(text_round, -start)
    places = differs(text_round)
    groups = np.split(places, np.flatnonzero(np.diff(places) > 100) + 1)
    return text_round, [(group[0], group[-1] + 1) for group in groups]


# ------------------------------------------------------------------ Step 4. Heights to characters

def make_pulse(moment, fading_pitch, width):
    """What one character looks like in the wave: a peak with ripples that reach its neighbors.
    All pitches up to about 140 Hz are whole. The highest ones fade out around `fading_pitch`, as
    they do whenever a sound program changes the speed of a recording. `moment` moves the peak.
    """
    size = 1000
    pitch = np.fft.rfftfreq(size, 1 / CHARACTERS_A_SECOND)
    along = np.clip((pitch - fading_pitch) / width + 0.5, 0, 1)   # 0 before the fading, 1 after it
    strength = np.cos(along * np.pi / 2) ** 2
    delay = np.exp(-2j * np.pi * pitch * moment / CHARACTERS_A_SECOND)
    pulse = np.fft.irfft(strength * delay, size)
    return np.roll(pulse, REACH)[:2 * REACH + 1]


def solve_loop(loop_heights, pulse):
    """The characters of the plain loop: undo the ripples. In a loop this is one division per
    pitch."""
    size = len(loop_heights)
    folded = np.zeros(size)
    np.add.at(folded, np.arange(-REACH, REACH + 1) % size, pulse)
    return np.fft.irfft(np.fft.rfft(loop_heights) / np.fft.rfft(folded), size)


def solve_interruption(text_round, place, loop_characters, turn_after, pulse):
    """The characters between two stretches of loop. The loop on both sides is known, so its
    ripples are subtracted. What is left is made by the unknown characters: one equation for each
    height.
    """
    first, end = place
    size = len(loop_characters)
    heard = np.arange(first - 25, end + 25)                      # the heights that are used
    around = np.arange(heard[0] - REACH, heard[-1] + REACH + 1)  # the characters that reach them
    before = loop_characters[around % size]
    after = loop_characters[(around + turn_after) % size]
    known = np.where(around < first, before, after)
    known[(around >= first) & (around < end)] = 0

    from_known = np.convolve(known, pulse, "valid")
    equations = np.array([[pulse[height - character + REACH] for character in range(first, end)]
                          for height in heard])
    left = text_round[heard % len(text_round)] - from_known
    return np.linalg.lstsq(equations, left, rcond=None)[0]


def distance_from_whole(numbers):
    """0 if all are whole numbers. Numbers without meaning give 0.25 on average."""
    return np.abs(numbers - np.round(numbers)).mean()


def read_text(text_round, loop, interruptions):
    """Try every moment and every fading, and sort them: the most nearly whole numbers come first.
    """
    # The longest interruption holds all the added words. Its loop goes on at another place
    # afterwards
    place = max(interruptions, key=lambda item: item[1] - item[0])
    before = place[0] // loop * loop - 20 * loop
    loop_heights = np.mean([text_round[before + turn * loop:][:loop]
                                for turn in range(18)], axis=0)
    # `turn_after` says how far the loop is turned when it goes on: the turn that fits best
    following = text_round[(np.arange(3 * loop) + place[1] + loop) % len(text_round)]
    turn_after = min(range(loop), key=lambda turn: np.abs(
        following - loop_heights[(np.arange(3 * loop) + place[1] + loop + turn) % loop]).sum())

    readings = []
    for moment in np.arange(-0.5, 0.5, 0.004):
        for fading_pitch in np.arange(141, 146, 0.5):
            for width in (4, 8):
                pulse = make_pulse(moment, fading_pitch, width)
                in_loop = solve_loop(loop_heights, pulse)
                added = solve_interruption(text_round, place, in_loop, turn_after, pulse)
                miss = distance_from_whole(np.concatenate([in_loop, added]))
                readings.append((miss, moment, in_loop, added, pulse))
    return sorted(readings, key=lambda reading: reading[0])


def as_text(numbers):
    return "".join(chr(n) if 32 <= n < 127 else "?" for n in np.round(numbers).astype(int))


def show_best(readings):
    """The best reading, and the best one that puts the characters at clearly another moment."""
    best = readings[0]
    second = next(r for r in readings if 0.05 < abs(r[1] - best[1]) < 0.95)
    for name, (miss, moment, in_loop, added, _) in (("best", best), ("next", second)):
        print(f"   {name}: {miss:.3f} from a whole number on average; "
              f"characters moved by {moment:+.3f}")
        print(f"         the loop          {as_text(in_loop)}")
        print(f"         the interruption  {as_text(added)}")
    return best


# ------------------------------------------------------------------ Step 5. The control

def displace_pitches(text_round, loop):
    """The control: the same pitches with the same loudness, each begun at a random moment. It
    repeats just as the original does, and has as much energy at every pitch. Only the order of
    the heights is lost.
    """
    size = len(text_round)
    chance = np.random.default_rng(1)
    pitches = np.fft.rfft(text_round)
    pitches[1:] *= np.exp(2j * np.pi * chance.random(len(pitches) - 1))
    return np.fft.irfft(pitches, size)


# ---------------------------------------------------------------- Step 6. The whole sound at once

def whole_text(loop_name="stabilitory...hold", testing="testing", results="no_results"):
    """The whole text as the wiki describes it: 147 times 96 turns of the loop and a "testing"."""
    parts = []
    for part in range(147):
        starts_after_results = part % 7 == 1
        dots = "" if part == 0 or starts_after_results else "..."
        parts.append(dots + loop_name + ("..." + loop_name) * 95 + "......" + testing)
        if part % 7 == 0:
            parts.append("..." + results)
    return np.array([ord(character) for character in "".join(parts)], float)


def compare_whole(heights, pulse, text):
    """Make the wave of a text, slide it along the start of the sound, and compare all of it."""
    made = np.convolve(text, pulse, "same")
    start = max(range(150, 260), key=lambda s: likeness(made[200:5000], heights[s + 200:s + 5000]))
    return start, likeness(made[200:-200], heights[start + 200:start + len(made) - 200])


# ------------------------------------------------------------------ All together

def main(video):
    wave = read_right_channel(video)
    heights = wave[::HEIGHTS_PER_CHARACTER]
    print(f"1. the right side of the sound: {len(heights)} heights, "
          f"{CHARACTERS_A_SECOND} a second")

    from_two_seconds = heights[2 * CHARACTERS_A_SECOND:]
    loop, length = find_repeats(from_two_seconds)
    text_round = from_two_seconds[:ROUNDS * length].reshape(ROUNDS, length).mean(axis=0)
    text_round, interruptions = find_interruptions(text_round, loop)
    print(f"3. in one round the loop of {loop} is interrupted {len(interruptions)} times "
          "(the longest one is read below), "
          "by a passage of",
          *[end - first for first, end in interruptions], "characters")

    print("4. the reading in which the numbers are most nearly whole")
    best = show_best(read_text(text_round, loop, interruptions))
    print("   the numbers of the best reading:")
    for numbers in (best[2], best[3]):
        print("     ", " ".join(f"{as_text([n])}={n:.1f}" for n in numbers))

    print("5. CONTROL: the same search in the same sound with its pitches displaced at random")
    show_best(read_text(displace_pitches(text_round, loop), loop, interruptions))

    print("6. the whole text of the wiki's page (given, not read), laid over the whole sound")
    pulse = best[4]
    text = whole_text()
    start, score = compare_whole(heights, pulse, text)
    print(f"   {len(text)} characters from {start / CHARACTERS_A_SECOND:.2f} s on: "
              f"likeness {score:.4f}")
    print("   CONTROLS, the same text with")
    for change, other in (
            ('"testing" left out', whole_text(testing="")),
            ('"gold" for "hold"', whole_text("stabilitory...gold")),
            ('"stabilitory" backward', whole_text("yrotilibats...hold"))):
        print(f"      {change}: {compare_whole(heights, pulse, other)[1]:.4f}")
    print("\nThe search is right if the best reading gives words and lies clearly nearer to whole "
          "numbers\nthan the next one and the control. Those two show how near a search comes "
          "by luck alone.\nPart 6 shows that one text fits the whole sound. It cannot tell words "
          "apart that differ in\none letter, as \"gold\" shows. Part 4 can.")


def download():
    if not os.path.exists(NAME):
        address = ADDRESS + urllib.parse.quote(NAME)
        print(f"downloading {address} (8 MB)", flush=True)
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
