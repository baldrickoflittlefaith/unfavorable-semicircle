"""Shows that DELOCK and REDLOC play one certain record of 1922, and not only the same song.

    python3 same_record.py VIDEO RECORD OTHER        (half a minute)

VIDEO is DELOCK or REDLOC. RECORD is "Homesick" by Bailey's Lucky Seven, OTHER the same song by the
Hollywood Dance Orchestra, for control. Both are public, and not offered here. On each page below,
take the file under "VBR MP3" and save it under the name given. On December 26, 2026, both were
still there with these SHA-256 sums:
  Homesick-gbia0198919b.mp3   https://archive.org/details/78_homesick_baileys-lucky-seven-cliff-edwards-ukulele-ike-berlin_gbia0198919b
      ef79464e3fdf20ba67ce69b2435e8c52e336db5d5edfec7a2f27ef26031db90b   5,758,875 bytes
  Homesick-gbia0476536a.mp3   https://archive.org/details/78_homesick_hollywood-dance-orchestra-irving-berlin_gbia0476536a
      e1ddce490b538295c1566b9792e9814372da843d76729c77aa0aa211231efc0a   6,217,764 bytes

HOW. 1. Each sound becomes a drawing of yes and no: a point is set where a pitch is louder than its
neighbors in pitch and than its own average over four seconds. How loud does not count, because the
videos are overloaded. 2. The first 100 seconds of the video are laid on the record at every place,
with 213 lengths from 0.90 to 1.70 times and 35 pitches from 16 semitones lower to 1 higher. Where
most points meet, length, pitch and place are read, made finer, and then fixed. 3. The rest of the
video is cut into pieces of 10 seconds of the record, one every 5. Each is sought in the whole
record. If the video plays this record, the best place is the one that the fixed numbers foretell.
CONTROLS. The other band's record and the record backward get the same free search.

THE MARK, written before DELOCK or REDLOC was tried: at least half of the pieces lie within 0.2
seconds of the foretold place, and at most one in ten does so in either control. By luck a piece
would do so about once in 400 times.
EXPECTED. DELOCK 10 of 13 and REDLOC 12 of 21, controls 0. The mark is met. DELOCK's other three
pieces all fit best 104.7 seconds earlier in the record, and REDLOC's nine at various places.
TRIED FIRST on four made examples, other records lowered, overloaded and compressed: every piece
was on the line. In one of them another band's "Homesick" had 3 of 25, more than the mark allows.

Needs Python 3, numpy, ffmpeg and video_steps.py in the same folder.
"""
import sys
import numpy as np
from video_steps import check_files, sound

RATE, FINE = 8000, 0.02                            # samples a second; seconds from column to column
LOWEST, ROWS, STEPS = 330, 144, 4                  # hertz; rows of the record; rows to a semitone
DOWN, UP = 16 * STEPS, 1 * STEPS                   # how far the pitch may be moved, in rows
FIRST, PIECE, EVERY, NEAR = 100, 10, 5, 0.2        # seconds

def drawing(wave, window, below=0, above=0):
    """Rows: pitches, a quarter of a semitone apart. Columns: times. 1 where a pitch stands out."""
    wave = np.pad(wave, window // 2)
    starts = (np.arange(0, (len(wave) - window) / RATE, FINE) * RATE).astype(int)
    bins = LOWEST * 2 ** (np.arange(-below, ROWS + above) / STEPS / 12) * window / RATE
    low, share, hann = bins.astype(int), bins % 1, np.hanning(window)
    loud = [np.abs(np.fft.rfft(wave[start:start + window] * hann)) for start in starts]
    loud = np.log([column[low] * (1 - share) + column[low + 1] * share + 1e-4 for column in loud]).T
    sums = np.cumsum(np.pad(loud, ((0, 0), (101, 100)), mode="edge"), axis=1)
    points = loud > (sums[:, 200:] - sums[:, :-200])[:, :loud.shape[1]] / 200
    for move in (-3, -2, -1, 1, 2, 3):
        points &= loud >= np.roll(loud, move, axis=0)
    return (points | np.roll(points, 1, axis=0) | np.roll(points, -1, axis=0)).astype(np.float32)

def spectrum(points, size):
    return np.fft.rfft(points - points.mean(axis=1, keepdims=True), size, axis=1)

def meet(piece, record, size, places):
    """How many points meet at each place, in spreads: the usual variation over all places."""
    count = np.fft.irfft((np.conj(piece) * record).sum(axis=0), size)[:places]
    return (count - count.mean()) / count.std()

def stretch(videos, longer, step, start, seconds):
    """A part of the video, with its columns as far apart as those of the record."""
    video = videos[int(longer > 1.2)]              # a slower sound was looked at in longer windows
    columns = (np.arange(start, start + seconds, step) * longer / FINE).round().astype(int)
    return video[:, columns[columns < video.shape[1]]]

def fit(videos, record, lengths, pitches, step):
    """The length, pitch and place at which most points of the first 100 seconds meet."""
    record = record[:, ::round(step / FINE)]
    size, best = 2 ** int(np.ceil(np.log2(record.shape[1] + FIRST / 0.9 / step))), (-1,)
    whole = spectrum(record, size)
    for longer in lengths:
        rows = stretch(videos, longer, step, 0, FIRST / longer)
        places, rows = record.shape[1] - rows.shape[1], spectrum(rows, size)
        for pitch in pitches:
            score = meet(rows[DOWN + pitch:][:ROWS], whole, size, places)
            best = max(best, (score.max(), longer, pitch, score.argmax() * step))
    return best

def compare(name, videos, record, show=False):
    _, longer, pitch, _ = fit(videos, record, 0.9 * 1.003 ** np.arange(213), range(-DOWN, UP + 1, 2), 0.06)
    score, longer, pitch, place = fit(videos, record, longer * np.arange(0.996, 1.0041, 0.0005),
                                      range(max(pitch - 2, -DOWN), min(pitch + 2, UP) + 1), FINE)
    size, away = 2 ** 14, []
    whole, end = spectrum(record, size), videos[int(longer > 1.2)].shape[1] * FINE / longer
    for start in np.arange(FIRST / longer, end - PIECE, EVERY):
        part = stretch(videos, longer, FINE, start, PIECE)[DOWN + pitch:][:ROWS]
        found = meet(spectrum(part, size), whole, size, record.shape[1] - part.shape[1]).argmax() * FINE
        away.append(found - start - place)
        if show:
            print(f"   video {start * longer:5.1f} s   foretold {start + place:6.2f} s   "
                  f"best place {found:6.2f} s   away {away[-1]:+7.2f} s")
    print(f"{name}: {longer:.3f} times as long, {pitch / STEPS:+.2f} semitones, from {place:.2f} s "
          f"({score:.1f} spreads). {sum(np.abs(away) <= NEAR)} of {len(away)} pieces on the line")

if __name__ == "__main__":
    check_files(sys.argv[1:4], __doc__, least=3)
    wave = sound(sys.argv[1], RATE)
    videos = [drawing(wave, window, DOWN + 4, UP + 4)[4:-4] for window in (2048, 3072)]
    record, other = [drawing(sound(name, RATE), 2048) for name in sys.argv[2:4]]
    compare("THE RECORD", videos, record, show=True)
    compare("CONTROL, the other band", videos, other)
    compare("CONTROL, the record backward", videos, record[:, ::-1])
