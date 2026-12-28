"""Takes the sound of RATE apart: its first part is the sound of BROTHER 16, played slower, and its
two later parts share a phrase of 39 beats.

    python3 rate_sound.py RATE.webm "BROTHER 16.webm" "BROTHER 1.webm"

BROTHER 1 only serves as a control. The names of the files may differ. The program needs Python 3,
numpy and ffmpeg. It downloads nothing.

PART 1 takes 40 pieces of half a second from the first 195 seconds of RATE, plays them 1.132 times
faster and lays each, as a wave, on every place of BROTHER 16. The LIKENESS is 1 for identical
waves and about 0 for unrelated ones. A piece is found if it exceeds 0.5.
   CONTROLS: other speeds, the pieces backward, and BROTHER 1.

PART 2 is about the sound after 3:24. It consists of short recordings, played again at other
speeds and therefore at other pitches. One of them, heard alone at 3:40.5, carries both later
parts. The program lays it on every beat, at 12 semitones up and down, and writes down a note
where it fits at least 1.25 times as well as the same recording backward fits anywhere. The two
rows of notes, one for each part, are then laid on each other at every shift. Each note that both
have counts +1, each that only one has counts -1, and the best stretch is kept.
   GIVEN: the length of a beat, 1.00267 seconds in the second part and 0.8102 in the third, and
   the moment of one beat in each.
   CONTROL: in both parts the notes fall on beats 4, 4, 4 and 5 apart. This rhythm alone makes
   them alike. So notes are exchanged at random only between beats at the same place of the
   rhythm, 2,000 times in either part.

EXPECTED. Part 1: 36 of 40 pieces at 1.132, none in the controls. Part 2: a common phrase that
begins near 4:48 and 8:23 and lasts about 39 beats, with a sum above all 4,000 controls. That the
whole parts are one melody is not shown.
"""
import os
import subprocess
import sys

import numpy as np

SLOWER = 1.132
SEMITONES = range(-12, 13)
RHYTHM = 17                                    # beats after which 4 + 4 + 4 + 5 begins again
# name: seconds in RATE from and to, seconds of one beat, the moment of a beat
PARTS = {"second part": (206, 396, 1.00267, 220.49), "third part": (420, 545, 0.8102, 475.04)}
SAMPLE_AT, SAMPLE_LENGTH = 220.49, 0.90        # where the recording is heard alone


# ------------------------------------------------------------------ Sound

def load_sound(video, rate):
    """The heights of the wave: one row for the left and one for the right side."""
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", video, "-map", "0:a:0", "-ac", "2",
                          "-ar", str(rate), "-f", "f32le", "-"], stdout=subprocess.PIPE,
                         check=True).stdout
    return np.frombuffer(raw, "<f4").reshape(-1, 2).T.astype(float)


def keep_pitches(wave, rate, lowest, highest):
    pitches = np.fft.rfft(wave)
    height = np.fft.rfftfreq(len(wave), 1 / rate)
    pitches[(height < lowest) | (height > highest)] = 0
    return np.fft.irfft(pitches, len(wave))


def lay_on_every_place(piece, sound):
    """The likeness of the piece with the sound, for every place at which it can begin."""
    size = 1 << int(np.ceil(np.log2(len(sound) + len(piece))))
    products = np.fft.irfft(np.fft.rfft(sound, size) * np.conj(np.fft.rfft(piece, size)), size)
    places = len(sound) - len(piece) + 1
    energy = np.concatenate([[0], np.cumsum(sound ** 2)])
    loudness = energy[len(piece):] - energy[:places]
    floor = 1e-3 * loudness.max() + 1e-12      # near silence nothing is alike
    return products[:places] / np.sqrt(np.maximum(loudness, floor) * (piece @ piece + 1e-12))


# ------------------------------------------------------------------ Part 1: BROTHER 16

def left_side(video, faster=1.0):
    """The left side at 8,000 heights a second. Reading fewer heights a second and playing them at
    the old rate makes the sound faster and higher.
    """
    return keep_pitches(load_sound(video, round(8000 / faster))[0], 8000, 300, 3000)


