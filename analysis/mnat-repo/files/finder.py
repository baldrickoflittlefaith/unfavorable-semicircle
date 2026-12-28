"""finder.py : does the season 15 noise of 809259, 382901 and 155228 (one sound) spell FindInBlueprintManager on its right side, as mnat states (1,896 to 1,979 times, 1.29 to 7.61 s)?
In a Blueprint's search index every letter takes two bytes, the letter and a 0, so in a stereo sound of one byte a value one side holds the letters and the other zeros.
Set before the run. The 22 letters, as heights (byte - 128)/128, on every place of each side. A place counts at a likeness of 0.9. PASS: over 1,000 places on one side and at most 1% as many
for the best of 2,000 other orders of the same letters; the left side and the sound backwards none. Rival: another text of 22 letters with the same shape. Five other engine words of 22 letters or more, cut to 22, are laid on too."""
from common import *
TMP = "/tmp/ufsc_finder.npz"
import pickle
from numpy.lib.stride_tricks import sliding_window_view as W
d = pickle.load(open(ROOT + "/analysis/season15/inputs/noise.pkl", "rb"))
a = [v for k, v in d.items() if k.startswith("8f9439bb")][0]["a"].astype(np.float32)
word = np.frombuffer(b"FindInBlueprintManager", np.uint8).astype(float)
def z(v): v = v - v.mean(-1, keepdims=True); return v / np.maximum(np.sqrt((v * v).sum(-1, keepdims=True)), 1e-6)
def low(v, cut=15800 / 22050):                       # the videos hold nothing above about 15.8 kHz, so the letters are given the same limit (added after a first run without it found none)
    n = v.shape[-1]; F = np.sinc(cut * (np.arange(n)[:, None] - np.arange(n)[None])) * cut; F = F / F.sum(1, keepdims=True); return v @ F.T
def windows(y): return z(W(y, len(word)).astype(np.float32))
R, L = windows(a[:, 1]), windows(a[:, 0]); T = z(low(word[None]))[0].astype(np.float32)
def places(s, m=.9):
    i = np.nonzero(s >= m)[0]; out = []
    for k in i:
        if out and k - out[-1] < 11:
            if s[k] > s[out[-1]]: out[-1] = k
        else: out.append(k)
    return np.array(out, int)
s = R @ T; print('best on the right', round(float(s.max()),3), 'left', round(float((L @ T).max()),3)); pl = places(s); print(f"right: {len(pl)} places at 0.9 or more, best {s.max():.3f}, from {pl[0] / 44100:.2f} to {pl[-1] / 44100:.2f} s; at 0.8 or more {len(places(s, .8))}")
print(f"left: {len(places(L @ T))}; right backwards: {len(places(windows(a[::-1, 1]) @ T))}")
rng = np.random.default_rng(2); near = np.zeros(len(R), bool)
n = [0]; best = 0
for k in range(2000):
    q = z(low(word[rng.permutation(22)][None]))[0].astype(np.float32); c = R[::1] @ q if k < 200 else R[pl] @ q; n.append(len(places(c))); best = max(best, float(c.max()))
print(f"2,000 other orders of the letters (200 on the whole side, the rest on the places found): most places {max(n)}, best likeness {best:.3f}")
for w in ("SimpleConstructionScript", "BlueprintGeneratedClass", "EdGraphPin_LinkedToNodes", "UserConstructionScriptXX", "K2Node_FunctionEntryNode"):
    c = R @ z(low(np.frombuffer(w.encode()[:22], np.uint8).astype(float)[None]))[0].astype(np.float32); print("  other word", w[:22], len(places(c)), round(float(c.max()), 3))
