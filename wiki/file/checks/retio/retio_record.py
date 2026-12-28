"""Shows that RETIO plays a record of 1922 at its own speed and pitch, that a weaker copy of it lies
0.80 as high beneath it, and that other notes fall from 1:38 to the end. Written to be read.

    python3 retio_record.py RETIO-80pIrtSdFsU.webm RETIO-record.m4a

RETIO-record.m4a is the sound of the public video https://www.youtube.com/watch?v=Zx_GpFDoYp4,
"Away Down East in Maine" by Miss Patricola, 1922, which KomischerKauz named in 2017. It is not
offered here. Any program that saves the sound of a public video will do; the format does not
matter, but the sound must be whole.

STEP 1, the record. Pieces of one second of RETIO, one every half second, are laid on the whole
record as waves, between 150 and 650 hertz. If RETIO plays the record at its own speed, most pieces
fit best at one constant distance. Expected: about 300 of 399, at 0.04 to 0.09 seconds; formats of
sound differ in the silence that they put before the beginning. CONTROL: the record played backward.

STEP 2, the lowered copy. Both sounds become pictures of pitch and time: 48 steps of pitch to an
octave, 50 columns a second, with everything steady taken off. The record's picture is moved by
every step of pitch, down two octaves and up one, and by up to 0.4 seconds in time. The likeness is
given in spreads: the usual variation of the same sums at times that are wrong by 2 to 12 seconds.
Expected: the highest value at the record's own pitch and another peak at 0.79 to 0.81 of it.
Peaks an octave lower or higher, or at a third of the pitch, are the overtones of the same notes.
CONTROL 1: the record made far too loud by this program, as RETIO was. If overloading made the
copy, it would appear here too. CONTROL 2: the record backward.

STEP 3, the falling notes. In stretches of 20 seconds the picture of RETIO is compared with
itself one to eight seconds later, moved by a steady fall or rise of up to 0.6 semitones a second.
Notes that fall together agree best with themselves at the speed of their fall. The record's own
notes, which are level, are weakened by taking off the mean of every pitch. Expected: in all nine
stretches from 1:40 on a fall, which grows from 0.20 to 0.26 semitones a second and makes about 24
semitones, or two octaves, in 104 seconds. CONTROLS: RETIO before 1:40, where the program cannot
tell, and the record alone, where the speeds are without order and the likeness is 0.06 at most.

NOT SHOWN. That the fall begins at 0:32 or before, how the copy was made, and where the falling
notes come from.

Needs Python 3, numpy, ffmpeg and video_steps.py in the same folder.
"""
import sys

import numpy as np

from video_steps import check_files, sound

RATE = 4000
SHORT, LONG = 1024, 2048                           # heights in one column of a picture
STEP = 80                                          # heights from one column to the next
OCTAVE = 48                                        # steps of pitch
COLUMNS = RATE // STEP                             # a second
ROWS = 132                                         # steps of pitch that are compared


def only(heights, low, high):
    """The sound with nothing but the pitches from low to high hertz."""
    parts = np.fft.rfft(heights)
    hertz = np.fft.rfftfreq(len(heights), 1 / RATE)
    parts[(hertz < low) | (hertz > high)] = 0
    return np.fft.irfft(parts, len(heights))


# ------------------------------------------------------------------ Step 1

