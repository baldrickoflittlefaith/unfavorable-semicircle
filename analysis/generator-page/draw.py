"""draw.py : the two drawings about .NET's random generator. Run in the project folder with matplotlib and Pillow: PYTHON -B analysis/generator-page/draw.py
nil-rule.png: the first 60 characters of NIL as transcribed, and how places 0 and 21 give place 55. depth-order.png: DEPTH's 101 files in the order of their numbers, from depth_order.tsv."""
import csv, sys; sys.path[:0] = ["analysis/shorter-pages", "analysis/generator-page"]
import kit; from kit import *; from make import inner, M, A
kit.O = "analysis/generator-page/"
def words(d, x, y, t, c=INK, n=36, a="ls"): d.text((x, y), t, font=font(n), fill=c, anchor=a)
t = open("transcripts/nil.txt").read().split(); t = "".join(t)[:60]; r = inner(205360484, 60); u = [x / M for x in r]; assert all(A[int(x * 36)] == c for x, c in zip(u, t) if c != "-")
C = {0: ORANGE, 21: BLUE, 55: GREEN}
im, d = sheet(860); W, H, X, Y = 78, 82, 32, 20
for i, c in enumerate(t):
    x, y = X + i % 12 * W, Y + i // 12 * H
    d.rectangle([x + 3, y + 3, x + W - 4, y + H - 4], fill="#1d1d1d", outline=C.get(i, "#333333"), width=7 if i in C else 1)
    words(d, x + W // 2, y + H // 2, c, C.get(i, INK), 44, "mm")
y = Y + 5 * H + 60
for i in (0, 21, 55):
    words(d, 32, y, f"Place {i}", C[i], 38); words(d, 230, y, t[i], C[i], 38)
    words(d, 300, y, f"{u[i]:.4f}" if i != 55 else f"{u[0]:.4f} − {u[21]:.4f} = {u[0] - u[21]:.4f}".replace("-0", "−0"), C[i], 38); y += 62
words(d, 300, y, f"below 0, so add 1: {u[55]:.4f}", GREEN, 38); y += 62
words(d, 300, y, f"{u[55]:.4f} × 36 = {u[55] * 36:.2f}: file 10, the A", GREEN, 38); y += 70
words(d, 32, y, "55 places back minus 34 places back", INK, 38); save(im, "nil-rule.png")

P = [x["piece"] for x in csv.DictReader(open("analysis/mnat-round3/depth_order.tsv"), delimiter="\t")]
runs = ["36 45 51 52 95 26 71 48 6 1", "18 82 30 97 13 68", "76 54 39 34", "56 64 38 60 50", "11 47"]; nxt = {(a, b) for s in runs for a, b in zip(s.split(), s.split()[1:])}; known = {p for s in runs for p in s.split()}
im, d = sheet(1050); W, H, X, Y = 84, 76, 140, 16; got = 0
for i, p in enumerate(P):
    x, y = X + i % 10 * W, Y + i // 10 * H
    if i % 10 == 0: words(d, X - 24, y + H // 2 + 13, str(i), DIM, 36, "rs")
    if i + 1 < len(P) and (p, P[i + 1]) in nxt:
        got += 1
        if i % 10 < 9: d.rectangle([x + W - 10, y + 22, x + W + 10, y + H - 23], fill=GREEN)
        else: d.rectangle([x + W - 10, y + 22, x + W + 14, y + H - 23], fill=GREEN); d.rectangle([X - 14, y + H + 22, X + 10, y + 2 * H - 23], fill=GREEN)
for i, p in enumerate(P):
    x, y = X + i % 10 * W, Y + i // 10 * H; s = p == "silence"; k = p in known
    d.rectangle([x + 5, y + 5, x + W - 6, y + H - 6], fill="#14513c" if k else BG if s else "#262626", outline=ORANGE if p in ("36", "37") else GREEN if k else "#555555", width=6 if p in ("36", "37") else 2)
    if not s: d.text((x + W // 2, y + H // 2), p, font=font(38), fill=INK, anchor="mm")
y = Y + 11 * H + 50
d.rectangle([32, y - 30, 72, y + 4], fill="#14513c", outline=GREEN, width=2); words(d, 90, y, "Joined: neighbors known before", INK, 36); y += 54
d.rectangle([32, y - 30, 72, y + 4], outline=ORANGE, width=6); words(d, 90, y, "Holds a part of the handshake", INK, 36); y += 54
d.rectangle([32, y - 30, 72, y + 4], outline="#555555", width=2); words(d, 90, y, "Silence", INK, 36)
print("known neighbors drawn side by side:", got, "of", len(nxt)); save(im, "depth-order.png")
