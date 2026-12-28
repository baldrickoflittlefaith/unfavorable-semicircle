"""Tests 3d and 3e: does MOTH's second stretch run backwards after 361 s? Run: python3 -B moth_mirror.py"""
import sys, numpy as np
sys.path.insert(0, "analysis/mnat-round14"); from moth_turn import *
x = load(V["MOTH 0 WebM"], 6900.0, 679).astype(np.float64); C = .4928 + 361.4
for k in (0, 1): F_ = np.fft.rfft(x[:, k]); F_[:int(500 * len(x) / SR)] = 0; x[:, k] = np.fft.irfft(F_, len(x))
def seg(ch, a, d): return x[int(a * SR):int((a + d) * SR), ch]
def top(p, q):                                                             # p slid along q
    n = 1 << int(np.ceil(np.log2(len(q) + len(p)))); p = p - p.mean(); q = q - q.mean(); c = np.fft.irfft(np.fft.rfft(q, n) * np.conj(np.fft.rfft(p, n)), n)[:len(q) - len(p) + 1]; s = np.append(0, np.cumsum(q ** 2)); r = c / np.sqrt((p ** 2).sum() * np.maximum(s[len(p):] - s[:-len(p)], 1e-9)); j = int(np.abs(r).argmax()); return r[j], j
for a, b in ((0, 0), (1, 1), (0, 1), (1, 0)):
    print(f"channel {'left' if a == 0 else 'right'} before the turn, {'left' if b == 0 else 'right'} after:")
    for u in (10, 30, 60, 100, 150, 200, 250, 300):
        p = seg(a, C - u - 5, 5)[::-1]; r, j = top(p, seg(b, C + u - 1.5, 8)); turn = C - .4928 + (j / SR - 1.5) / 2; r1, _ = top(p[::-1], seg(b, C + u - 1.5, 8)); r2, _ = top(p, seg(b, C + abs(u - 20) - 1.5, 8)); print(f"  {u:3d} s from the turn: reversed {r:+.3f} (turning point {turn:.4f} s), not reversed {r1:+.3f}, 20 s off {r2:+.3f}")
