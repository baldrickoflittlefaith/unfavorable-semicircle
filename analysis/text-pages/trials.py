"""trials.py: which changes let read_poem.py read the poem as well as facts.py does, without being given a word of it?
   nice python3 -B analysis/text-pages/trials.py CACHE.npz      (from the project folder; CACHE.npz is made on the first run)

Rules, written on 23 December 2026 before any variant was scored:
 1. No variant is given a word of the poem. The only outside knowledge is the width, the speed and "the first 25 marks in FOND are b to z".
 2. Variants, each added to the one before:
      A  the program as it was: FOND's scale from the alphabet, the other copies fitted to FOND, plain average
      B  a place on the page counts as marked if at least two of the three copies have a mark there
      C  the scale is refitted on the reading itself: average, round the one-byte characters on the path (33 to 126) to whole
         numbers, fit each copy to those whole numbers by a straight line, repeat until no whole number changes (at most 50 times)
      D  the average is weighted by 1 / (error squared), the error being each copy's distance from those whole numbers
 3. The choice is made on a figure that uses no word: the standard deviation of the distance from the nearest whole number,
    over the one-byte characters on the path. The lowest wins. For levels without any information it would be 0.289.
 4. The number of the 570 letters equal to the corrected text is printed after that, for every variant, and does not decide."""
import os, sys, numpy as np
sys.path.insert(0, "analysis/poem-page")
import read_poem as r
V = "archive-org/unfavorablesemicircle_201912/youtube2/"
import glob
FILES = [V + "FEND 12-aHdHjDQxbOo.webm", V + "FOND 0-3a9LSIXuKNc.webm", glob.glob("one-offs/second-channel/*MAX_TEND*")[0]]
if not os.path.exists(sys.argv[1]):
    M = []
    for f in FILES:
        w = r.cut_at_silence(r.remove_high_pitches(r.load_wave(f))); d = r.find_best_delay(w); whole = h = r.read_heights(w, d); start = 0
        if M: h, start = r.line_up(whole, first)
        else: first = h
        sm = r.learn_smear(h, r.remove_smear(h)[0]); M.append(r.remove_smear(h, sm)[0])
        if len(M) == 2: scale = r.scale_from_alphabet(whole[:start - 100], sm)
        print(f, "delay", d, "start", start, "marks", (M[-1] != 0).sum(), flush=True)
    np.savez(sys.argv[1], M=np.array(M), scale=scale)
z = np.load(sys.argv[1]); M, (a, b) = z["M"], z["scale"]

fixed = [l.replace("[", "").replace("]", "") for l in open("analysis/poem/poem.txt", encoding="utf-8").read().split("\n") if l]
def same(t):
    """letters equal to the corrected text, line by line, by the alignment with the fewest changes"""
    n = 0; rows = [l.replace(" ", "") for l in t.split("\n") if l.strip()]
    if len(rows) != 19: return "%d lines" % len(rows)
    for x, y in zip(rows, [l.replace(" ", "") for l in fixed]):
        D = [[(i + j, 0) for j in range(len(y) + 1)] for i in range(len(x) + 1)]
        for i in range(len(x)):
            for j in range(len(y)):
                e = x[i] == y[j]; D[i + 1][j + 1] = min((D[i][j][0] + (not e), D[i][j][1] - e), (D[i][j + 1][0] + 1, D[i][j + 1][1]), (D[i + 1][j][0] + 1, D[i + 1][j][1]))
        n -= D[-1][-1][1]
    return n

def variant(two_of_three, refit, weighted):
    base = np.where((M != 0).sum(0) >= 2, np.median(M, 0), 0) if two_of_three else M[0]
    page = r.lay_out(base); path = r.follow_the_poem(page); on = np.array([page[p] for p, _ in path])
    fond = a * M[1] + b; N = np.array([np.polyval(np.polyfit(m[on], fond[on], 1), m) for m in M]); w = np.ones(3); rounds = 0
    avg = np.average(N, 0, w); one = on[(avg[on] > 32.5) & (avg[on] < 126.5)]
    if refit:
        old = None
        for rounds in range(1, 51):
            whole = np.round(np.average(N, 0, w)[one])
            if old is not None and (whole == old).all(): break
            old = whole; N = np.array([np.polyval(np.polyfit(m[one], whole, 1), m) for m in M])
            if weighted: w = 1 / np.array([np.std(n[one] - whole) for n in N]) ** 2
    avg = np.average(N, 0, w); off = avg[one] - np.round(avg[one])
    return len(path), len(one), rounds, off.std(), w / w.sum(), r.write_out(avg, page, path), [r.write_out(n, page, path) for n in N], [np.polyfit(m, n, 1) for m, n in zip(M, N)]
for name, v in (("A", (0, 0, 0)), ("B", (1, 0, 0)), ("C", (1, 1, 0)), ("D", (1, 1, 1))):
    p, o, k, sd, w, t, each, lines = variant(*v)
    print("%s  path %d, one-byte %d, rounds %d | distance from whole numbers, sd %.3f | weights %s" % (name, p, o, k, sd, np.round(w, 2)))
    print("   score: %s of 570; copies alone %s; scales %s" % (same(t), [same(x) for x in each], [tuple(np.round(l, 4)) for l in lines]))
print(t)
base = M[0]; page = r.lay_out(base); path = r.follow_the_poem(page); on = np.array([page[p] for p, _ in path])      # the last step again, for the letters nearest a border
fond = a * M[1][on] + b; lines, w = r.refine_scale([m[on] for m in M], [np.polyval(np.polyfit(m[on], fond, 1), m[on]) for m in M])
v = np.average([np.polyval(l, m[on]) for l, m in zip(lines, M)], 0, w); near = [(j, r.to_character(x), round(float(x), 3)) for j, x in enumerate(v) if 33 < x < 126 and abs(x - round(x)) > .4]
print("characters on the path within 0.1 of a border (number on the path from 0, printed as, value):", near)
