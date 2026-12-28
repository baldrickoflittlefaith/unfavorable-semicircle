"""Check J. python3 -I joins.py BANK.npz 574016.mp4"""
import sys, subprocess, numpy as np
R = 44100; x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", sys.argv[2], "-vn", "-ac", "1", "-ar", str(R), "-f", "s16le", "-"], capture_output=True).stdout, np.int16).astype(float)
b = np.load(sys.argv[1])["bank"].astype(float); order = [36, 45, 51, 52, 95, 26, 71, 48, 6]; pos = []
N = 1 << 21; X = np.fft.rfft(x, N); c = np.r_[0, np.cumsum(x**2)]; A, T = int(.3*R), int(1.7*R)
for s in order:
    t = b[s-1][A:A+T]; r = np.fft.irfft(X * np.conj(np.fft.rfft(t, N)), N)[:len(x)-T] / (np.sqrt(c[T:len(x)] - c[:len(x)-T] + 1) * np.linalg.norm(t)); k = int(r.argmax()); pos.append(k - A); print("sound", s, "at %.4f s" % ((k - A) / R), "score %.3f" % r[k])
def extent(s, k):      # how far, before and after its middle, the sound and the video stay the same (10 ms steps, difference under a fifth)
    v = b[s-1]; h = R // 100; ok = []
    for a in range(0, len(v) - h, h):
        u = x[k+a:k+a+h] if k + a >= 0 else np.zeros(0); ok.append(len(u) == h and np.abs(u - v[a:a+h]).mean() < .2 * np.abs(u).mean() + 20 and np.abs(u).max() > 30)
    m = len(ok) // 2; lo = m; hi = m
    while lo > 0 and sum(ok[max(0, lo-3):lo]) >= 1: lo -= 1
    while hi < len(ok) and sum(ok[hi:hi+3]) >= 1: hi += 1
    return (k + lo*h) / R, (k + hi*h) / R
X2 = [extent(s, k) for s, k in zip(order, pos)]
for s, (a, e) in zip(order, X2): print("sound", s, "is the same as the video from %.2f to %.2f s, %.2f s long" % (a, e, e - a))
print("from the end of one to the start of the next, s:", [round(X2[k+1][0] - X2[k][1], 2) for k in range(8)]); d = np.diff([q[0] for q in X2])
cut = [(X2[k][1] + X2[k+1][0]) / 2 for k in range(8)]
r2 = R // 4; y = x[:len(x)//4*4].reshape(-1, 4).mean(1)
def err(y):
    P = 32; e = np.zeros(len(y)); H = r2 // 10
    for s in range(P + H, len(y) - H, H):      # coefficients from the 0.1 s before, used on the next 0.1 s
        z = y[s-H-P:s]; M = np.lib.stride_tricks.sliding_window_view(z[:-1], P); w = np.linalg.solve(M.T @ M + (1e-3 * np.trace(M.T @ M) / P + 1) * np.eye(P), M.T @ z[P:])
        Q = np.lib.stride_tricks.sliding_window_view(y[s-P:s+H-1], P); f = y[s:s+H] - Q @ w; e[s:s+H] = f**2
    g = np.convolve(e, np.ones(r2//200) / (r2//200), "same"); q = np.convolve(y**2, np.ones(r2//10) / (r2//10), "same") + 100; return g / q
def ranks(y, joins, name):
    g = err(y); w = int(.04 * r2); m = np.array([g[max(0, i-w):i+w].max() for i in range(r2//4, int(joins[-1] + 1.8*r2), w)]); v = np.array([g[int(j)-w:int(j)+w].max() for j in joins])
    q = [(m < a).mean() * 100 for a in v]; print(name, "rank of each join among all places, %:", np.round(q).astype(int).tolist(), "| middle %.0f" % np.median(q), "| in the worst 5%%: %d of %d" % (sum(a >= 95 for a in q), len(q)))
J = [q * r2 for q in cut]; E9 = [int(X2[0][0]*r2)] + [int(j) for j in J] + [int(X2[-1][1]*r2)]; ranks(y, J, "574016 as it is:")
rng = np.random.default_rng(3); P = [y[E9[k]:E9[k+1]] for k in range(9)]
for t in range(5):
    o = rng.permutation(9); z = np.concatenate([P[i] for i in o]); ranks(z, np.cumsum([len(P[i]) for i in o])[:-1], f"wrong order {(o+1).tolist()}:")