def count_pieces(wave, faster, brother, backwards):
    """How many of 40 pieces of RATE are found, and their middle likeness."""
    values = []
    for second in np.linspace(5, 195, 40):
        first = round(second / faster * 8000)
        piece = wave[first:first + 4000]
        values.append(lay_on_every_place(piece[::-1] if backwards else piece, brother).max())
    return sum(value > 0.5 for value in values), np.median(values)


def compare_with_brother(rate_video, brother_16, other):
    print("1. HALF SECONDS OF RATE, 0:05 TO 3:15, IN BROTHER 16. Pieces found, middle likeness")
    right, wrong = left_side(brother_16), left_side(other)
    tests = [(f"RATE {SLOWER} times faster", right, SLOWER, False)]
    tests += [(f"CONTROL, {speed} times faster", right, speed, False)
              for speed in (1.0, 1.128, 1.136)]
    tests += [("CONTROL, backward", right, SLOWER, True),
              ("CONTROL, in the other video", wrong, SLOWER, False)]
    for name, brother, faster, backwards in tests:
        found, middle = count_pieces(left_side(rate_video, faster), faster, brother, backwards)
        print(f"   {name}: {found} of 40, {middle:.2f}", flush=True)


# ------------------------------------------------------------------ Part 2: the notes

RATE = 4000


def even_out(wave):
    """Makes all pitches from 60 to 1,500 Hz about equally loud, in blocks of 8 seconds that overlap
    by half. A steady buzz would otherwise drown the rest.
    """
    size, step, wide = 8 * RATE, 4 * RATE, 320                 # 320 places are 40 Hz
    padded, result = np.pad(wave, size), np.zeros(len(wave) + 2 * size)
    window = np.sin(np.pi * (np.arange(size) + 0.5) / size)
    height = np.fft.rfftfreq(size, 1 / RATE)
    for first in range(0, len(padded) - size + 1, step):
        pitches = np.fft.rfft(padded[first:first + size] * window)
        around = np.convolve(np.abs(pitches) ** 2, np.ones(wide) / wide, "same")
        pitches /= np.sqrt(around + 1e-4 * around.max() + 1e-12)
        pitches[(height < 60) | (height > 1500)] = 0
        result[first:first + size] += np.fft.irfft(pitches, size) * window
    return result[size:-size]


