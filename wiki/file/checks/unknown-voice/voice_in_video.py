"""Finds which letter or digit the usual voice says in a longer or poorer recording.
Written to be read.

    python3 voice_in_video.py n-brill "♐N_ BRILL-gqPFPw7g_QE.webm" videos.csv
    python3 voice_in_video.py 49999 "♐BRILL 49999-D9X9r2QYFlc.webm"
    python3 voice_in_video.py 37067 nTceMc5r1Jw.mkv

WHAT IT SHOWS.
n-brill  N* BRILL plays the first 5,000 videos of the series BRILL, five seconds each. The voice
         says the character of each video, in order. 18 of these videos are lost, and N* BRILL
         gives their characters.
49999    The long video BRILL 49999 says "0 4 9 9 9" at three places, under loud noise.
37067    A recording that somebody made of a lost video, BRILL 37067, says 8.

HOW. In the video 100453 a man reads A to Z and then 0 to 9 (one_recording.py shows that all clips
are cut from it). The program cuts out the 36 words. Each is slid along a stretch of the sound, and
their waves are compared at every place. The likeness (correlation) is 1 if they are the same and 0
if unrelated. Only pitches from 90 to 1,700 hertz are used, where the voice is strongest. The
character with the highest likeness is printed, with the one after it.

GIVEN. The order of the reading, and where to listen: every five seconds in N* BRILL, and in BRILL
49999 the times stated on its page (PLACES). For 37067 nothing but the file; its speed may differ a
little, because it is a copy made from a screen, so 25 speeds from 0.97 to 1.03 are tried.

CONTROLS. n-brill: the characters compared with the table one place further on. 49999: the same
search two seconds before the first character and after the last, and at 1,500 places taken by lot
from the whole video, without those near the three. 37067: the next best character.

EXPECTED. n-brill: 4,747 of 4,747 characters agree, and about 140 one place further on. Some videos
of BRILL say "A, B, C" and are counted by themselves, like the 116 places after them. There 97
agree, and 19 are heard as B or C, which still sound from the video before; the right character
is close behind, at 0.976 or more, and all others stay under 0.8. BRILL 3309, a lost video, lies
after such a video too: 2 reaches 0.998 and C 0.989.
49999: 0, 4, 9, 9, 9 at each place. The 4 has 0.85 or more. The 9 has 0.70 or more, but leads the
next character by a small margin, so the three nines are less certain than the 4. The 0 has only
0.22 at the third place. Of the places taken by lot 95% stay under 0.27, the highest reaches about
0.5, and about one in six reaches 0.22, so the 0 rests on the first two places. 37067: 8, at about
0.7, the next at about 0.5.

Needs Python 3, numpy, ffmpeg, and one_recording.py and video_steps.py in the same folder. The
reading (100453) is fetched by the program. videos.csv is the table of all videos on this wiki;
N* BRILL has 118 MB. The recording of 37067 is on YouTube under the address nTceMc5r1Jw.
"""
import csv
import sys

import numpy as np

from one_recording import CHARACTERS, READING, fetch, find_words, load_sound
from one_recording import RATE as READING_RATE
from video_steps import check_files, sound

RATE = 4000                                               # enough for pitches up to 1,700 hertz
LOWEST, HIGHEST = 90, 1700
HALF_A_WORD = 0.32                                        # seconds on either side of its middle
# Seconds at which the 4 begins, and how long after it the others and the controls begin
FOURS = (103.77, 632.51, 999.10)
PLACES = (("control", -3.4), ("0", -1.86), ("4", 0.0), ("9", 1.52), ("9", 3.07), ("9", 4.62),
          ("control", 6.17))


def voice_only(wave):
    pitches = np.fft.rfft(wave - wave.mean())
    hertz = np.fft.rfftfreq(len(wave), 1 / RATE)
    pitches[(hertz < LOWEST) | (hertz > HIGHEST)] = 0
    return np.fft.irfft(pitches, len(wave))


def cut_words(video):
    """The 36 words of the reading, by their character."""
    middles = find_words(load_sound(video)) / READING_RATE
    reading = voice_only(sound(video, RATE))
    half = int(HALF_A_WORD * RATE)
    return {character: reading[int(middle * RATE) - half:int(middle * RATE) + half]
            for character, middle in zip(CHARACTERS[:36], middles)}


class Listener:
    """Compares the 36 words with stretches of one length."""

    def __init__(self, words, length):
        self.size = 2 ** int(np.ceil(np.log2(length + RATE)))
        self.names = list(words)
        self.long = len(next(iter(words.values())))
        ready = [word - word.mean() for word in words.values()]
        self.words = np.conj(np.fft.rfft([w / np.linalg.norm(w) for w in ready], self.size))

    def hear(self, stretch):
        """The likeness of each word at its best place in the stretch."""
        stretch = voice_only(stretch)
        products = np.fft.irfft(np.fft.rfft(stretch, self.size) * self.words, self.size)
        places = len(stretch) - self.long + 1
        squares = np.r_[0, np.cumsum(stretch ** 2)]
        power = squares[self.long:] - squares[:-self.long]
        # A nearly silent place would give a high likeness by chance: a floor for its strength
        power = np.maximum(power, 0.02 * power.max() + 1e-12)
        return (np.abs(products[:, :places]) / np.sqrt(power)).max(axis=1)

    def best(self, scores):
        first, second = np.argsort(-scores)[:2]
        return (f"{self.names[first]} {scores[first]:.2f}, next {self.names[second]} "
                f"{scores[second]:.2f}")


