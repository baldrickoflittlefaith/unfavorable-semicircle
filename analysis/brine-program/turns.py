"""turns.py DIR: how fast the addresses rise, from the middle byte alone: it turns once every 65,536 bytes. In windows of 400 rows, the number of turns a row that fits best (0.0005 to 0.02), and the chance level from shuffled rows. The sum of the turns is the size of the code in units of 65,536, and must agree with the rise of the high byte."""
import sys, numpy as np
T = np.load(sys.argv[1]+"/table.npy").astype(float); T = np.r_[T[700:43995], T[43995:43995+8720]]; rng = np.random.default_rng(0); n = 400
fs = np.arange(.0003, .02, .0001); E = np.exp(-2j*np.pi*fs[:, None]*np.arange(n)); S = []
for a in range(0, len(T)-n+1, n):
    m = (T[a:a+n, 1]+np.r_[T[a, 5], T[a:a+n-1, 5]])/2; z = np.exp(2j*np.pi*m/256); p = abs(E@z)/n; s = max(abs(E@z[rng.permutation(n)]).max()/n for _ in range(5)); k = int(np.argmax(p)); S.append((a, fs[k], p[k], s))
S = np.array(S); print("windows", len(S), "over chance", int((S[:, 2] > S[:, 3]).sum()), "strength", np.median(S[:, 2]).round(2), "chance", np.median(S[:, 3]).round(2)); print("turns a row, middle", np.median(S[:, 1]).round(5), "total turns", round((S[:, 1]*n).sum(), 1), "in", len(S)*n, "rows; code bytes a row", round(float((S[:, 1]*n).sum()*65536/len(S)/n), 1))
for k in range(0, len(S), 10): q = S[k:k+10]; print(int(q[0, 0]), "turns", round((q[:, 1]*n).sum(), 1), "high byte rises", round(float(np.median(T[int(q[-1, 0]):int(q[-1, 0])+n, 2])-np.median(T[int(q[0, 0]):int(q[0, 0])+n, 2]))/9*10, 1))
