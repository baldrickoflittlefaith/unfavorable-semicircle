"""Are a video's colours in a sorted order rather than picture order? Quantises colours to 8 and 16 levels and asks how
many separate runs each colour cell is visited in (sorted data: ~1 run per cell; pictures: many), against a shuffle.
Usage: sorted.py FILE.rgb[:step] ..."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pic import *
for a in sys.argv[1:] if __name__ == "__main__" else []:
    f, _, st = a.partition(":"); p = load([f])[::int(st or 1)].astype(int); out = []
    for bits in (2, 3, 4):
        q = p >> (8 - bits); k = (q[:, 0] << 8) | (q[:, 1] << 4) | q[:, 2]
        runs = 1 + (np.diff(k) != 0).sum(); cells = len(np.unique(k)); out.append(f"{2**bits}^3: {cells} cells, {runs/cells:.1f} runs/cell")
    print(f"{os.path.basename(f):22s}", len(p), " | ".join(out))