g = np.diff(pl); v, c = np.unique(g, return_counts=True); o = np.argsort(-c)[:6]; print("distance from one to the next, in values of one side:", [(int(v[k]), int(c[k])) for k in o])
m = np.array([a[p - 30:p + 40] for p in pl if p > 30 and p + 40 < len(a)]); mm = m.mean(0) * 128 + 128; sd = m.std(0) * 128
print("average height as byte, right side, from 14 before the word:", np.round(mm[16:56, 1]).astype(int).tolist()); print("spread:", np.round(sd[16:56, 1]).astype(int).tolist())
print("left side:", np.round(mm[16:56, 0]).astype(int).tolist()); print("spread:", np.round(sd[16:56, 0]).astype(int).tolist())

# Second way, without the word (written after the first way had given only 46 places at 0.9: single letters are too blurred for that mark): the 36 values of the right side that return most often are
# sought from the sound alone (a first run with 64 values ran two texts together), averaged, and only then the word and 20,000 other orders of its letters are laid on the average.
n = 36; y = a[:, 1]; Z = z(W(y, n).astype(np.float32)); best = (0,)
for k in range(44100, len(Z) - n, 1511):
    c = int((Z @ Z[k] >= .9).sum())
    if c > best[0]: best = (c, k)
m = Z[best[1]]
for _ in range(6): q = places(Z @ m, .9); m = z(np.array([y[p:p + n] for p in q]).mean(0)[None])[0].astype(np.float32)
A = np.array([y[p:p + n] for p in q]).mean(0) * 128 + 128
print(f"blind: the commonest stretch of 36 values returns {len(q)} times, from {q[0] / 44100:.2f} to {q[-1] / 44100:.2f} s")
c = [corr(A[i:i + 22], low(word)) for i in range(n - 21)]; i = int(np.argmax(c)); sh = [max(corr(A[j:j + 22], w) for j in range(n - 21)) for w in (low(word[rng.permutation(22)]) for _ in range(20000))]
print(f"the word on this average: likeness {c[i]:.3f}, off by {np.sqrt(((A[i:i+22] - low(word)) ** 2).mean()):.1f} of 255 on average; best of 20,000 other orders at any place {max(sh):.3f}")
print("average before the word (12 values):", np.round(A[max(0, i - 12):i]).astype(int).tolist(), "after:", np.round(A[i + 22:i + 30]).astype(int).tolist())
print("the word's bytes :", word.astype(int).tolist()); print("average measured :", np.round(A[i:i + 22]).astype(int).tolist())
w0 = q + i; C = np.array([[y[p + o] * 128 + 128 for o in range(-24, 0)] for p in w0 if p > 24]); up = [(float((np.sign(C[5:, o] - C[:-5, o]) > 0).mean()), o - 24) for o in range(24)]
print("places before the word whose value rises over 5 copies, share and distance:", sorted(up)[::-1][:4], "| chance about 0.5")
# The same with purer sets: only copies closer to the average are kept. The word plays no part in this choice; all four marks are printed.
for mark in (.92, .94, .95, .96):
    q2 = places(Z @ m, mark); B = np.array([y[p:p + n] for p in q2]).mean(0) * 128 + 128; e = lambda w: min(float(np.sqrt(((B[j:j + 22] - w) ** 2).mean())) for j in range(n - 21))
    sh = np.array([e(low(word[rng.permutation(22)])) for _ in range(5000)]); w0 = q2 + i
    C = np.array([[y[p + o] * 128 + 128 for o in range(-24, 0)] for p in w0 if p > 24]); odd, even = C[1::2], C[::2]
    U = lambda D: ((D[3:] - D[:-3]) > 0).mean(0); o = int(np.argmax(U(odd))); r = [U(even[rng.permutation(len(even))])[o] for _ in range(1000)]
    print(f"mark {mark}: {len(q2)} copies, {q2[0] / 44100:.2f} to {q2[-1] / 44100:.2f} s; word off by {e(low(word)):.2f} of 255, likeness {max(corr(B[j:j+22], low(word)) for j in range(n-21)):.3f}; best of 5,000 other orders off by {sh.min():.2f}; "
          f"climbing place chosen on odd copies {o - 24}, on even copies {U(even)[o]:.3f} rising, best of 1,000 mixed orders {max(r):.3f}")
np.savez(TMP, A=A, i=i, word=word, w0=w0)
