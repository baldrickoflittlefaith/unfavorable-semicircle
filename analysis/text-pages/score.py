"""score.py OUTPUT: compare the text printed by read_poem.py with the corrected text, letter by letter (spaces ignored).
   python3 -B analysis/text-pages/score.py analysis/poem-page/read_poem.txt      (from the project folder)"""
import difflib, sys
want = [l.replace("[", "").replace("]", "").replace(" ", "") for l in open("analysis/poem/poem.txt", encoding="utf-8").read().split("\n") if l.strip()]
got = [l.replace(" ", "") for l in open(sys.argv[1], encoding="utf-8").read().rstrip("\n").split("\n")[-19:]]
same = 0
for n, (g, w) in enumerate(zip(got, want), 1):
    for op, a, b, c, d in difflib.SequenceMatcher(None, g, w, False).get_opcodes():
        if op == "equal": same += b - a
        else: print("line %d: printed %r, corrected %r, after %r" % (n, g[a:b], w[c:d], w[max(0, c - 8):c]))
print("%d of %d letters and punctuation marks as in the corrected text" % (same, sum(map(len, want))))
