"""The two later additions of CHECKS.txt. Run from the project folder as the others: ... python -B analysis/skill-share/later.py > analysis/skill-share/later.txt"""
import sys; sys.path.insert(0, "analysis/skill-share")
import glob, numpy as np
import shapes as s, envelope as v
print("a. score of season 11 (file order, brightest 100) at every row length, 7 rows, 5 x 7 font")
def at(m, w): g = np.zeros(7 * w); q = m[:7 * w]; g[:len(q)] = q; return s.score(g.reshape(7, w), s.glyph5)
W = list(range(40, 101)); m = s.bright(s.FILE); z = np.array([at(m, w) for w in W]); o = np.argsort(-z)
print("  best:", ", ".join(f"{W[i]} ({z[i]:.3f})" for i in o[:8]), "; 58 is number", int(np.flatnonzero(np.array(W)[o] == 58)[0]) + 1, "of", len(W))
b = np.array([max(at(q, w) for w in range(50, 67)) for q in (m[s.pieces(s.N)] for _ in range(300))]); print(f"  best of the lengths 50 to 66: season 11 {max(z[10:27]):.3f}, copies in shuffled pieces: middle {np.median(b):.3f}, as high in {np.mean(b >= max(z[10:27])):.3f} of 300")
print("b. DELOCK"); D, fs = v.sound(glob.glob("one-offs/first-channel/*DELOCK*")[0]); D = D[:, :1].repeat(2, 1); t = np.arange(len(D))[:, None] / fs
v.BANDS = ((80, 300), (20, 15000)); v.report("DELOCK, bass and whole sound", D, fs); v.BANDS = ((300, 1000), (1000, 3000), (3000, 8000))
for q in (.03, .04): v.report(f"DELOCK, {100 * q:.0f}% at 67 Hz", D * (1 + q * np.sin(2 * np.pi * 67 * t)), fs, 66, 68, 56, 78)
