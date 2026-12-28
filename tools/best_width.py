#!/usr/bin/env python3
"""Finds the row length at which a list of colors becomes a picture.

In a composite each frame of a video is one pixel. Laid in rows of the right length, the pixels form a picture. This
program finds that length from the colors alone, to a small fraction of a frame, says how sure it is, and says so when
there is no such length. It needs Python 3, numpy and, for picture files, Pillow.

    best_width.py viewer/composites/one-offs/lock.rgb
    best_width.py $(ls viewer/composites/brine/*.rgb | sort -V)            several videos, joined in the order given
    best_width.py --new 25 viewer/composites/one-offs/port.rgb    25 of every 30 frames are new: leave out the repeats
    best_width.py --near 540 $(ls viewer/composites/brine/*.rgb | sort -V)        only straighten: look within one pixel of 540
    best_width.py picture.png                              a picture is read as one list, row after row

A .rgb file holds three bytes, red, green and blue, for each frame (viewer/composites.py makes them).

HOW IT WORKS. In a picture a pixel resembles the one above it. If a row has w pixels, the list therefore resembles itself
w places later, 2w places later, 3w places later, and so on.
 1. Whatever a pixel shares with its neighbors in the list is removed first (even_out). Slow changes of brightness make
    every distance look alike, and would favor any width.
 2. The likeness of the list with itself is calculated at every distance (likeness_at_every_distance).
 3. A width is judged by the likeness at 1, 2, 3 ... up to 512 rows, not at one row only (score). An error of a tenth of
    a pixel is invisible between neighboring rows, and is four pixels after 40 rows. Distances of 1, 2 to 3, 4 to 7,
    8 to 15 ... rows count alike, so that neither near nor far rows decide alone.
 4. The score is given in units of what other distances reach by accident. In scrambled lists the best of all widths
    scores about 4; see LIMIT.
 5. Twice the true width also scores well; shortest_row deals with this. The last digits are then found from the colors
    and the edges together (settle).
 6. Each half of the list is judged alone, and so are copies in which the order is scrambled (judge). Where colors are
    held for a regular number of frames, the copies keep that rhythm, and the score must be twice theirs.
 7. When several videos are joined, the program also measures whether each begins late or early (slip_at_joins).

WHAT IT CANNOT DO. Lines that slant the same way over most of a picture are upright at a neighboring width, and may win:
in BROTHER, 512 pixels wide, lines at 45 degrees make 511 the best, and the answer is still called clear. Rows also line
up in lists that are no picture, such as the corners of a 3D shape. Pictures of fewer than about 40 rows of 40 pixels may
be missed, and so may those of which many single pixels were lost at unknown places.

The composite maker on this site (viewer/web/index.html) does the same in the browser. If one is changed, change the other:
analysis/best-width/agree.mjs checks that both give the same answers.
"""
import argparse
import sys
import numpy as np

SHORTEST, LONGEST = 12, 4000   # widths that are tried, in pixels
FEWEST_ROWS = 5                # a width needs at least this many rows in the list
THREAD = 40                    # a picture more than this many times taller than wide is not looked for
MOST_ROWS_APART = 512          # rows further apart than this are not compared
REACH = 0.5                    # nor pixels further apart than this share of the list: too few pairs are left
NEIGHBOURS = 16                # what a pixel shares with about this many before it is removed
RHYTHM = 30                    # frames after which a pattern of repeated frames comes round
MOST_SLIP = 5                  # a larger slip at the joins is reported, but the joined width is not changed for it
LIMIT = 6.0                    # a lower score is no width
CLEAR = 10.0                   # from this score on, and if both halves show it too, a width is called clear
CONTROL_FRAMES, CONTROLS = 131072, 5   # length and number of the scrambled copies


# ---- Reading ----

def read_colours(path):
    """The colors of one video, one row of three numbers per frame."""
    if path.lower().endswith((".png", ".jpg", ".jpeg")):
        from PIL import Image
        return np.asarray(Image.open(path).convert("RGB")).reshape(-1, 3).astype(float)
    return np.fromfile(path, np.uint8).reshape(-1, 3).astype(float)


def leave_out_repeats(colours, new_in_30):
    """Leaves out the frames that repeat the one before, where new_in_30 of every 30 frames are new.

    The places of the repeats follow from the rhythm. Only its starting point is unknown: of 60, the one is taken at
    which the frames left out change color least often.
    """
    changed = np.r_[False, np.abs(np.diff(colours, axis=0)).max(1) > 1]
    place = np.arange(len(colours))
    fewest = None
    for start in range(60):
        shown = np.floor(place * new_in_30 / 30 + start / 60 + 1e-9)
        repeat = np.r_[False, np.diff(shown) == 0]
        if fewest is None or changed[repeat].sum() < changed[fewest].sum():
            fewest = repeat
    return colours[~fewest]


