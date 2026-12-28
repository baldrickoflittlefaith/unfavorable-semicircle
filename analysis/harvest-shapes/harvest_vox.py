"""Two checks that HARVEST's slowed layer is a 16-bit sound file read as VOX ADPCM, a telephone format. Written to be read.

    python3 harvest_vox.py VIDEO      VIDEO: HARVEST as WebM, for example from  python3 get_files.py files.tsv HARVEST --archive 2019

Needs Python 3, numpy (pip install numpy) and ffmpeg. Prints the results and writes two pictures, shapes-measured.pgm and
shapes-calculated.pgm, which most picture viewers open. ASSUMED, found earlier by this project: a point every 8.82 samples, the first at
2.47; 8 points for each step of the stereo file, the first at point 2; and the numbers of the tone in check 2 (its start and its three
levels), which were fitted to an earlier shape, at 5:45:48, that is not used here."""
import subprocess, sys
import numpy as np

RATE, SPACING, FIRST = 44100, 8.82, 2.47          # samples a second; samples from one point to the next; place of point 0
LIMIT_PIECE, SHAPE_PIECE = (28800, 120), (21300, 240)      # first second and length: 8:00:00 to 8:02:00 and 5:55:00 to 5:59:00. No louder
                                                  # sound lies on the first, and few on the second

# VOX ADPCM, from its published tables: the 49 sizes of the step, and how far the place in the table moves after each code
STEPS = [16, 17, 19, 21, 23, 25, 28, 31, 34, 37, 41, 45, 50, 55, 60, 66, 73, 80, 88, 97, 107, 118, 130, 143, 157, 173, 190, 209, 230, 253,
         279, 307, 337, 371, 408, 449, 494, 544, 598, 658, 724, 796, 876, 963, 1060, 1166, 1282, 1411, 1552]
MOVES = [-1, -1, -1, -1, 2, 4, 6, 8]


def points(video, begin, seconds):
    """The heights of the points of the piece. ffmpeg decodes from the start of the video, so that the places are exact."""
    a = begin * RATE; n = seconds * RATE + 100
    p = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-i", video, "-map", "0:a:0", "-ac", "1", "-f", "s16le", "-"], stdout=subprocess.PIPE)
    left = 2 * a
    while left: left -= len(p.stdout.read(min(left, 1 << 22))) or sys.exit("The sound is too short. Is this HARVEST?")
    x = np.frombuffer(p.stdout.read(2 * n), "<i2").astype(float); p.kill()
    place = np.arange(seconds * 5000) * SPACING + FIRST; i = place.astype(int); w = place - i
    return x[i] * (1 - w) + x[i + 1] * w


def vox(codes):
    """Turns 4-bit codes into heights from -2,048 to 2,047."""
    height, row, out = 0, 0, []
    for c in codes:
        step = STEPS[row]; move = step // 8 + (step // 4 if c & 1 else 0) + (step // 2 if c & 2 else 0) + (step if c & 4 else 0)
        height = max(-2048, min(2047, height - move if c & 8 else height + move)); row = max(0, min(48, row + MOVES[c & 7])); out.append(height)
    return np.array(out, float)


def step_limit(y):
    """Check 1. How far can one point stand above the one before it?"""
    count = np.bincount((y.astype(int) + 32768) // 100, minlength=656)                      # the most frequent low and high value
    floor, ceiling = (count[:328].argmax() + .5) * 100 - 32768, (count[328:].argmax() + 328.5) * 100 - 32768
    h = (y - floor) / (ceiling - floor) * 100; up = np.diff(h)[np.abs(h[:-1]) < 4]; up = up[up > 20]
    c = np.bincount(np.round(up).astype(int), minlength=101)
    print(f"1. {len(up)} steps of more than 20% up from the floor. Limit in VOX: 1552 x 15/8 = 2910 of 4096 = 71.0%; in IMA, a similar code: 93.7%")
    print(f"   most frequent size over 40%: {40 + c[40:].argmax()}%; larger than 77%: {100 * np.mean(up > 77):.2f}%; larger than 85%: {100 * np.mean(up > 85):.2f}%")


def tone(rows, rng):
    """The codes of the 16-bit stereo numbers: on the left the lowest number, -32,768, with the tops of a 200 Hz tone above it, on the
    right silence, both with hiss of 1 step. rows: how many cycles of the tone from the middle of a shape."""
    d = rows - 0.156; top = 104.2 + 49.7 * d ** 2 / 1000 + 32.7 * d ** 4 / 1e6            # number of steps by which the tone rises
    left = np.maximum(-32768, np.round(-32768 + top * np.sin(2 * np.pi * rows) + rng.standard_normal(len(rows)))).astype(int) & 65535
    right = np.round(rng.standard_normal(len(rows))).astype(int) & 65535
    return np.stack([left >> 4 & 15, left & 15, left >> 12, left >> 8 & 15, right >> 4 & 15, right & 15, right >> 12, right >> 8 & 15], 1).ravel()


def shapes(y):
    """Check 2. Does a 200 Hz tone, stored in this way, draw the four-pointed shapes? One value for each step of the file."""
    value = np.mean([y[k:len(y) - 8 + k:8] for k in (3, 4, 5)], axis=0)                     # average of points 3, 4 and 5 of each 8
    start = 33.32 + 1737 * 220.5 - (SHAPE_PIECE[0] - 20700) * 625                                               # where the middle row of the first shape begins
    rng = np.random.default_rng(1); step = np.arange(-30 * 220, 30 * 220)
    def calculate(moved=0): return sum(np.r_[0, 0, vox(tone(step / 220.5 + moved, rng))][:8 * len(step)].reshape(-1, 8)[:, 3:6].mean(1) for _ in range(5))
    right, wrong = calculate(), calculate(7); place = step % 220.5; bright = (place > 4) & (place < 106)
    print("2. likeness of the calculated and the measured shape, 1 = identical, 0 = unrelated")
    for later in (0, 400, 600):                                                             # 200 rows are one second at the original speed
        v = value[np.round(start + later * 220.5 + step).astype(int)]
        print(f"   the shape {later} rows later: {np.corrcoef(right[bright], v[bright])[0, 1]:.2f}; calculated 7 rows off: {np.corrcoef(wrong[bright], v[bright])[0, 1]:.2f}")
    for name, picture in (("measured", value[np.round(start + step).astype(int)]), ("calculated", right)):
        rows = np.stack([picture[int(r * 220.5):int(r * 220.5) + 220] for r in range(59)]).repeat(4, 0).repeat(2, 1); lo, hi = np.percentile(rows, (2, 98))
        with open(f"shapes-{name}.pgm", "wb") as f: f.write(b"P5 %d %d 255\n" % rows.shape[::-1] + (np.clip((rows - lo) / (hi - lo), 0, 1) * 255).astype("u1").tobytes())


if len(sys.argv) < 2: sys.exit(__doc__)
step_limit(points(sys.argv[1], *LIMIT_PIECE)); shapes(points(sys.argv[1], *SHAPE_PIECE))
