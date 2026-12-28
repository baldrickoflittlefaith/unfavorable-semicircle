"""One letter of the poem read by following the eight steps of the wiki page
"Extracting the poem", from the text of the page alone and without read_poem.py.

The letter is the m of "moon" in line 6. Three letters of the page's own example
serve as controls. Four things had to be taken from outside the page as it stood on
25 December 2026: the exact end of the sound (step 2), the three places by which the
rows are moved (step 5), the limit for a move to the left (step 6), and the blank from
which the alphabet page is measured (step 7). With the word "literal" the script leaves
out the first, third and fourth.

Run from the project folder:  python3 analysis/poem-page/fresh-reader/one_letter.py [literal]
"""
import glob
import subprocess
import sys
import numpy as np
from scipy.fft import rfft, irfft

COPIES = {
    "FEND 12": ("archive-org/unfavorablesemicircle_201912/youtube2/FEND 12-*.webm", 1, 0),
    "FOND 0": ("archive-org/unfavorablesemicircle_201912/youtube2/FOND 0-*.webm", 2, 1),
    "MAX TEND": ("one-offs/second-channel/*MAX_TEND MALFORM-*.webm", 1, 0),
}
STEP = 441
LITERAL = "literal" in sys.argv             # only what the page said on 25 December 2026


def sound(pattern, channels, which):
    """Steps 1 and 2: levels, slow movements only, cut at the first silent second."""
    raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", glob.glob(pattern)[0],
                          "-vn", "-f", "f32le", "-"], capture_output=True, check=True).stdout
    x = np.frombuffer(raw, np.float32)[which::channels].copy()
    del raw
    seconds = len(x) // 44100
    x = x[:seconds * 44100]
    spectrum = rfft(x)
    spectrum[int(50 * seconds) + 1:] = 0
    x = irfft(spectrum, len(x)).astype(np.float32)
    quiet = np.abs(x.reshape(seconds, 44100)).max(1) < 8 / 128
    x = x[:int(np.argmax(quiet)) * 44100]
    if not LITERAL:                         # the silent rest of the last second, and two characters before it
        x = x[:np.flatnonzero(np.abs(x) >= 8 / 128)[-1] - 2 * STEP]
    return 128 + 128 * x


def first_shape():
    k = np.arange(-100, 101)
    return 0.944 * np.sinc(0.944 * k) * np.kaiser(201, 4)


def unsmear(y, shape, sweeps=40):
    """Step 4: the marks and their sizes, and what is left of the wave."""
    n = len(y)
    a = np.zeros(n)
    left = y.copy()
    limit = np.abs(y).max() * 0.7
    while limit > 6 * 0.7:
        limit = max(limit, 6)
        for _ in range(30):
            m = np.abs(left)
            peak = (m > limit) & (m >= np.roll(m, 1)) & (m >= np.roll(m, -1))
            if not peak.any():
                break
            a[peak] += left[peak]
            left = y - np.convolve(a, shape, "same")
        if limit == 6:
            break
        limit *= 0.7
    marks = np.flatnonzero(a)
    for _ in range(sweeps):
        a[marks] += left[marks]
        left = y - np.convolve(a, shape, "same")
    return marks, a, left


def fit_shape(y, marks, a):
    """The 201 values of the shape that best rebuild the wave, by least squares."""
    n = len(y)
    ata, atb = np.zeros((201, 201)), np.zeros(201)
    for start in range(0, n, 20000):
        t = np.arange(start, min(n, start + 20000))
        index = t[:, None] - np.arange(-100, 101)[None, :]
        rows = np.where((index >= 0) & (index < n), a[np.clip(index, 0, n - 1)], 0)
        ata += rows.T @ rows
        atb += rows.T @ y[t]
    return np.linalg.solve(ata, atb)


def sizes(level, name):
    """Steps 3 and 4."""
    best = None

    def attempt(p):
        h = level[p::STEP][-5000:].astype(float)
        blank = np.median(h)
        y = (h - blank) * 96 / (128 - blank)
        left = unsmear(y, first_shape(), 10)[2]
        return float((left[100:-100] ** 2).sum()), p
    best = min(attempt(p) for p in range(0, STEP, 10))
    best = min(attempt(p % STEP) for p in range(best[1] - 9, best[1] + 10))
    p = best[1]
    h = level[p::STEP].astype(float)
    blank = np.median(h)
    y = (h - blank) * 96 / (128 - blank)
    marks, a, left = unsmear(y, first_shape())
    shape = fit_shape(y, marks, a)
    shape_note = shape[100], shape[101]
    marks, a, left = unsmear(y, shape)
    print(f"{name}: sampling instant {p} (counted from 0), blank at level {blank:.2f}, "
          f"shape centre {shape_note[0]:.3f}, neighbour {shape_note[1]:.3f}, "
          f"left over {np.sqrt((left ** 2).mean()):.2f}")
    return dict(h=h, y=y, a=a, marks=marks, shape=shape)


def layout(a, start=0):
    """Step 5: one entry for each character: (index of its first byte, size)."""
    out, i = [], start
    while i < len(a):
        out.append(i)
        i += 1 if a[i] < 118 else 2 if a[i] < 180 else 3
    return np.array(out)


