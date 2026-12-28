"""Prints the letters in the right channel of CRIMP.   python3 read_crimp.py CRIMP.webm
Needs ffmpeg and numpy. The program is not told the word, the number of letters or how long a letter lasts.

A letter counts as found if the pulses of a group agree with one another at least five times better than the same
pulses in random order do, which is the CONTROL. Any other video can be given as a second control: FOLD has
no pulses and UPRIGHT has pulses but no groups, and for both the program says "Not found"."""
import os, subprocess, sys
if len(sys.argv) != 2 or sys.argv[1] in ("-h", "--help"): sys.exit(__doc__)
if not os.path.isfile(sys.argv[1]): sys.exit(f"There is no file {sys.argv[1]!r}. Run the program with -h for help.")
import numpy as np

# 1. The right channel alone, 44,100 heights a second from -1 to 1. Height x 128 + 128 = a number from 0 to 255.
sound = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", sys.argv[1], "-af", "pan=mono|c0=c1",
                        "-ar", "44100", "-f", "f32le", "-"], stdout=subprocess.PIPE)
if sound.returncode or not sound.stdout: sys.exit("Not found: this file has no right channel of sound that ffmpeg can read.")
wave = np.frombuffer(sound.stdout, "<f4") * 128.0 + 128.0

# 2. Silence is 128. Stretches that stay within 30 of it for over 10 milliseconds (441 samples) are cut out.
edges = np.flatnonzero(np.diff(np.r_[False, abs(wave - 128) < 30, False].astype(int))).reshape(-1, 2)
keep = np.ones(len(wave), bool)
for a, b in edges:
    if b - a > 441: keep[a:b] = False
wave = wave[keep]

# 3. A pulse is a stretch above 45. Its height is the median of its middle half.
edges = np.flatnonzero(np.diff(np.r_[False, wave > 45, False].astype(int))).reshape(-1, 2)
edges = edges[edges[:, 1] - edges[:, 0] > 441]
heights = np.array([np.median(wave[a + (b - a) // 4: b - (b - a) // 4]) for a, b in edges])
if len(heights) < 200: sys.exit(f"Not found: {len(heights)} pulses, and at least 200 are needed to look for groups of up to 100.")
steps = np.diff(edges[:, 0]) / 44.1
print(f"{len(heights)} pulses; from one to the next {steps.min():.2f} to {steps.max():.2f} ms, middle {np.median(steps):.2f}")

# 4. Every length from 10 to 100 pulses is tried for one letter: how far do pulses lie from the median of their group?
def groups(n, row=heights): return [row[i:i + n] for i in range(0, len(row), n)]
def misses(row): return {n: np.mean(np.concatenate([abs(g - np.median(g)) for g in groups(n, row)])) for n in range(10, 101)}
miss = misses(heights)
length = max(n for n in miss if miss[n] < 1.15 * min(miss.values()))
print("pulses to a letter:", length, "| mean distance from the middle:", {n: round(float(miss[n]), 2) for n in (length - 1, length, length + 1) if n in miss})
mixed = min(misses(np.random.default_rng(0).permutation(heights)).values())
print(f"CONTROL, the same pulses in random order: {mixed:.2f} at the best of all lengths")
if not miss[length] * 5 <= mixed: sys.exit("Not found: the pulses form no groups of equal height, so they spell no letters in this way.")

# 5. The median of each group, rounded to a whole number, is looked up in ASCII, the common code for letters.
for n, g in enumerate(groups(length)):
    m = np.median(g); print(f"letter {n + 1:2d}: {len(g):2d} pulses, height {m:.2f}, byte {round(m)}, {chr(round(m))}")
print("in order:", "".join(chr(round(np.median(g))) for g in groups(length)))
