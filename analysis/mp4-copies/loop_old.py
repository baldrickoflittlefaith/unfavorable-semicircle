"""loop_old.py : part A. edge8.py of round 8 on YouTube's MP4 of CLEAN 0 and 1 (python -B loop_old.py 1), then edge8b.py (python -B loop_old.py 2 NOISE, NOISE = what control A left over)"""
from base import *
L0 = '((0, "webm"), (0, "mp4"), (1, "webm"))'; L1 = '((0, "rar"), (1, "rar"))'
if sys.argv[1] == "1": rerun("mnat-round8", "edge8.py", (L0, L1), ('(nn, kd) == (0, "webm")', '(nn, kd) == (0, "rar")'))
else: rerun("mnat-round8", "edge8b.py", (L0, L1), ('"0mp4": (.9940, .48)', '"0rar": (.9917, .86), "1rar": (.9915, .87)'), ('tag == "0webm"', 'tag == "0rar"'), ("rng.normal(0, .65", "rng.normal(0, " + sys.argv[2]))
