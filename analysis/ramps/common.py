"""Paths and loaders. MOTH holds a colour for 2 frames (use *.s2.rgb), FEND for 3."""
import os, sys, glob
os.environ.setdefault("OMP_NUM_THREADS", "2")
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, ROOT + "/analysis/pictures-study")
from pic import *
DATA, OUT = ROOT + "/analysis/ramps/data", ROOT + "/analysis/ramps"        # data: reduced videos kept here because viewer/composites lacks them
TMP = os.environ.get("RAMPS_WORK", OUT + "/work"); os.makedirs(TMP, exist_ok=True)      # arrays the scripts make for each other
SERIES, ONE, DOCS = ROOT + "/viewer/composites/series", ROOT + "/viewer/composites/one-offs", ROOT + "/sources/community-wiki/docs"


def fonts(names):
    """The paths of font files in data/fonts. The repository does not hold them."""
    if gone := [n for n in names if not os.path.exists(f"{DATA}/fonts/{n}")]: sys.exit("Font files are missing (" + ", ".join(gone) + "). To download them: python3 tools/get_fonts.py")
    return [f"{DATA}/fonts/{n}" for n in names]


MOTHS = [int(k) for k in open(DATA + "/moth-videos.txt").read().split()]


def moth(k):
    """One colour per held pair of frames: every second frame."""
    p = f"{DATA}/moth-{k}.s2.rgb"
    return load([p]) if os.path.exists(p) else load([f"{SERIES}/moth-{k}.rgb"])[::2]


def fend():
    return [load([f"{SERIES}/fend-{k}.rgb"]) for k in range(20)]
