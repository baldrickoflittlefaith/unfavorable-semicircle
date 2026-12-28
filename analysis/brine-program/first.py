"""first.py DIR: the absolute address of the first function. levels.py again, but the RISE of the high byte is now fixed by the turns of the middle byte (turns.py), so only its start h0 is open. Error left for each h0, with the means of all windows; and halves of the table apart."""
import sys, numpy as np, scipy.optimize as so
D = sys.argv[1]; T = np.load(D+"/table.npy").astype(float); T = np.r_[T[700:43995], T[43995:43995+8720]]; n = 400; fs = np.arange(.0003, .02, .0001); E = np.exp(-2j*np.pi*fs[:, None]*np.arange(n)); turn = [0]
for a in range(0, len(T)-n+1, n): m = (T[a:a+n, 1]+np.r_[T[a, 5], T[a:a+n-1, 5]])/2; turn.append(turn[-1]+n*fs[np.argmax(abs(E@np.exp(2j*np.pi*m/256)))])
at = lambda row: np.interp(row, np.arange(len(turn))*n, turn); W = []; pos = []; N = 900
for nm, a0, a1, base in (("BRINE_3", 31800, 74900, -31700), ("BRINE_0", 100, 8500, 43295)):
    v = np.load(f"{D}/{nm}.npy").astype(float)
    for a in range(a0, a1-N+1, N): q = v[1+12*a:1+12*(a+N)].reshape(-1, 12); W.append(np.fft.rfft(q.mean(0))[1:6]); pos.append(base+a+N/2)
W = np.array(W); pos = np.array(pos); rise = at(pos); e = np.array([np.exp(-2j*np.pi*np.arange(1, 6)*k/12) for k in range(12)])
def cost(h0, idx, low=120.):
    w = W[idx]; h = h0+rise[idx]; base = low*(e[0]+e[4])+127.5*(e[1]+e[5])+(low+6)*e[8]+h[:, None]*(e[2]+e[6]); u = np.tile([127., 180.], (len(w), 1)); g = np.ones(5)*70+0j
    for _ in range(300):
        p = base+u[:, :1]*e[9]+u[:, 1:]*e[10]; g = (p.conj()*w).sum(0)/(abs(p)**2).sum(0); r = w/g-base; A = np.c_[np.r_[e[9].real, e[9].imag], np.r_[e[10].real, e[10].imag]]; u = np.linalg.lstsq(A, np.c_[r.real, r.imag].T, rcond=None)[0].T
    return np.sqrt((abs(w/g-base-u[:, :1]*e[9]-u[:, 1:]*e[10])**2).mean()), u, g
al = np.arange(len(W)); print("total turns", round(turn[-1], 1))
for h0 in range(0, 111, 5): c = [cost(h0, i) for i in (al, al[:len(al)//2], al[len(al)//2:])]; print("h0", h0, "left over", [round(float(x[0]), 2) for x in c], "unwind middle, high (mean)", c[0][1].mean(0).round(0).tolist(), "first, last high", c[0][1][[0, 1, 2, -3, -2, -1], 1].round(0).tolist())
