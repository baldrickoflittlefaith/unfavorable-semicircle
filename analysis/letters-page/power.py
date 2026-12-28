"""How long must an English message be for the big cipher search to notice it? Hides pieces of a novel among random letters and scores
them as analysis/hunt/creator/sweep.py does. Counts a piece as found if luck would give that score less than once in 20 whole searches.
The search undoes each cipher exactly, so this stands for a message under a method it tried, read in the right order, with nothing missing.
Run from the project folder: mkdir W; cp analysis/hunt/creator/lm.py W; xz -dc analysis/hunt/kept/creator/lm4.npy.xz > W/lm4.npy
then: python3 -B analysis/letters-page/power.py W > analysis/letters-page/power.txt"""
import sys, re, numpy as np
sys.path.insert(0, sys.argv[1]); from lm import best, T, U36
t = open("analysis/widths-and-delock/public/1342-0.txt", encoding="utf-8").read(); t = re.sub("[^A-Z0-9]", "", t[t.index("It is a truth universally"):][:400000].upper())
rng = np.random.default_rng(1); TRIES = 2269558
for name, size in (("a short season (411 letters)", 411), ("a long season (7,500 letters)", 7500)):
    need = np.log(TRIES * size / .05); print(f"{name}: needs a score of {need:.1f}")
    for n in (10, 15, 20, 25, 30, 35, 40, 50):
        k = 0
        for _ in range(1000):
            x = rng.integers(0, 36, 200); p = rng.integers(0, len(t) - n); x[90:90 + n] = T(t[p:p + n]); k += best(x, U36)[0] > need
        print(f"   {n} letters of English: found {k / 10:.0f}% of the time")
print("Even use: random picks from 37 sounds, 28,845 in all, with some replaced by letters of the novel. How often is the count then too uneven (luck does it 1 time in 100)?")
code = np.array([ord(c) - 65 for c in re.sub("[^A-Z]", "", t)]); M = 28845; chi = lambda c: ((c - M / 37) ** 2 / (M / 37)).sum()
cut = np.percentile([chi(rng.multinomial(M, [1 / 37] * 37)) for _ in range(20000)], 99)
for n in (0, 250, 500, 750, 1000, 1500, 2000):
    k = 0
    for _ in range(1000):
        p = rng.integers(0, len(code) - n); k += chi(rng.multinomial(M - n, [1 / 37] * 37) + np.bincount(code[p:p + n], minlength=37)) > cut
    print(f"   {n} letters of English: noticed {k / 10:.0f}% of the time")
