"""Does each colour of FEND's three charts last three frames? Mean change of colour between neighbouring frames, by its place in a rhythm of three.
    nice python3 analysis/joining/fend_rate.py > analysis/joining/fend_rate.txt
Input: viewer/composites/series/fend-0.rgb and fend-1.rgb, one colour per frame. Frame 3 of the series (counted from 1) is the first of chart 1; the last two frames of FEND 0 are left out, as in fend_check.py."""
from pathlib import Path
import numpy as np
R = Path(__file__).resolve().parents[2]
a = np.concatenate([np.fromfile(R / f"viewer/composites/series/fend-{k}.rgb", np.uint8).reshape(-1, 3)[:50000] for k in (0, 1)]).astype(float)
for k in range(3):
    c = a[2 + k * 29403:2 + (k + 1) * 29403]; d = np.abs(np.diff(c, axis=0)).mean(1)
    print(f"chart {k + 1}: first to second frame of a group {d[0::3].mean():.2f}, second to third {d[1::3].mean():.2f}, third to the next group {d[2::3].mean():.2f} levels of 255; share of the changes over 6 levels at the last place {(d[2::3] > 6).sum() / (d > 6).sum():.2f}")
