"""Addition to control C3: slow copies.   python -B slow.py OUTFOLDER > slow.txt"""
import sys, io, contextlib, numpy as np, re
src = open(__import__("pathlib").Path(__file__).parent / "controls.py", encoding="utf-8").read().split('print("C3.')[0]; exec(src)
for r in (1, 2, 5, 12, 30):
    for db in (None, 0, -12):
        x = play(r, 30); x = x if db is None else x * 10 ** (db / 20) + rng.normal(size=len(x)); x = x / abs(x).max() * .8; print("rate %3d, 30 s," % r, "alone       " if db is None else "noise %3d dB" % db, *found(ff(x, "-c:a", "libvorbis", "-b:a", "96k"), r))
