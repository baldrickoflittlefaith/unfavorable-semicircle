"""marked.py TEXT > marked.txt : the text of read_holdout.py (its second argument), laid out in the lines of the poem, with what is missing marked.
[x] = the character x is missing. >> = the text jumps to another place. Line breaks and marks are added by this project; every other character is as read.
The full text of one turn (LINES) was put together from the turns themselves; its line breaks come from the poem of FEND, FOND and MAX TEND."""
import re, sys
src = open("analysis/holdout-file/text.py").read(); LINES = re.search(r'LINES = """(.*?)"""', src, re.S)[1].split("\n")
LINES[-1:] = ["The future has penmanship ", "Ink of its work has already been split"]      # the space before Ink is in the sound
C = "".join(LINES); n = len(C); ends = set(); a = 0
for l in LINES: a += len(l); ends.add(a % n)
T = open(sys.argv[1]).read(); i = p = 0; out = ["\n0:00  "]; notes = []; clock = lambda i: "%d:%02d:%02d" % (i * 1.000139 // 3600, i * 1.000139 // 60 % 60, i * 1.000139 % 60)
def step(c):
    global p
    out.append(c); p = (p + 1) % n
    if p in ends: out.append("\n" + ("\n" + clock(i + 1) + "  " if p == 0 else ""))
while i < len(T):
    if T[i] == C[p]: step(T[i]); i += 1; continue
    CC = C * 2
    if CC[p + 1:p + 9] == T[i:i + 8]: notes.append((i, "missing", C[p])); i -= 1; step("[" + C[p] + "]"); i += 1; continue
    q = [j for j in range(n) if CC[j:j + 14] == T[i:i + 14]]; assert len(q) == 1, (i, q)
    notes.append((i, "jump", "from place %d to %d of %d: %d on, or %d back" % (p + 1, q[0] + 1, n, (q[0] - p) % n, (p - q[0]) % n))); out.append(" >> "); p = q[0]
print(__doc__.split("\n", 1)[1]); print("".join(out)); print("\n\nBREAKS: pieces read before it, time, what"); b = [0] + [x[0] for x in notes] + [len(T)]
for x, y in zip(notes, b): print("%5d  %s  after %d pieces  %s %r" % (x[0], clock(x[0]), x[0] - y, x[1], x[2]))
print("last block: %d pieces; %d missing, %d jumps; one turn: %d characters" % (b[-1] - b[-2], sum(x[1] == "missing" for x in notes), sum(x[1] == "jump" for x in notes), n))
