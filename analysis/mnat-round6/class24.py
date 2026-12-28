"""class24.py STRANDS PUB S.pkl : the class of 24 letters in strands 3 and 5. CHECKS.txt, step 3"""
import sys, pickle, numpy as np, itertools
S = pickle.load(open(sys.argv[3], "rb")); r = np.random.default_rng(3)
def err(y, C): C = np.atleast_2d(C); d = y - C; b = np.clip(d.mean(1), -3, 3); return np.sqrt(((d - b[:, None]) ** 2).mean(1))
A = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789_"; Y = []
for n, a0 in ((3, 624), (5, 843)):
    d = S[n]; y = d["y"]; T = np.array(list(b"Character_C"), float); a = min(range(a0 - 6, a0 + 7), key=lambda a: err(y[a + 13:a + 24], T)[0]); z = y[a:a + 24]; Y.append((z, d["sg"])); print("strand", n, "place", a, "(round 5: %d)" % a0, "sigma %.2f" % d["sg"], "| in front:", np.round(y[a - 5:a], 1).tolist(), "behind", np.round(y[a + 24:a + 26], 1).tolist())
Y.append((sum(z / s ** 2 for z, s in Y) / sum(s ** -2 for _, s in Y), (sum(s ** -2 for _, s in Y)) ** -.5))
for lab, (z, s) in zip(("strand 3", "strand 5", "average"), Y):
    for w in (b"FirstPersonCharacter_C", b"ThirdPersonCharacter_C", b"Character_C"):
        t = np.array(list(w), float); u = z[24 - len(w):]; e = err(u, t)[0]; o = err(u, np.array([r.permutation(t) for _ in range(20000)])); print("%-9s %-24s error %.2f = %.2f sigma; best of 20,000 orders %.2f, as good %d" % (lab, w.decode(), e, e / s, o.min(), (o <= e).sum()))
if len(sys.argv) > 4:
    z, s = Y[-1]; b = np.clip((z[2:] - np.array(list(b"FirstPersonCharacter_C"))).mean(), -3, 3); L = sorted(((-.5 * (((z[0] - b - ord(p)) / s) ** 2 + ((z[1] - b - ord(q)) / s) ** 2), p + q) for p, q in itertools.product(A, A)), reverse=True); print("pairs in front, log share against the best:", [(q, round(v - L[0][0], 1)) for v, q in L[:6]], "| My:", round(next(v for v, q in L if q == "My") - L[0][0], 1))
