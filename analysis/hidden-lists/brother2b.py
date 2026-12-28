"""BROTHER 2b alone, with its repeated frames taken out (23 made, 30 shown): is the line at 1/6 still there?"""
from lists import raw, C, undo
from coherent import base, step, look
x = raw(C + "series/brother-2b.rgb"); y = undo(x, 23)[0]
for n, v in (("as saved", x), ("without repeats", y)):
    for s in ("rgb", "light"): print(n, len(v), s, [(m, round(float(p), 1), round(float(c), 1)) for m, p, c in look(step(base(v)[s], 1)[0], 1.)])