def n_brill(words, video, table):
    with open(table, encoding="utf-8", newline="") as file:
        known = {int(row["number"]): row["char"] for row in csv.DictReader(file)
                 if row["series"] == "brill" and int(row["number"]) < 5000}
    wave = sound(video, RATE).astype(np.float32)
    step = 5 * RATE
    listener = Listener(words, step)
    heard, sure, every = {}, {}, {}
    for number in range(min(5000, len(wave) // step)):
        scores = listener.hear(wave[number * step:(number + 1) * step].astype(float))
        first, second = np.argsort(-scores)[:2]
        heard[number], sure[number] = listener.names[first], (scores[first], scores[second])
        every[number] = scores
    single = [n for n in known if len(known[n]) == 1 and n in heard]
    clear = [n for n in single if known.get(n - 1) != "ABC"]
    after = [n for n in single if known.get(n - 1) == "ABC"]
    three = [n for n in known if known[n] == "ABC" and n in heard]
    print(f"{len(heard):,} places of five seconds; {len(known):,} of these videos are held")
    print(f"   one character: {sum(heard[n] == known[n] for n in clear):,} of {len(clear):,} "
          "agree with the table")
    print(f"   videos that say A, B, C: {sum(heard[n] in 'ABC' for n in three)} of {len(three)} "
          "are heard as one of the three")
    print(f"   the place after such a video, where its C may still sound: "
          f"{sum(heard[n] == known[n] for n in after)} of {len(after)} agree")
    wrong = [n for n in after if heard[n] != known[n]]
    if wrong:
        right = [every[n][listener.names.index(known[n])] for n in wrong]
        others = [max(score for name, score in zip(listener.names, every[n])
                      if name not in "ABC" + known[n]) for n in wrong]
        print(f"      the other {len(wrong)} are heard as "
              f"{' or '.join(sorted({heard[n] for n in wrong}))}. The right character has "
              f"{min(right):.3f} or more there, and any that is not A, B or C {max(others):.2f} "
              "at most")
    moved = [n for n in single if n + 1 in heard]
    print(f"   CONTROL, one place further on: {sum(heard[n + 1] == known[n] for n in moved):,}")
    print("the videos that are not held, with the likeness of the best and the next character:")
    for number in sorted(set(heard) - set(known)):
        print(f"   {number}: {heard[number]}   {sure[number][0]:.2f}, {sure[number][1]:.2f}")


def long_49999(words, video):
    seconds = 1.1
    listener = Listener(words, int(seconds * RATE))
    sides = sound(video, RATE, 0), sound(video, RATE, 1)
    for four in FOURS:
        print(f"the 4 at {int(four // 60)}:{four % 60:05.2f}")
        for expected, after in PLACES:
            begin = four + after - 0.2
            left, right = (wave[int(begin * RATE):int((begin + seconds) * RATE)] for wave in sides)
            scores = np.array([listener.hear(wave) for wave in (left, right, left - right)])
            side = scores.max(axis=1).argmax()
            print(f"   {expected:>7}: {listener.best(scores[side])}   "
                  f"({('left', 'right', 'left minus right')[side]})")
    chance = np.random.default_rng(1)
    last = len(sides[0]) / RATE - 5
    places = [t for t in chance.uniform(5, last, 1500) if all(abs(t - 2 - f) > 6 for f in FOURS)]
    highest = []
    for begin in places:
        left, right = (wave[int(begin * RATE):int((begin + seconds) * RATE)] for wave in sides)
        highest.append(max(listener.hear(wave).max() for wave in (left, right, left - right)))
    highest = np.array(highest)
    print(f"CONTROL, {len(highest):,} places taken by lot, the best character at each:")
    print(f"   in the middle {np.median(highest):.2f}, 95% under {np.quantile(highest, .95):.2f}, "
          f"99% under {np.quantile(highest, .99):.2f}, highest {highest.max():.2f}; "
          f"{(highest >= 0.22).mean():.0%} reach 0.22")


def copy_37067(words, video):
    wave = sound(video, RATE)
    results = np.zeros(36)
    for speed in np.arange(0.97, 1.0301, 0.0025):
        changed = np.interp(np.arange(0, len(wave) - 1, speed), np.arange(len(wave)), wave)
        listener = Listener(words, len(changed))
        results = np.maximum(results, listener.hear(changed))
    order = np.argsort(-results)
    print("the recording of BRILL 37067, at the best speed of each character:")
    print("   " + ", ".join(f"{CHARACTERS[k]} {results[k]:.2f}" for k in order[:6]))


if __name__ == "__main__":
    arguments = sys.argv[1:]
    if not arguments or arguments[0] not in ("n-brill", "49999", "37067"):
        sys.exit(__doc__)
    check_files(arguments[1:], __doc__, 2 if arguments[0] == "n-brill" else 1)
    the_words = cut_words(fetch(*READING))
    {"n-brill": n_brill, "49999": long_49999, "37067": copy_37067}[arguments[0]](
        the_words, *arguments[1:])
