"""make_blocks.py : blocks.png (the 23 files as played and by number) and blocks-rule.png (where each file begins, against the rule of 250). Reads join_order.txt. Run from the project folder."""
import re, sys, colorsys
sys.path[:0] = ["analysis/shorter-pages"]; import kit as k
O = "analysis/holdout-page/"
order = sorted(range(23), key=str); col = lambda n: tuple(int(255 * v) for v in colorsys.hsv_to_rgb(.07 + .55 * n / 22, .75, .95))
im, d = k.sheet(500); w, x0 = 42, 17
def row(y, seq):
    for i, n in enumerate(seq):
        x = x0 + i * w; d.rectangle([x, y, x + w - 2, y + 60], fill=col(n)); d.text((x + w / 2 - 1, y + 43), str(n), font=k.font(33), fill="#0c0c0c", anchor="ms")
k.words(d, x0, 44, "As played, from left to right", n=36); row(62, order)
for i, n in enumerate(order): d.line([x0 + i * w + 20, 126, x0 + n * w + 20, 372], fill=col(n), width=4)
row(376, range(23)); k.words(d, x0, 484, "In the order of the text", n=36); im.save(O + "blocks.png", optimize=True)

start = [int(m[1]) for m in re.finditer(r"^ +\d+ +(\d+) +\d+ +\d+   [+-]\d+$", open(O + "join_order.txt").read(), re.M)]; assert len(start) == 23
ns = {}; import io, contextlib
with contextlib.redirect_stdout(io.StringIO()): sys.argv = ["x"]; exec(open(O + "rebuild_holdout.py").read(), ns)
heard = lambda t: sum(c not in ",.\n" for c in t); rule = [heard(ns["stored"][:250 * n]) for n in range(23)]
assert rule == start, (rule, start)
im, d = k.sheet(620); X = lambda n: 110 + n * 39; Y = lambda v: 290 - v * 90
k.words(d, 17, 44, "First character of each file, less 240 × its number", n=36)
for v in range(-2, 3): d.line([95, Y(v), 985, Y(v)], fill="#3a3a3a", width=2); k.words(d, 80, Y(v) + 12, ("+" if v > 0 else "−" if v < 0 else "") + str(abs(v)), k.DIM, 34, "rs")
d.line([(X(n), Y(rule[n] - 240 * n)) for n in range(23)], fill=k.ORANGE, width=5)
for n in range(23): k.ring(d, X(n), Y(start[n] - 240 * n), 11, k.BLUE, 5)
for n in (0, 5, 10, 15, 20): k.words(d, X(n), 525, str(n), k.DIM, 34, "ms")
k.words(d, 110, 595, "Rings: measured", k.BLUE, 36); k.words(d, 480, 595, "Line: files of 250", k.ORANGE, 36)
im.save(O + "blocks-rule.png", optimize=True); print("measured and rule agree at", sum(a == b for a, b in zip(rule, start)), "of 23 starts")
