"""Follows single characters through the published program, for the worked example on the page "Extracting the poem", and saves
what figures.py draws. The three places before the first one measured are those of read_one.py (PAD).
Run from the project folder; CACHE is any file name for the saved arrays:
OMP_NUM_THREADS=1 nice python3 -B analysis/poem-pages-split/example.py FEND12.webm FOND0.webm MAXTEND.webm CACHE.npz > analysis/poem-pages-split/example.txt"""
import sys, io, contextlib; sys.path.insert(0, "analysis/poem-page")
import numpy as np, read_poem as P
videos, cache = sys.argv[1:4], sys.argv[4]
copies, keep = [], {}
for name, video in zip(("FEND 12", "FOND 0", "MAX TEND"), videos):          # the same calls as main() of the program
    wave = P.cut_at_silence(P.remove_high_pitches(P.load_wave(video))); delay = P.find_best_delay(wave)
    raw = wave[delay::P.SAMPLES_PER_CHARACTER]; print("%s: the program's own blank level %.2f" % (name, np.median(raw)))
    if name != "FOND 0": raw = 128 + (raw - 128) * 2 ** .5      # ffmpeg writes a single channel to two sides 0.7071 times as strong; undone here only to give the level of the recording
    blank = float(np.median(raw)); heights = whole = P.read_heights(wave, delay); start = 0
    if copies: heights, start = P.line_up(whole, copies[0]["heights"])
    smear = P.learn_smear(heights, P.remove_smear(heights)[0]); marks, left = P.remove_smear(heights, smear)
    if len(copies) == 1:
        with contextlib.redirect_stdout(io.StringIO()): slope, offset = P.scale_from_alphabet(whole[:start - 100], smear)
    copies.append(dict(name=name, delay=delay, raw=raw[start:start + len(heights)], blank=blank, heights=heights, marks=marks, smear=smear))
    print("%s: sample %d of 441, begins at character %d, a blank rests at level %.2f, %d marks" % (name, delay, start, blank, np.count_nonzero(marks)))
page = P.lay_out(copies[0]["marks"]); path = P.follow_the_poem(page); on = [page[p] for p, _ in path]
m = [c["marks"][on] for c in copies]; fond = slope * m[1] + offset; first = [np.polyval(np.polyfit(x, fond, 1), x) for x in m]
with contextlib.redirect_stdout(io.StringIO()): lines, weights = P.refine_scale(m, first)
final = [np.polyval(l, x) for l, x in zip(lines, m)]; average = np.average(final, axis=0, weights=weights)
print("first scale, from FOND's b to z: byte = %.4f x size + %.2f" % (slope, offset))
for c, l, w in zip(copies, lines, weights): print("%s: byte = %.4f x size + %.2f, weight %.0f%%" % (c["name"], *l, 100 * w / sum(weights)))
text = "".join(P.to_character(a) for a in average)
def show(word, k):
    i = text.index(word) + k; print("\n%r of %r, position %d on the path, row %d and place %d of the padded page" % (word[k], word, i, *(1 + np.array(divmod(path[i][0] + 3, 236)))))
    for c, f, g in zip(copies, first, final): j = on[i]; print("  %-8s at %7.2f s of the page | level %.2f | size with smear %.2f | size without %.2f | first scale %.2f | refined %.2f" % (c["name"], (j * 441 + c["delay"]) / 44100, c["raw"][j], c["heights"][j], c["marks"][j], f[i], g[i]))
    print("  average %.2f -> %d = %r" % (average[i], round(average[i]), chr(round(average[i])))); return on[i]
s = show("square", 0); r = show("rock", 0); i = show("Hidden", 1)
c = copies[0]; sm = c["smear"] / c["smear"][100]
print("\nshape of one lone character in FEND 12, as measured: its own place %.3f; places 1 to 8 on either side, in %% of the peak: before %s | after %s" % (c["smear"][100], np.round(100 * sm[99:91:-1], 1), np.round(100 * sm[101:109], 1)))
print("around the i of Hidden, FEND 12, places -8 to 8:\n  size with smear", np.round(c["heights"][i - 8:i + 9], 1), "\n  marks         ", np.round(c["marks"][i - 8:i + 9], 1))
np.savez(cache, s=s, i=i, heights=c["heights"], marks=c["marks"], smear=c["smear"], line=lines[0])
