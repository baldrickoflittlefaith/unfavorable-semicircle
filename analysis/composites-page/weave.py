"""Likeness along a row, one and two places away; rows of JALVINSACH at half its width; HARVEST and LOCK at single row lengths.
Run from the project folder: OMP_NUM_THREADS=1 nice python3 -B analysis/composites-page/weave.py > analysis/composites-page/weave.txt"""
from measure import *
one = lambda p: load(p)[0].mean(1).astype(float)
print("likeness of brightness one place and two places along the row, whole picture")
for n, pat, f, g in (("FOND", "series/fond-*.rgb", 4, 30), ("LOCK", "one-offs/lock.rgb", 0, 0), ("BROTHER", "series/brother-*.rgb", 23, 30), ("RAPID", "one-offs/rapid.rgb", 0, 0), ("BRINE", "brine/*.rgb", 0, 0), ("PORT", "one-offs/port.rgb", 25, 30)):
    a = np.concatenate([once(x, f, g) if f else x for x in load(pat)]).mean(1).astype(float); print(n, round(corr(a, 1), 3), round(corr(a, 2), 3))
a = one("one-offs/jalvinsach.rgb"); print("JALVINSACH, one row and two rows down at 500 to a row", round(corr(a, 500), 3), round(corr(a, 1000), 3))
a = once(load("one-offs/harvest.rgb")[0], 14, 15).mean(1).astype(float); print("HARVEST without repeats at 690, 699, 700, 701, 710:", [round(corr(a, w), 3) for w in (690, 699, 700, 701, 710)])
a = one("one-offs/harvest.rgb"); print("HARVEST with its repeats at 700, 749, 750, 751:", [round(corr(a, w), 3) for w in (700, 749, 750, 751)])
print("LOCK at 198:", round(corr(one("one-offs/lock.rgb"), 198), 4))