def distances(video, record):
    """For each second of the video: how much later it stands there than in the record."""
    size = 2 ** int(np.ceil(np.log2(len(record) + RATE)))
    whole = np.fft.rfft(record, size)
    energy = np.r_[0, np.cumsum(record ** 2)]
    energy = energy[RATE:] - energy[:-RATE]
    found = []
    for start in range(RATE, len(video) - 3 * RATE, RATE // 2):
        piece = video[start:start + RATE]
        fits = np.fft.irfft(whole * np.conj(np.fft.rfft(piece, size)), size)[:len(energy)]
        fits = np.abs(fits) / np.sqrt(energy + 1e-3 * energy.max())
        found.append(start - int(fits.argmax()))
    return np.array(found) / RATE


def on_one_line(found):
    counts = [(np.abs(found - d) <= 0.001).sum() for d in found]
    best = int(np.argmax(counts))
    return counts[best], found[best]


# ------------------------------------------------------------------ Step 2

def loudness(heights, low, rows_wanted, width):
    """Logarithm of the loudness of each pitch, from low hertz up, in each fiftieth of a second."""
    starts = np.arange(0, len(heights) - width, STEP)
    places = low * 2 ** (np.arange(rows_wanted) / OCTAVE) * 4 * width / RATE
    whole, part = places.astype(int), places % 1
    rows = []
    for some in np.array_split(starts, 50):
        pieces = heights[some[:, None] + np.arange(width)] * np.hanning(width)
        size = np.abs(np.fft.rfft(pieces, 4 * width))
        rows.append(np.log(size[:, whole] * (1 - part) + size[:, whole + 1] * part + 1e-2))
    return np.concatenate(rows).T


def picture(heights, low, rows_wanted):
    """The same without long notes and without the usual loudness of the pitches around, so that
    only what changes is left."""
    rows = loudness(heights, low, rows_wanted, SHORT)
    rows = rows - smooth(rows, 2 * COLUMNS + 1)
    rows = rows - smooth(rows.T, OCTAVE + 1).T
    return rows / rows.std()


def smooth(rows, width):
    """The mean over `width` neighbors along the second direction."""
    half = width // 2
    sums = np.cumsum(np.pad(rows, ((0, 0), (half + 1, half)), mode="edge"), axis=1)
    return (sums[:, width:] - sums[:, :-width]) / width


def copies(video, record):
    """For each step of pitch the best score within 0.4 seconds, and its delay in seconds."""
    ours = picture(video, 100, ROWS)                           # 100 to 670 hertz
    theirs = picture(record, 50, ROWS + 2 * OCTAVE)            # 50 to 1,350 hertz
    width = min(ours.shape[1], theirs.shape[1])
    size = 2 ** int(np.ceil(np.log2(2 * width)))
    a = np.fft.rfft(ours[:, :width], size)
    b = np.conj(np.fft.rfft(theirs[:, :width], size))
    result = []
    for lowered in range(-OCTAVE, OCTAVE + 1):
        first = OCTAVE + lowered                   # the row of the record for our lowest row
        sums = np.fft.irfft((a * b[first:first + ROWS]).sum(axis=0), size)
        far = np.r_[sums[2 * COLUMNS:12 * COLUMNS], sums[-12 * COLUMNS:-2 * COLUMNS]]
        near = np.r_[sums[-5:], sums[:21]]
        result.append(((near.max() - far.mean()) / far.std(), (int(near.argmax()) - 5) / COLUMNS))
    return np.array(result)


def tell_copies(name, result):
    print(f"   {name}:")
    order, shown = np.argsort(-result[:, 0]), []
    for k in order:
        if all(abs(k - other) > OCTAVE / 16 for other in shown):
            shown.append(k)
        if len(shown) == 4:
            break
    for k in shown:
        lowered = k - OCTAVE
        print(f"      at {2 ** (-lowered / OCTAVE):.3f} of the pitch: {result[k, 0]:5.1f} spreads, "
              f"{result[k, 1]:+.2f} s")
    here = result[OCTAVE + 14:OCTAVE + 18]         # 0.82 to 0.78
    print(f"      best from 0.78 to 0.82: {here[:, 0].max():.1f}")


# ------------------------------------------------------------------ Step 3

def falls(heights):
    """For stretches of 20 seconds: the steady movement that makes later moments most alike to
    earlier ones, in semitones a second (minus: falling), and the likeness there."""
    rows = loudness(heights, 100, ROWS, LONG)
    rows = np.clip(rows - smooth(rows.T, OCTAVE // 2 + 1).T, 0, None)
    speeds = np.arange(-0.6, 0.601, 0.02)
    found = []
    for start in range(0, rows.shape[1] - 28 * COLUMNS, 10 * COLUMNS):
        part = rows[:, start:start + 28 * COLUMNS]
        part = part - part.mean(axis=1, keepdims=True)
        first = part[:, :20 * COLUMNS]
        scores = []
        for speed in speeds:
            total = 0.0
            for later in range(1, 9):
                moved = int(round(speed * later * OCTAVE / 12))
                second = part[:, later * COLUMNS:(later + 20) * COLUMNS]
                low, high = max(0, -moved), ROWS - max(0, moved)
                total += np.corrcoef(first[low:high].ravel(),
                                     second[low + moved:high + moved].ravel())[0, 1]
            scores.append(total / 8)
        best = int(np.argmax(scores))
        found.append((start / COLUMNS + 10, speeds[best], scores[best]))
    return found


def main(video_name, record_name):
    video, record = sound(video_name, RATE), sound(record_name, RATE)
    ours, theirs = only(video, 150, 650), only(record, 150, 650)
    print("1. Seconds of RETIO that lie at one distance (within 0.001 s) from their place in the "
          "record:")
    found = distances(ours, theirs)
    count, distance = on_one_line(found)
    print(f"   {count} of {len(found)}, at {distance:.4f} s")
    count, _ = on_one_line(distances(ours, theirs[::-1]))
    print(f"   CONTROL, the record backward: {count}")
    later = int(round(distance * RATE))
    laid = np.r_[np.zeros(later), record]
    print("2. The record in RETIO at other pitches, highest scores:")
    tell_copies("RETIO", copies(video, laid))
    band = only(laid, 100, 700)
    tell_copies("CONTROL 1, the record alone, made 12 times too loud and cut off",
                copies(np.clip(12 * band / np.abs(band).max(), -1, 1), laid))
    tell_copies("CONTROL 2, the record backward", copies(video, laid[::-1]))
    print("3. Best steady movement in 20 seconds, semitones a second (likeness):")
    for name, heights in (("RETIO", video), ("CONTROL, the record", record)):
        print(f"   {name}: " + ", ".join(f"{int(t) // 60}:{int(t) % 60:02} {speed:+.2f} ({score:.2f})"
                                         for t, speed, score in falls(only(heights, 100, 700))))


if __name__ == "__main__":
    check_files(sys.argv[1:3], __doc__, 2)
    main(*sys.argv[1:3])
