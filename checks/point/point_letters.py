"""Shows that the community's transcript of POINT names the right character for the saved clips.
Written to be read.

    python3 point_letters.py FOLDER point.txt

FOLDER holds the clips of POINT: 3,250, and three second copies marked (1), which are passed over.
Their names are the times at which they were posted and not numbers, so nobody can look up a clip's
place in the transcript.

HOW. 1. Each clip is slid along the known recording of the voice, as in one_recording.py, whose
functions are used. The place where it fits names the character. The transcript plays no part in this.
2. The clips, in the order of their posting, are laid on the transcript so that as many as possible
agree. The order is kept, and places of the transcript may stay empty, as clips are missing.
CONTROL. The same with the clips in backward order, and with the characters of the transcript in
random order. Such a free fit makes many clips agree by chance, and the control shows how many.

EXPECTED. All 3,250 clips agree with the transcript. Each fits its place in the recording at 0.976 or
more, and any other at 0.884 at most. In the two controls 960 and 950 agree.
Needs Python 3, numpy and ffmpeg, one_recording.py in the same folder, and the video 100453, which
one_recording.py fetches if it is not there.
"""
import os
import re
import sys

import numpy as np

import one_recording as voice

voice.RATE = 4000                           # heights a second: enough for this voice, and faster


def most_agreeing(heard, transcript):
    """The place of each clip in the transcript, in rising order, with the most agreements."""
    best = np.zeros(len(transcript) + 1, int)          # best[j]: using the first j places only
    taken = []
    for character in heard:
        here = np.full(len(best), -10 ** 6)
        here[1:] = best[:-1] + (transcript == character)
        best = np.maximum.accumulate(here)
        taken.append(here >= best)
    places, j = [], len(transcript)
    for row in taken[::-1]:
        while not row[j]:
            j -= 1
        j -= 1
        places.append(j)
    return np.array(places[::-1])


def main(folder, table):
    reading = voice.load_sound(voice.fetch(*voice.READING))
    words = voice.find_words(reading)
    names = sorted(name for name in os.listdir(folder) if re.fullmatch(r"\d{12}\.mp4", name))
    heard, best, others = [], [], []
    for name in names:
        character, _, _, likeness, elsewhere = voice.locate(
            voice.load_sound(os.path.join(folder, name)), reading, words)
        heard.append(character)
        best.append(likeness)
        others.append(elsewhere)
    with open(table, encoding="utf-8") as file:
        transcript = np.array(list("".join(file.read().split()).upper()))
    print(f"{len(names):,} clips; each fits its place in the recording at {min(best):.3f} or more, "
          f"and any other at {max(others):.3f} at most")
    heard = np.array(heard)
    places = most_agreeing(heard, transcript)
    wrong = np.flatnonzero(transcript[places] != heard)
    blank = [k for k in wrong if transcript[places[k]] == "-"]
    print(f"agree with the transcript: {len(heard) - len(wrong):,} of {len(heard):,}; "
          f"{len(blank)} fill a blank, {len(wrong) - len(blank)} differ")
    for k in wrong[:10]:
        print(f"   {names[k]}: heard {heard[k]}, listed {transcript[places[k]]}")
    mixed = np.random.default_rng(0).permutation(transcript)
    for name, one, other in (("clips backward", heard[::-1], transcript),
                             ("transcript in random order", heard, mixed)):
        agree = np.sum(other[most_agreeing(one, other)] == one)
        print(f"   CONTROL, {name}: {agree:,} agree")


if __name__ == "__main__":
    if len(sys.argv) != 3 or not os.path.isdir(sys.argv[1]) or not os.path.isfile(sys.argv[2]):
        sys.exit(__doc__)
    main(*sys.argv[1:])