def follow_path(page):
    """Step 6: the longest chain. page is {place on the unpadded page: index of the first byte}."""
    moves = []
    for steps in range(1, 11):
        for down in range(steps + 1):
            right = steps - down
            cost = 0.45 * (steps - 1) + (0.02 if down == 0 else 0)
            moves.append((down * 236 + right, cost))
            if 0 < right < down or (LITERAL and down and right):
                moves.append((down * 236 - right, cost + 0.25))
    score, before = {}, {}
    for here in sorted(page):
        score[here], before[here] = max([(score[here - m] + 1 - c, here - m) for m, c in moves
                                         if here - m in score and m > 0] + [(1.0, -1)])
    chain, here = [], max(score, key=score.get)
    while here != -1:
        chain.append(here)
        here = before[here]
    return chain[::-1]


def report(title, c, i, place, line, ref, weight):
    print(f"\n{title}: byte {i} (from 0), {(434 + 441 * i) / 44100:.2f} s in FEND 12, "
          f"row {(place + PAD) // 236 + 1}, place {(place + PAD) % 236 + 1}")
    total = 0
    for k in c:
        j = i + c[k]["start"]
        size = c[k]["a"][j]
        refined = np.polyval(ref[k], size)
        total += weight[k] * refined
        print(f"  {k:9s} level {c[k]['h'][j]:7.2f}  size {c[k]['y'][j]:6.2f}  without smear {size:6.2f}  "
              f"first scale {np.polyval(line[k], size):7.2f}  refined {refined:7.2f}")
    mean = total / sum(weight.values())
    print(f"  average {mean:.2f}, rounded {round(mean)}, {chr(round(mean))}")


PAD = 3     # not to be had from the page as it stood: it named 234 characters before the B, step 3 gives 233


def main():
    c = {name: sizes(sound(*where), name) for name, where in COPIES.items()}
    fend, fond = c["FEND 12"], c["FOND 0"]
    fend["start"] = 0
    for name in ("FOND 0", "MAX TEND"):                                             # end of step 3
        match = irfft(rfft(c[name]["y"], 1 << 18) * np.conj(rfft(fend["y"], 1 << 18)), 1 << 18)
        c[name]["start"] = int(np.argmax(match[:len(c[name]["y"])]))
        print(f"{name}: the poem starts at character {c[name]['start']}")
    chars = layout(fend["a"])                                                       # step 5
    page = {place: i for place, i in enumerate(chars) if fend["a"][i] != 0}
    path = follow_path(page)                                                        # step 6
    on = np.array([page[q] for q in path])
    print(f"{len(chars)} characters, {len(page)} marks, {len(path)} on the path")
    s = {k: c[k]["a"][on + c[k]["start"]] for k in c}

    # step 7, first line. As the page read, sizes of b to z count from the blank of the whole recording
    part = fond["y"][:fond["start"] - 100]
    numbers = np.arange(98, 123)
    for title, y in (("blank of the whole recording", part),
                     ("blank of the alphabet page itself", part - np.median(part)))[:1 if LITERAL else 2]:
        marks, a, _ = unsmear(y, fond["shape"])
        marks = marks[a[marks] > 10]
        slope, offset = np.polyfit(a[marks[:25]], numbers, 1)
        print(f"first line, sizes from the {title}: {slope:.4f} x size + {offset:.2f}; "
              f"digits {np.round(slope * a[marks[25:35]] + offset, 1).tolist()}")
    line = {k: np.polyfit(s[k], slope * s["FOND 0"] + offset, 1) for k in c}

    values = {k: np.polyval(line[k], s[k]) for k in c}                              # refined line, step 8
    weight = {k: 1.0 for k in c}
    mean = sum(values.values()) / 3
    ordinary = (mean > 32) & (mean < 127)
    old, rounds = None, 0
    while True:
        mean = sum(weight[k] * values[k] for k in c)[ordinary] / sum(weight.values())
        if old is not None and (np.round(mean) == old).all():
            break
        old, rounds = np.round(mean), rounds + 1
        ref = {k: np.polyfit(s[k][ordinary], old, 1) for k in c}
        values = {k: np.polyval(ref[k], s[k]) for k in c}
        weight = {k: 1 / np.std(values[k][ordinary] - old) ** 2 for k in c}
    print(f"{ordinary.sum()} ordinary characters, {rounds} lines fitted, distance {np.std(mean - old):.3f}")
    for k in c:
        print(f"refined line, {k}: {ref[k][0]:.4f} x size + {ref[k][1]:.2f}, "
              f"weight {100 * weight[k] / sum(weight.values()):.0f}%")
    everything = sum(weight[k] * values[k] for k in c) / sum(weight.values())
    text = "".join(chr(round(v)) if 32 < v < 126.5 else "|" if v < 32 else "?" for v in everything)
    print(text)
    for title, words, step in (("Control, s of square", "square", 0), ("Control, r of rock", "rock", 0),
                               ("Control, i of Hidden", "Hidden", 1), ("THE LETTER, m of moon", "moonof", 0)):
        if words not in text:
            print(f"\n{title}: not found in the text")
            continue
        n = text.index(words) + step
        report(title, c, on[n], path[n], line, ref, weight)


if __name__ == "__main__":
    main()
