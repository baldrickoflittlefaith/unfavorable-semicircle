"""Second check, nothing fitted: writes "Estab Discon" with line ends in the pattern 2, 1, 1 copies a line, keeps every fourth (or 1st, 2nd, 3rd, 5th) character, and compares with the letters read from QUOT before the text was known
(analysis/quot-sound/characters.txt).   python3 lead_every_fourth.py"""
import re, os, itertools
t = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../quot-sound/characters.txt")).read(); tok = re.findall(r"<CR>|<LF>|\[[\d.]+\]|[^\n]", t)
seen = ["\r" if x == "<CR>" else "\n" if x == "<LF>" else chr(round(float(x[1:-1]))) if x[0] == "[" else x for x in tok]; tail = seen[745:1010]; show = lambda s: "".join(s).replace("\r", "<CR> ").replace("\n", "<LF> ")
print(len(seen), "characters read; the regular stretch, characters 745 to 1010, begins:", show(tail[:60]))
def best(text, step):
    n = len(text); return max((sum(text[(a + step * i) % n] == c for i, c in enumerate(tail)) / len(tail), a) for a in range(n))
make = lambda w: w + w + "\r\n" + w + "\r\n" + w + "\r\n"
for w in ("Estab Discon", "taDionEsb sc"):
    for step in (1, 2, 3, 4, 5): s, a = best(make(w), step); print("%-13s every %d: %5.1f%% of the letters agree" % (w, step, 100 * s), "|", show(make(w)[(a + step * i) % len(make(w))] for i in range(30)) if s > .5 else "")
# all ways to put the four groups that are seen into one word, four letters apart
G = ["Ebs", "s c", "tDo", "ain"]; out = sorted(((round(100 * best(make("".join(p[j][i] for i in range(3) for j in range(4))), 4)[0], 1), "".join(p[j][i] for i in range(3) for j in range(4))) for q in itertools.permutations(G) for p in [q]), reverse=True); print("the 24 orders of the groups, every 4th:", out[:6])