# ---- Steps 1 and 2: the likeness at every distance ----

def even_out(power, padded, frames):
    """Divides the strength of every rhythm in the list by the usual strength of the rhythms next to it.

    A list can be written as a sum of rhythms, slow and fast. Slow changes of brightness are strong slow rhythms, and
    noise makes all fast ones alike. Neither says anything about rows. Rows are a rhythm that stands out from those
    beside it, and this is what remains. The rhythms of regularly repeated frames, which come around every 30 frames,
    are left out altogether.
    """
    count, per_frame = len(power), padded / RHYTHM
    use = np.ones(count)
    use[:4] = 0
    margin = 3 * padded // frames
    for i in range(1, RHYTHM // 2 + 1):
        middle = int(i * per_frame + 0.5)
        use[max(0, middle - margin):middle + margin + 1] = 0
    power = power * use
    place = np.arange(count)
    half = np.minimum(np.maximum(place // 2, 2), padded // NEIGHBOURS // 2)   # narrower where rhythms are slow
    low, high = np.maximum(place - half, 0), np.minimum(place + half + 1, count)
    total, used = np.r_[0, np.cumsum(power)], np.r_[0, np.cumsum(use)]
    usual = (total[high] - total[low]) / np.maximum(used[high] - used[low], 1)
    floor = power.max() * 1e-9
    return np.where(usual > floor, power / np.maximum(usual, floor + 1e-300), 0)


def likeness_at_every_distance(channels):
    """Likeness of the evened list with itself, 1 at distance 0, for every distance; all channels together."""
    frames = len(channels)
    padded = 2 ** int(np.ceil(np.log2(2 * frames)))
    power = 0
    for channel in channels.T:
        power = power + even_out(np.abs(np.fft.rfft(channel - channel.mean(), padded)) ** 2, padded, frames)
    likeness = np.fft.irfft(power, padded)[:frames]
    return likeness / likeness[0] if likeness[0] > 0 else likeness


def shortest(frames):
    return max(SHORTEST, int(np.ceil(np.sqrt(frames / THREAD))))


def usual_likeness(likeness, longest):
    """How far from 0 the likeness lies at an ordinary distance: the unit in which scores are given."""
    return 1.4826 * float(np.median(np.abs(likeness[shortest(len(likeness)):longest]))) + 1e-12


def measure(colours):
    """Two curves of likeness, each divided by its unit: of the colors, and of the edges.

    The edges are the amounts by which the color changes from each frame to the next. They decide less often than the
    colors which width is right, but upright lines and borders give its last digits (settle).
    """
    longest = max(2 * shortest(len(colours)), min(LONGEST, len(colours) // FEWEST_ROWS))
    edges = np.r_[0, np.log1p(np.abs(np.diff(colours, axis=0)).sum(1))][:, None]
    curves = [likeness_at_every_distance(channels) for channels in (colours, edges)]
    return [curve / usual_likeness(curve, longest) for curve in curves]


# ---- Step 3: the score of a width ----

def rows_apart(frames, width):
    return max(1, min(MOST_ROWS_APART, int(REACH * frames / width)))


def score(likeness, widths, most=None, not_multiple_of=0):
    """Score of each width: the likeness 1, 2, 3 ... rows apart, in groups of 1, 2, 4, 8 ... that count alike.

    not_multiple_of leaves out rows that are a multiple of this number apart.
    """
    widths = np.asarray(widths, float)
    most = most or rows_apart(len(likeness), widths.max())
    total, groups, first = np.zeros(len(widths)), 0, 1
    while first <= most:
        members = [k for k in range(first, min(2 * first, most + 1)) if not (not_multiple_of and k % not_multiple_of == 0)]
        if members:
            group = np.zeros(len(widths))
            for k in members:
                distance = widths * k
                whole = np.minimum(distance.astype(int), len(likeness) - 2)
                part = distance - whole                      # a broken distance lies between two whole ones
                group += likeness[whole] * (1 - part) + likeness[whole + 1] * part
            total += group / np.sqrt(len(members))
            groups += 1
        first *= 2
    return total / np.sqrt(max(1, groups))


def one_row(likeness, width):
    """The old measure: likeness of neighboring rows only."""
    return float(score(likeness, [width], most=1)[0])


# ---- Finding the best widths ----

def tops(widths, scores, how_many, apart):
    """The highest scores, each at least `apart` from every higher one."""
    chosen = []
    for i in np.argsort(-scores, kind="stable"):
        if all(abs(widths[i] - widths[j]) > apart for j in chosen):
            chosen.append(i)
            if len(chosen) == how_many:
                break
    return [float(widths[i]) for i in chosen]


def exact(likeness, width):
    """The best width within 1/16 of a pixel, in steps that move the last row by an eighth of a pixel or less."""
    parts = 2 ** int(np.ceil(np.log2(8 * rows_apart(len(likeness), width))))
    middle, reach = int(np.floor(width * parts + 0.5)), parts // 16
    widths = np.arange(middle - reach, middle + reach + 1) / parts
    scores = score(likeness, widths, rows_apart(len(likeness), width))
    best = int(np.argmax(scores))
    return float(widths[best]), float(scores[best])


def look_near(likeness, middle, reach, how_many, apart=0.4):
    """The best widths near one width: first in steps of 1/128 by up to 32 rows, then exactly by all."""
    low, high = max(shortest(len(likeness)), middle - reach), middle + reach
    widths = np.arange(int(np.ceil(low * 128)), int(high * 128) + 1) / 128
    if not len(widths):
        return []
    scores = score(likeness, widths, min(32, rows_apart(len(likeness), high)))
    return [exact(likeness, w) for w in tops(widths, scores, how_many, apart)]


def candidates(likeness, longest):
    """The best widths of all, highest score first, as pairs (width, score)."""
    least = shortest(len(likeness))
    widths = np.arange(least * 8, longest * 8) / 8
    seven = np.zeros(len(widths))   # the score by up to seven rows, or fewer for widths of which the list holds fewer
    for k, weight in ((1, 1), (2, .5 ** .5), (3, .5 ** .5), (4, .5), (5, .5), (6, .5), (7, .5)):
        distance = widths * k
        inside = distance < REACH * len(likeness)
        whole = np.minimum(distance.astype(int), len(likeness) - 2)
        part = distance - whole
        seven += np.where(inside, (likeness[whole] * (1 - part) + likeness[whole + 1] * part) * weight, 0)
    middles = tops(widths, seven, 8, 4)
    for width in list(middles):     # the true row may be a half, a third ... of a width that stands out
        middles += [width / q for q in (2, 3, 4, 5) if width / q >= least]
    found = []
    for i, middle in enumerate(middles):
        if any(abs(middle - other) < 1.5 for other in middles[:i]):
            continue
        for width, points in look_near(likeness, middle, 2.5, 4):
            if all(abs(width - other) > 0.3 for other, _ in found):
                found.append((width, points))
    return sorted(found, key=lambda pair: -pair[1])


# ---- Step 5: multiples, and the last digits ----

def shortest_row(likeness, found):
    """If the best width is really two, three or more rows, returns the row.

    At half the true width only every second comparison is of pixels one above the other. So the other comparisons alone,
    at 1, 3, 5 ... half rows, are scored. If they too stand out, the half is a row by itself, and is examined in turn.
    """
    width, points = found[0]
    for q in (2, 3, 5):
        if width / q < shortest(len(likeness)):
            continue
        near = look_near(likeness, width / q, 0.6, 1)
        if near:
            part, part_points = near[0]
            alone = float(score(likeness, [part], rows_apart(len(likeness), part), not_multiple_of=q)[0])
            if alone >= max(LIMIT, 0.2 * points):
                return shortest_row(likeness, [(part, part_points)])
    return found[0]


def settle(curves, width, reach=0.4):
    """The last digits: the best width within `reach` pixels by colors and edges together.

    A picture that lost no pixels has a whole number of them in a row. If a whole number lies within a tenth of a pixel
    and scores at least 95% as well, it is taken.
    """
    both = (curves[0] + curves[1]) / np.sqrt(2)
    found, points = max(look_near(both, width, reach, 5, 0.06), key=lambda pair: pair[1])
    whole = float(np.floor(found + 0.5))
    if abs(whole - found) <= 0.1 and abs(whole - width) <= reach and score(both, [whole], rows_apart(len(both), found))[0] >= 0.95 * points:
        found = whole
    return found, float(score(curves[0], [found])[0])


def best_widths(colours, near=None):
    """All of the above for one list. Returns (best, all that were found, likeness); best is (width, score) or None."""
    frames = len(colours)
    longest = min(LONGEST, frames // FEWEST_ROWS)
    if longest < 2 * shortest(frames) or not (colours != colours[0]).any():
        return None, [], None
    curves = measure(colours)
    likeness = curves[0]
    if near:
        found = sorted(look_near(likeness, near, 1, 4), key=lambda pair: -pair[1])
        return settle(curves, found[0][0]), found, likeness
    found = candidates(likeness, longest)
    if not found:
        return None, [], likeness
    return settle(curves, shortest_row(likeness, found)[0]), found, likeness


# ---- Step 6: how sure is it? ----

def random_numbers(count, seed):
    """Numbers without order that come out the same in Python and in the browser (a mixing of the bits of 1, 2, 3 ...)."""
    x = (np.arange(count, dtype=np.uint64) + np.uint64(seed * 1000003)) & np.uint64(0xffffffff)
    for shift, factor in ((16, 0x45d9f3b), (15, 0x2c1b3c6d), (16, 1)):
        x = ((x ^ (x >> np.uint64(shift))) * np.uint64(factor)) & np.uint64(0xffffffff)
    return x


def has_rhythm(colours):
    """Do the colors change at some places of every 30 frames far less often than at others? Then colors are held or repeated."""
    changed = np.any(np.diff(colours, axis=0) != 0, axis=1)
    places = np.arange(1, len(colours)) % RHYTHM
    by_place = np.bincount(places[changed], minlength=RHYTHM)
    return bool(by_place.mean() >= 5 and by_place.min() < 0.5 * by_place.mean())


def scrambled(colours, seed, rhythm):
    """The list cut into pieces of 20 to 60 frames, in random order. Neighbors stay together; rows do not.

    A list in which colors are held for a regular number of frames resembles itself at every multiple of that number, rows or
    not. It is therefore cut into pieces of 30 or 60 frames, so that the copies keep the rhythm.
    """
    numbers = random_numbers(len(colours) // 20 + 1, seed)
    lengths = RHYTHM * (1 + numbers % np.uint64(2)) if rhythm else 20 + numbers % np.uint64(41)
    starts = np.r_[0, np.cumsum(lengths.astype(int))]
    starts = starts[starts < len(colours)]
    ends = np.r_[starts[1:], len(colours)]
    order = np.argsort(random_numbers(len(starts), seed + 100), kind="stable")
    return colours[np.concatenate([np.arange(starts[i], ends[i]) for i in order])]


def judge(colours, best):
    """Says how sure the width is, from the list itself. Returns a dictionary."""
    width, points = best
    middle = max(0, (len(colours) - CONTROL_FRAMES) // 2)
    part = colours[middle:middle + CONTROL_FRAMES]
    controls, rhythm = [], has_rhythm(colours)
    for seed in range(1, CONTROLS + 1):
        found = best_widths(scrambled(part, seed, rhythm))[1]
        controls.append(found[0][1] if found else 0.0)
    halves, half = [], len(colours) // 2
    for piece in (colours[:half], colours[half:]):
        if len(piece) < 3 * width or not (piece != piece[0]).any():
            halves.append(None)
            continue
        halves.append(settle(measure(piece), width))
    strong = all(h and h[1] >= 0.6 * LIMIT for h in halves)
    apart = max([abs(h[0] - width) for h in halves if h], default=0.0)
    if points < max(LIMIT, max(controls) * (2 if rhythm else 1.2)):   # where colours are held, few are independent
        word = "none"
    elif points >= CLEAR and strong:
        word = "clear" if apart * half / width <= 2 else "rough"   # two columns over the height of a half
    else:
        word = "weak"
    return dict(word=word, controls=controls, halves=halves, apart=apart)


# ---- Step 7: joined videos ----

def slip_at_joins(videos, width):
    """Measures the row inside single videos, and how much later than expected the next video goes on.

    Returns (row inside a video, slip in frames, score of the slip), or None. The likeness of the joined list holds pairs of
    pixels of one video and pairs across a join. The first alone give the row inside; what is left after taking them away
    gives the slip.
    """
    length = min(map(len, videos))
    if len(videos) < 2 or length < 2 * width:
        return None
    # Even out the joined list once, so that both parts are measured on the same numbers.
    joined = np.concatenate(videos)
    padded = 2 ** int(np.ceil(np.log2(2 * len(joined))))
    inside = whole = 0
    size = 2 ** int(np.ceil(np.log2(2 * max(map(len, videos)))))
    for channel in joined.T:
        rhythm = np.fft.rfft(channel - channel.mean(), padded)
        power = np.abs(rhythm) ** 2
        gain = np.sqrt(even_out(power, padded, len(joined)) / np.maximum(power, 1e-300))
        level = np.fft.irfft(rhythm * gain, padded)[:len(joined)]
        whole = whole + np.fft.irfft(np.abs(np.fft.rfft(level, padded)) ** 2, padded)[:length]
        start = 0
        for video in videos:
            piece = level[start:start + len(video)]
            inside = inside + np.fft.irfft(np.abs(np.fft.rfft(piece, size)) ** 2, size)[:length]
            start += len(video)
    across = whole - inside
    inside = inside / usual_likeness(inside, length // 2)
    near = look_near(inside, width, 0.6, 1)
    if not near or near[0][1] < LIMIT:
        return None
    row = near[0][0]
    rows = min(8, int((length - 1) / row - 0.5))
    if rows < 1:
        return None

    def across_joins(row, slips):   # likeness of pixels 1, 2, 3 ... rows apart on both sides of a join, if the later video slips
        total = np.zeros(len(slips))
        for k in range(1, rows + 1):
            distance = np.maximum(k * row + slips, 0)
            whole = np.minimum(distance.astype(int), length - 2)
            total += across[whole] * (1 - distance + whole) + across[whole + 1] * (distance - whole)
        return total

    slips = np.arange(-int(4 * row), int(4 * row) + 1) / 8          # up to half a row early or late
    total = across_joins(row, slips)
    usual = 1.4826 * float(np.median(np.abs(total - np.median(total)))) + 1e-12
    slip, strength = float(slips[np.argmax(total)]), float(total.max()) / usual
    return row, slip, strength


def across_the_joins(videos, best):
    """The best width of joined videos, with regard to the slip at each join. Returns ((width, score), slip or None).

    If a row inside a video has r frames, and every video of m frames begins s frames late, rows of r m / (m - s) keep the
    joined picture upright. The best width of the joined list is therefore looked for near this value only, within about one
    frame a video. Without this step a series of short videos with a large slip can be given the row inside a video,
    at which each video stands upright and the next is moved sideways.
    """
    slip = slip_at_joins(videos, best[0])
    if not slip or slip[2] < LIMIT or abs(slip[1]) > MOST_SLIP:
        return best, slip
    row, late, _ = slip
    joined = np.concatenate(videos)
    length = len(joined) / len(videos)
    middle = row * length / (length - late)
    return settle(measure(joined), middle, min(0.4, 0.75 * middle / length)), slip


# ---- The report ----

WORDS = {"clear": "Clear: both halves of the list give the same width by themselves.",
         "rough": "Clear, but not to the last digits: the halves of the list give somewhat different widths.",
         "weak": "Weak: the score is above every scrambled copy, but it is low, or one half alone does not show the width.",
         "none": "No width found: the best score is no higher than scrambled lists can reach."}


def report(videos, near=None):
    joined = np.concatenate(videos)
    best, found, likeness = best_widths(joined, near)
    if not best:
        print(f"{len(joined):,} colors: too few, or all alike.")
        return None
    slip = None
    if len(videos) > 1:
        best, slip = across_the_joins(videos, best)
    sure = judge(joined, best)
    width, points = best
    print(f"{len(joined):,} colors. Best row length {width:.3f} ({len(joined) / width:.2f} rows), score {points:.1f}. {WORDS[sure['word']]}")
    print(f"  Scrambled copies reach {max(sure['controls']):.1f} at most. Halves: "
          + ", ".join("too short" if not h else f"{h[0]:.3f} ({h[1]:.1f})" for h in sure["halves"])
          + f". Neighboring rows only: {one_row(likeness, width):.1f}.")
    others = [(w, p) for w, p in found if abs(w - width) > 0.3 and p >= LIMIT][:5]
    if others:
        print("  Other widths: " + ", ".join(f"{w:.3f} ({p:.1f})" for w, p in others))
    if slip:
        row, late, strength = slip
        print(f"  Inside single videos: {row:.2f}. " + (f"Each video begins {abs(late):.1f} frames {'late' if late >= 0 else 'early'} (score {strength:.1f}), which makes {width:.3f} when joined." if strength >= LIMIT and abs(late) <= MOST_SLIP
              else f"The videos do not go on from one to the next (score {strength:.1f})."))
    return best, sure, slip


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("files", nargs="+", help="one .rgb file or picture, or several to be joined in the order given")
    parser.add_argument("--new", type=float, metavar="N", help="N of every 30 frames are new; leave out the others")
    parser.add_argument("--start", type=int, default=0, metavar="N", help="leave out the first N frames")
    parser.add_argument("--near", type=float, metavar="WIDTH", help="only look within one pixel of this width")
    options = parser.parse_args()
    videos = [read_colours(path) for path in options.files]
    if options.new:
        videos = [leave_out_repeats(video, options.new) for video in videos]
    videos[0] = videos[0][options.start:]
    report(videos, options.near)


if __name__ == "__main__":
    main()
