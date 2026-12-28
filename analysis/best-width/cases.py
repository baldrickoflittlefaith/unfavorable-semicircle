"""The cases of the test: which files, how many new frames in 30, and the row length known from other evidence (CHECKS.txt)."""
import glob, re, sys
import numpy as np
from PIL import Image
sys.path.insert(0, "tools")
import best_width as B
C, DOC = "viewer/composites/", "sources/community-wiki/docs/"
number = lambda path: [int(t) if t.isdigit() else t for t in re.split(r"(\d+)", path)]
files = lambda pattern: sorted((p for p in glob.glob(C + pattern) if "2b" not in p), key=number)


def chart(name):
    """One bar chart's heights over time: the middle column, as in the composite maker (column 3)."""
    data = np.fromfile(C + f"columns/{name}.col", np.uint8)
    n = len(data) // 50
    return np.repeat(np.floor(data[2 * n:3 * n].astype(float) * 255 / 38 + 0.5)[:, None], 3, 1)


def load(pattern, new=0):
    if pattern.startswith("columns/"):
        return [chart(pattern[8:])]
    return [B.leave_out_repeats(v, new) if new else v for v in map(B.read_colours, files(pattern))]


# name, files, new frames in 30 (0: all kept), true row
DESIGN = [("LOCK", "one-offs/lock.rgb", 0, 49342 / 250), ("BRINE joined", "brine/*.rgb", 0, 540.70), *[(f"BRINE {i}", f"brine/{i}.rgb", 0, 540.54) for i in range(16)],
          ("PORT", "one-offs/port.rgb", 0, 398.4), ("PORT, no repeats", "one-offs/port.rgb", 25, 332), ("GOLDEN", "one-offs/golden.rgb", 0, 769), ("RAPID", "one-offs/rapid.rgb", 0, 500),
          ("REVI", "one-offs/revi.rgb", 0, 38.4), ("REVI, no repeats", "one-offs/revi.rgb", 25, 32), ("FOND joined", "series/fond-*.rgb", 0, 1500.035), ("FOND joined, no repeats", "series/fond-*.rgb", 4, 200.035),
          ("BROTHER joined", "series/brother-*.rgb", 0, 667.83), ("BROTHER joined, no repeats", "series/brother-*.rgb", 23, 512.03), ("NODE", "one-offs/node.rgb", 0, 838.8), ("NODE, no repeats", "one-offs/node.rgb", 25, 699),
          ("BRING", "one-offs/bring.rgb", 0, 73.5), ("JALVINSACH", "one-offs/jalvinsach.rgb", 0, 1000), ("GEN", "one-offs/gen.rgb", 0, 288), ("GEN, no repeats", "one-offs/gen.rgb", 25, 240), ("Chart, ⊕BROTHER", "columns/brother", 0, 100)]
ASIDE = [("BRILL 49999", "one-offs/brill-49999-long.rgb", 0, 30 * 1000 / 38), ("RUN", "one-offs/run.rgb", 0, 538.8), ("RUN, no repeats", "one-offs/run.rgb", 25, 449), ("CFO", "one-offs/cfo.rgb", 0, 438), ("CFO, no repeats", "one-offs/cfo.rgb", 25, 365),
         ("LOYAL", "one-offs/loyal.rgb", 0, 256), ("HARVEST", "one-offs/harvest.rgb", 0, 750), ("HARVEST, no repeats", "one-offs/harvest.rgb", 28, 700), ("BROAD joined", "series/broad-*.rgb", 0, 1000), ("BROAD 0", "series/broad-0.rgb", 0, 1000),
         ("CLEAN joined", "series/clean-*.rgb", 0, 31714 / 64), ("CLEAN 0", "series/clean-0.rgb", 0, 495.48), ("COEF", "one-offs/coef.rgb", 0, 99.6), ("COEF, no repeats", "one-offs/coef.rgb", 25, 83), ("Chart, ⊕BELT", "columns/belt", 0, 365), ("Chart, ⊕RATE", "columns/rate", 0, 128)]
FRESH = [("RELOCK", "one-offs/relock.rgb", 0, 49342 / 250), *[(f"CLEAN {i}", f"series/clean-{i}.rgb", 0, 495.48) for i in range(1, 8)], *[(f"BROAD {i}", f"series/broad-{i}.rgb", 0, 1000) for i in range(1, 10)],
         *[(f"FOND {i}", f"series/fond-{i}.rgb", 0, 1500) for i in range(8)], *[(f"Numbered {i}", f"series/numbered-{i}.rgb", 0, 540.54) for i in (113450, 160096, 254167, 260265, 347862, 537539, 544105, 629096, 673624, 953125)]]
NO_PICTURE = [("STEM", "one-offs/stem.rgb"), ("FOLD", "one-offs/fold.rgb"), ("DIAGONAL", "one-offs/diagonal.rgb"), ("SLIM 0", "series/slim-0.rgb"), ("HULL", "one-offs/hull.rgb"), ("LANYARD", "one-offs/lanyard.rgb"), ("HOLDOUT", "one-offs/holdout.rgb"), ("AZO 0", "one-offs/azo-0.rgb")]


def film(picture, width, rows, speed, noise, videos, late, seed):
    """A film made from a picture: `speed` pixels a second saved at 30 frames a second, noise in levels, cut into videos, each `late` frames longer than its pixels need.

    Returns the videos and the true row of the joined list in frames."""
    random = np.random.default_rng(seed)
    image = Image.open(picture).convert("RGB")
    height = int(width * image.height / image.width)
    pixels = np.asarray(image.resize((width, max(height, rows)), Image.LANCZOS)).astype(float)[:rows].reshape(-1, 3)
    pixels = np.clip(np.round(pixels + random.normal(0, noise, pixels.shape)), 0, 255)
    per_video, out = len(pixels) // videos, []
    for i in range(videos):
        part = pixels[i * per_video:(i + 1) * per_video]
        shown = np.floor(np.arange(int(per_video * 30 / speed) + late) * speed / 30 - late * speed / 30 + 1e-9).astype(int).clip(0, per_video - 1)
        out.append(part[shown])
    return out, sum(map(len, out)) / (per_video * videos / width)


def old_formula(colours):
    """Likeness of brightness one row apart: the highest from 20 to a quarter of the list or 4,000, then steps of 0.05."""
    grey = colours.mean(1)
    grey = grey - grey.mean()
    n, top = len(grey), min(4000, len(grey) // 4)
    size = 2 ** int(np.ceil(np.log2(2 * n)))
    curve = np.fft.irfft(np.abs(np.fft.rfft(grey, size)) ** 2, size)[:top + 1] / (n - np.arange(top + 1)) / grey.var()
    middle = int(np.argmax(curve[20:])) + 20

    def alike(width):
        at = np.arange(int(np.ceil(width)), n)
        whole = np.floor(at - width).astype(int)
        part = at - width - whole
        above = grey[whole] * (1 - part) + grey[np.minimum(whole + 1, n - 1)] * part
        return np.corrcoef(grey[at], above)[0, 1]
    steps = np.round(np.arange(middle - 1, middle + 1.01, .05), 2)
    return float(steps[int(np.argmax([alike(w) for w in steps]))]), middle
