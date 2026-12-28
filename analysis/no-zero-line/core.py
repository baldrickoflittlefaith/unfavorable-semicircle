"""core.py: finds whole-number differences between characters in a sound without a zero line. Method and marks in CHECKS.txt."""
import subprocess, numpy as np, scipy.fft as sf
W = [(1, -1), (1, 0, -1), (1, 1, -1, -1), (1, 2, 0, -2, -1)]; STEP = 1/128; BIN = STEP/10; M = 8192; BL = 64
J0, J1 = int(M*BIN/(1.1*STEP)), int(M*BIN/(.25*STEP))+1


def load(f, ch=0, sr=None, args=()):
    sr = sr or 44100
    q = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", *args, "-i", str(f), "-map", "0:a:0", "-af", f"pan=mono|c0=c{ch}", "-ar", str(sr), "-f", "f32le", "-"], capture_output=True, check=True, stdin=subprocess.DEVNULL)
    return np.frombuffer(q.stdout, "<f4").astype(float)


def undo(y, stages, sr=48000):
    """exact inverse of the Opus encoder's filter: 2 stages of the old version, 1 of the new"""
    c = (4 if stages == 2 else 6.3)*3/sr
    for _ in range(stages): y = y+c*np.r_[0, np.cumsum(y)[:-1]]
    return y


def windows(x, sr, sec, n=6):
    """starts of the liveliest windows: spread of the wave above 3 Hz"""
    L = int(sec*sr)
    if len(x) <= L: return [0]
    k = sr//100; e = x[:len(x)//k*k].reshape(-1, k).mean(1); s = np.convolve(np.pad(e, 16, mode="edge"), np.ones(33)/33, "valid"); d = (e-s)**2
    c = np.r_[0, np.cumsum(d)]; l = L//k; a = np.arange(0, len(d)-l+1, l//2); v = c[a+l]-c[a]; out = []
    for i in a[np.argsort(-v)]:
        if all(abs(i-j) >= l for j in out): out.append(int(i))
        if len(out) == n: break
    return [i*k for i in out]


def top_pitch(x, sr):
    f = np.fft.rfftfreq(len(x), 1/sr); p = np.abs(sf.rfft((x-x.mean())*np.hanning(len(x))))**2; p[f < 2] = 0; c = np.cumsum(p)
    return float(f[np.searchsorted(c, .995*c[-1])])


def sums(V, w):
    n = V.shape[1]-len(w)+1; return sum(c*V[:, i:i+n] for i, c in enumerate(w) if c)


def blocks(n, l, part):
    """places whose whole sum lies in blocks of one part"""
    k = np.arange(n); return np.flatnonzero((k//BL % 2 == part) & ((k+l-1)//BL == k//BL))


def sieve(S):
    """S (places, sums): best step for each place. A sum that comes c times has the weight root c."""
    q = np.round(S/BIN).astype(np.int64) % M; q[np.abs(S) < 1.5*STEP] = M; r = np.arange(len(S))[:, None]*(M+1); H = np.bincount((q+r).ravel(), minlength=len(S)*(M+1)).reshape(len(S), M+1)[:, :M].astype("f4")
    F = sf.rfft(np.sqrt(H), axis=1).real[:, J0:J1+1]; F = F/np.sqrt(np.maximum(H.sum(1), 1)/2)[:, None]; j = F.argmax(1); return F[np.arange(len(S)), j], M*BIN/(J0+j)


def groups(v, w, a):
    """number of the group of characters at each place of a: differences to the first one, in fours of a step"""
    d = np.stack([np.round((v[a+j]-v[a])/STEP/4) for j in range(1, len(w))], 1).astype(int); return np.unique(d, axis=0, return_inverse=True)[1].ravel()


def score(s, u, i):
    """s sums, u step, i group of each. Each group counts once."""
    k = np.round(s/u).astype(int); g = np.abs(k) >= 2
    if not g.any(): return 0., 0, 0.
    i = np.unique(i.astype(np.int64)*100003+k, return_inverse=True)[1].ravel()      # and the same whole sum
    c = np.bincount(i[g], np.cos(2*np.pi*s[g]/u)); n = np.bincount(i[g]); c = c[n > 0]/n[n > 0]; q = len(np.unique(k[g]))
    return (float(c.sum()/np.sqrt(len(c)/2)) if q >= 12 else 0.), len(c), float(c.mean())


def best(V, ws, tag, keep):
    for w in ws:
        S = sums(V, w); a = blocks(S.shape[1], len(w), 0)
        if len(a) < 40: continue
        z, u = sieve(S[:, a])
        for p in np.argsort(-z)[:2]: keep.append((float(z[p]), tag, w, V[p].copy(), int(p), float(u[p])))
    keep.sort(key=lambda t: -t[0]); del keep[40:]


def judge(keep):
    out = (-9.,)
    for z, tag, w, v, p, u in keep:
        s = sums(v[None], w)[0]; a, b = (blocks(len(s), len(w), q) for q in (0, 1)); ga, gb = groups(v, w, a), groups(v, w, b); us = u*np.linspace(.997, 1.003, 61); t = [score(s[a], q, ga)[0] for q in us]; i = int(np.argmax(t))
        if t[i] > out[0]: out = (t[i], score(s[b], us[i], gb), tag, w, p, us[i]/STEP)
    return out


def smooth(x, sr, keep):
    hi = top_pitch(x, sr); L = len(x)
    for r in range(max(40, int(np.ceil(2*hi))), min(1000, int(2*hi/.8))+1):
        n = min(int(L/sr*r), 6000); m = int(round(n*sr/r)); y = x[:m]; n = m*r/sr
        N = int(round(n))
        if N < 150: continue
        # exact places: spectrum of the window, resampled to 256 places a character
        a = np.linspace(y[0], y[-1], m); F = sf.rfft(y-a); P = sf.irfft(F[:min(len(F), N*128)], N*256)*(N*256/m); t = np.arange(N*256)/256*sr*(n/N)/r; P = P+np.interp(t, np.arange(m), a)
        best(P.reshape(N, 256).T[:, 4:-4].astype("f4"), W, ("smooth", float(r)), keep)
    return hi


FINE = np.unique(np.r_[15*1.0002**np.arange(int(np.log(40/15)/np.log(1.0002))+1), np.arange(40, 1001)])


def line(c, a): i = a.astype(np.int64); return c[i]+(a-i)*(c[i+1]-c[i])


def hard(x, sr, keep):
    c = np.r_[0, np.cumsum(x)]; L = len(x)
    for r in FINE:
        s = sr/r; N = min(int(L/s)-2, 6000)
        if N < 150: continue
        a = (np.arange(16)[:, None]/16+np.arange(N)+.3)*s; V = (line(c, a+.4*s)-line(c, a))/(.4*s); best(V, W[:1], ("hard", float(r)), keep)


def run(x, sr, sec=60, n=6):
    """best result of a sound: a list of (Z on unused blocks, different numbers, mean, kind, rate, weights, step)"""
    out = []
    for w in windows(x, sr, sec, n):
        y = x[w:w+int(sec*sr)]
        if y.std() < 1e-4: continue
        for f in (smooth, hard):
            keep = []; hi = f(y, sr, keep)
            if keep:
                o = judge(keep); out.append((o[1][0], o[1][1], o[1][2], o[2][0], o[2][1], o[3], o[5], o[0], w/sr))
    return sorted(out, key=lambda t: -t[0])
