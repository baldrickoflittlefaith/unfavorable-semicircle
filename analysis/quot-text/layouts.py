"""Which layout, and what are the unseen characters?   PYTHON -B layouts.py VIDEO EMPTYFOLDER     Marks in CHECKS.txt. Controls marked OURS."""
import sys, os; sys.dont_write_bytecode = True
import subprocess
import numpy as np
from quot_text import q, fit, predict, align, text_of, UNIT, V, S
FS, T = 48000, 480; M = 15; PH = np.arange(0, T, 20)                       # 24 samples a value


def played(v, name):
    """OURS. Values at 100 a second -> 48,000, clipped -> the old encoder's second filter stage imitated -> Opus -> back."""
    n = len(v); pad = np.pad(v/128, 200, mode="edge"); X = np.fft.rfft(pad); Y = np.zeros(len(pad)*T//2+1, complex); Y[:len(X)] = X; x = np.clip(np.fft.irfft(Y, len(pad)*T)*T, -1, 1)[200*T:(200+n)*T]
    from scipy.signal import lfilter
    c = 4*3/FS; hp = lambda z, c: lfilter([1, -1], [1, -(1-c)], z)
    z = hp(hp(x, c), c); d = 6.3*3/FS; z = lfilter([1, -(1-d)], [1, -1+1e-9], z)   # two old stages, less the one that the new encoder adds
    p = f"{S}/{name}.opus"; subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(FS), "-ac", "1", "-i", "-", "-c:a", "libopus", "-b:a", "124k", p], input=(z*.5).astype("<f4").tobytes(), check=True)
    return q.load(p)[:n*T]*2


def design(n, use):
    """Rows: value index i and phase; the sample at i+phase/T is the sum of values i-M..i+M times the kernel."""
    return np.array([np.arange(i-M, i+M+1) for i in use])


def kernel(x, val, known, cut=.98, odd=None):
    """Fits, at each phase, the kernel and a slow drift. Returns kernel, drift and the miss on held-out seconds."""
    n = len(val); idx = np.arange(M, n-M-1); idx = idx[[known[i-M//2:i+M//2+1].all() for i in idx]]; vf = np.where(known, val, 60.)
    test = (idx//50) % 2 == 1; D = np.cos(np.pi*np.outer((idx+.5)/n, np.arange(0, 25))); H = []; R = []; B = []
    A = np.c_[vf[design(n, idx)], D*100]
    for ph in PH:
        z = x[idx*T+ph]*128; ok = z < cut*128
        w = lambda m: np.linalg.solve(A[m].T@A[m]+np.eye(A.shape[1])*3., A[m].T@z[m])
        b = w(ok & ~test); R.append((z-A@b)[ok & test]); b = w(ok); H.append(b[:2*M+1]); B.append(b[2*M+1:])
    return np.array(H), np.array(B), np.concatenate(R)


def solve(x, H, B, n, cut=.98):
    """Every value from all unclipped samples, given the kernel."""
    A = np.zeros((n, n)); r = np.zeros(n); D = 100*np.cos(np.pi*np.outer((np.arange(n)+.5)/n, np.arange(0, 25)))
    for a, ph in enumerate(PH):
        z = x[np.arange(n)*T+ph]*128; ok = z < cut*128; G = np.zeros((n, n))
        for m in range(2*M+1): i = np.arange(n); j = i-M+m; g = (j >= 0) & (j < n); G[i[g], j[g]] = H[a, m]
        G = G[ok]; A += G.T@G; r += G.T@(z-D@B[a])[ok]
    return np.linalg.solve(A+np.eye(n)*1e-3, r+1e-3*60)


def groups(s, val, base, good):
    """Mean of value minus seen code, by seen character and the character before it in the text."""
    out = {}
    for j in np.flatnonzero(good): k = (s[4*j+3], s[4*j+2]); out.setdefault(k, []).append(val[j]-ord(k[0]))
    return out


def study(x, s, known, name):
    n = len(known); res = {}
    for lay in ("LE", "BE", "8"):
        p = predict(s, lay); p = np.where(np.isnan(p), 60, p); H, B, R = kernel(x, p, known); R = R[np.abs(R) < 5]; res[lay] = (np.sqrt((R**2).mean()), H, B, p)
    print(f"{name}: miss left over", {k: round(float(a[0]), 4) for k, a in res.items()}); return res


if __name__ == "__main__":
    x = q.hold_tops(q.undo_filter(q.load(V)))[0]; v = x[::T]*128; n = len(v); c, _, s, pr, r, off = fit(v)
    bad = ~(np.abs(r) < 1.3); known = ~bad
    for a, b in ((0, 5), (13, 16), (70, 77), (188, 197), (598, 610), (1016, 1021)): known[a:b] = False
    known &= np.array([s[4*j+3] != "?" and s[4*j+2] != "?" for j in range(n)]); print("values used:", known.sum(), "of", n)
    res = study(x, s, known, "QUOT")
    np.savez(S+"/study.npz", s=s, known=known, x=x, H=res["LE"][1], B=res["LE"][2])
    clean = UNIT  # controls: the same text with ? replaced
    t = s.replace("?", "x")
    for lay in ("LE", "BE", "8"):
        z = q.hold_tops(q.undo_filter(played(np.nan_to_num(predict(t, lay), nan=60), "ctl"+lay)), .96)[0]; study(z, t, known, f"OURS, {lay}")