def play_faster(wave, factor):
    """The wave with its pitch and speed changed together."""
    length = round(len(wave) / factor)
    pitches = np.fft.rfft(wave)
    changed = np.zeros(length // 2 + 1, complex)
    shared = min(len(pitches), len(changed))
    changed[:shared] = pitches[:shared]
    return np.fft.irfft(changed, length)


def fit_on_beats(sample, sides, part):
    """For each beat of the part and each semitone the best likeness on either side."""
    begin, end, beat, moment = part
    beats = np.arange(int(np.ceil((begin - moment) / beat)), int((end - moment) / beat))
    table = np.zeros((len(beats), len(SEMITONES)))
    for column, semitone in enumerate(SEMITONES):
        for tuning in (-0.012, 0, 0.012):                      # the pitches are not quite exact
            note = play_faster(sample, 2 ** ((semitone + tuning) / 12))
            for side in sides:
                likeness = np.abs(lay_on_every_place(note, side))
                for line, k in enumerate(beats):
                    first = int((moment + (k - 0.06) * beat) * RATE)
                    near = likeness[first:first + int(0.12 * beat * RATE)]
                    table[line, column] = max(table[line, column], near.max(initial=0))
    return beats, table


def best_stretch(one, others):
    """`one` is a table of beats by semitones with True for a note, `others` is a list of such
    tables. Returns the highest sum for each, and for the last the stretch that has it:
    (difference of pitch, first beat, last beat, shift).
    """
    others = np.array(others)
    versions, length, tones = others.shape
    best, where = np.zeros(versions), None
    for pitch in range(-6, 7):
        moved = np.zeros_like(others)
        moved[:, :, max(0, pitch):tones + min(0, pitch)] = (
            others[:, :, max(0, -pitch):tones + min(0, -pitch)])
        for shift in range(10 - length, len(one) - 10):
            begin, end = max(0, shift), min(len(one), length + shift)
            mine, theirs = one[None, begin:end], moved[:, begin - shift:end - shift]
            points = (mine & theirs).sum(axis=2) - (mine ^ theirs).sum(axis=2)
            total = np.zeros((versions, end - begin + 1), int)
            np.cumsum(points, axis=1, out=total[:, 1:])
            gain = total - np.minimum.accumulate(total, axis=1)
            values = gain.max(axis=1)
            if values[-1] > best[-1]:
                stop = int(gain[-1].argmax())
                start = stop - int(np.argmin(total[-1, stop::-1]))
                where = (pitch, begin + start, begin + stop - 1, shift)
            best = np.maximum(best, values)
    return best, where


def mixed_inside_rhythm(notes, random):
    """Exchanges beats only with beats a whole number of rhythms away."""
    result = notes.copy()
    for place in range(RHYTHM):
        result[place::RHYTHM] = random.permutation(notes[place::RHYTHM])
    return result


def as_text(notes):
    """A beat without a note is a point; two notes on one beat are joined by a stroke."""
    return " ".join("/".join(str(SEMITONES[k]) for k in np.flatnonzero(beat)) or "."
                    for beat in notes)


def clock(second):
    return f"{int(second // 60)}:{second % 60:04.1f}"


def find_notes(rate_video):
    """{name of the part: (numbers of its beats, table of its notes)}"""
    sides = [even_out(side) for side in load_sound(rate_video, RATE)]
    first = round(SAMPLE_AT * RATE)
    pieces = [side[first:first + round(SAMPLE_LENGTH * RATE)] for side in sides]
    sample = max(pieces, key=lambda piece: piece @ piece)
    rows = {}
    for name, part in PARTS.items():
        beats, table = fit_on_beats(sample, sides, part)
        backwards = fit_on_beats(sample[::-1], sides, part)[1].max()
        notes = table >= 1.25 * backwards
        rows[name] = beats, notes
        print(f"   {name}: {notes.any(axis=1).sum()} of {len(beats)} beats have a note, likeness "
              f"{table[notes].min():.2f} to {table[notes].max():.2f}. CONTROL, backward: "
              f"{backwards:.2f} at most", flush=True)
    return rows


def compare_the_parts(rate_video):
    print("\n2. ONE RECORDING ON THE BEATS OF THE LATER PARTS")
    rows = find_notes(rate_video)
    (beats_2, second), (beats_3, third) = rows["second part"], rows["third part"]
    sums, (pitch, start, stop, shift) = best_stretch(second, [third])
    best = int(sums[0])
    from_2 = PARTS["second part"][3] + beats_2[start] * PARTS["second part"][2]
    from_3 = PARTS["third part"][3] + beats_3[start - shift] * PARTS["third part"][2]
    print(f"   best common stretch: {stop - start + 1} beats, sum {best}, {pitch} semitones apart, "
          f"from {clock(from_2)} and from {clock(from_3)}")
    print("      semitones from the recording at 3:40.5; a point is a beat without a note")
    print("      second part:", as_text(second[start:stop + 1]))
    print("      third part: ", as_text(third[start - shift:stop - shift + 1]))
    random = np.random.default_rng(1)
    for name, one, other in (("third", second, third), ("second", third, second)):
        sums, _ = best_stretch(one, [mixed_inside_rhythm(other, random) for _ in range(2000)])
        print(f"   CONTROL, notes of the {name} part exchanged inside the rhythm, 2,000 times: "
              f"{np.median(sums):.0f} typically, {sums.max():.0f} at most, "
              f"{(sums >= best).sum()} reach {best}", flush=True)


def main(rate_video, brother_16, other):
    compare_with_brother(rate_video, brother_16, other)
    compare_the_parts(rate_video)


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit(print(__doc__))
    for name in sys.argv[1:]:
        if not os.path.isfile(name):
            sys.exit(f"There is no file {name!r}. Without arguments the program prints help.")
    main(*sys.argv[1:])
