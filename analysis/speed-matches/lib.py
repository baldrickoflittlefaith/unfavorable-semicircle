"""Shared: the list of soundtracks, reading sound, and the fingerprint. numpy, scipy, ffmpeg."""
import os, re, subprocess, pickle
import numpy as np
from scipy.ndimage import maximum_filter, uniform_filter1d
H = os.path.dirname(os.path.abspath(__file__)); P = os.path.dirname(os.path.dirname(H)); FS = 11025
_noise = None


def items():
    """(key, name, seconds, channels, file or None for a clip in noise.pkl)"""
    out, seen = [], set()
    for l in open(P + "/analysis/sound-files/items.tsv"):
        k, sr, ch, du, n, name, f = l.rstrip("\n").split("\t")
        if "web-finds" in f or "youtube-VnK" in f: continue
        if name.startswith("TW ") or " BRILL 5" in name: continue                    # one spoken letter each
        v = re.sub(r"(-[\w-]{11}|\.mp4|\.webm)$", "", name.replace("♐", "").strip()).strip()
        if not name.startswith("CLIP"):
            if v in seen and v != "": continue                                          # second download of one video
            seen.add(v)
        out.append((k, v or name, float(du), int(ch), None if name.startswith("CLIP") else P + "/" + f))
    return out


def read(it, start=0, secs=None, sr=FS):
    """Sound as (samples, channels)."""
    k, v, du, ch, f = it
    if f is None:
        global _noise
        if _noise is None: _noise = {a[:8]: b for a, b in pickle.load(open(P + "/analysis/season15/inputs/noise.pkl", "rb")).items()}
        c = _noise[k]; a = np.asarray(c["a"], np.float32).reshape(len(c["a"]), -1); ch = a.shape[1]; src = ["-f", "f32le", "-ar", str(c["sr"]), "-ac", str(ch), "-i", "-"]; inp = a.tobytes()
    else: src, inp = ["-i", f], None
    b = subprocess.run(["ffmpeg", "-v", "error", "-threads", "1", "-ss", str(start), *src, *(["-t", str(secs)] if secs else []), "-map", "0:a:0", "-ar", str(sr), "-f", "f32le", "-"], input=inp, stdin=subprocess.DEVNULL if inp is None else None, capture_output=True).stdout
    return np.frombuffer(b[:len(b)//4//ch*ch*4], np.float32).reshape(-1, ch)


def sides(x):
    """Left and right apart if they differ, otherwise one."""
    if x.shape[1] == 1: return {"": x[:, 0]}
    a, b = x[:, 0].astype(float), x[:, 1].astype(float); a = a-a.mean(); b = b-b.mean(); ea, eb = a@a, b@b
    if min(ea, eb) < 1e-6*max(ea, eb, 1e-9): return {"L" if ea >= eb else "R": x[:, 0 if ea >= eb else 1]}
    return {"": x.mean(1)} if a@b/np.sqrt(ea*eb) > .9 else {"L": x[:, 0], "R": x[:, 1]}


NW, HOP, BPO, F0, NBIN = 2048, 256, 36, 200., 164                                    # 200 to 4,700 Hz in thirds of a semitone
_f = np.fft.rfftfreq(NW, 1/FS); _c = F0*2**(np.arange(NBIN)/BPO); _i = np.searchsorted(_f, _c)-1; _w = ((_c-_f[_i])/(_f[1])).astype(np.float32); _win = np.hanning(NW).astype(np.float32)
FPS = FS/HOP


def peaks(x, per=8):
    """(time in s, pitch bin) of the points that stand out most from their own last and next second and a half."""
    from scipy.fft import rfft
    m = (len(x)-NW)//HOP+1
    if m < 20: return np.zeros((0, 2), np.float32)
    out = []; B = 8192; E = 80
    for a in range(0, m, B):
        s, e = max(0, a-E), min(m, a+B+E); X = np.abs(rfft(np.lib.stride_tricks.sliding_window_view(x, NW)[s*HOP:(e-1)*HOP+1:HOP]*_win, axis=1)); S = X[:, _i]*(1-_w)+X[:, _i+1]*_w
        Y = np.log(S+1e-3); lv = S.max(1); Y -= uniform_filter1d(Y, 129, axis=0, mode="nearest"); pk = (Y == maximum_filter(Y, (11, 7))) & (Y > .7) & (lv[:, None] > .02) & (S > .02*lv[:, None]); pk[:, [0, -1]] = False
        t, f = np.nonzero(pk); ok = (t+s >= a) & (t+s < a+B); t, f = t[ok], f[ok]; v = Y[t, f]+.3*np.log(S[t, f]/lv[t]+1e-6); t = t+s; b = (t/FPS).astype(int); o = np.lexsort((-v, b)); b = b[o]; r = np.arange(len(b))-np.searchsorted(b, b); o = np.sort(o[r < per]); out.append(np.stack([t[o]/FPS, f[o]], 1))
    return np.concatenate(out).astype(np.float32)


LD = np.log(1.13)


def hashes(p, fan=5, jitter=False):
    """Three points: two pitch steps and two time gaps. Returns hash, time and pitch of the first point."""
    n = len(p); H_, T, F = [], [], []; q = lambda d: np.log(np.maximum(d, .04)/.04)/LD
    for i in range(1, fan):
        for j in range(i+1, fan+1):
            if n <= j: continue
            a, b, c = p[:n-j], p[i:n-j+i], p[j:]; d1, d2, e1, e2 = b[:, 0]-a[:, 0], c[:, 0]-a[:, 0], b[:, 1]-a[:, 1], c[:, 1]-a[:, 1]
            ok = (d1 > .05) & (d2 < 3) & (d2 > d1+.03) & (abs(e1) < 48) & (abs(e2) < 48) & (abs(e1)+abs(e2) > 2); 
            js = [(0, 0)] if not jitter else [(-.5, -.5), (.5, .5), (0, 0)]
            for u, v in js:
                k1, k2 = np.floor(q(d1[ok])+u*.7).clip(0, 63).astype(np.int64), np.floor(q(d2[ok])+v*.7).clip(0, 63).astype(np.int64)
                H_.append((((e1[ok]+48)//2).astype(np.int64)*48+((e2[ok]+48)//2).astype(np.int64))*4096+k1*64+k2); T.append(a[ok, 0]); F.append(a[ok, 1])
    if not H_: return np.zeros(0, np.int32), np.zeros(0, np.float32), np.zeros(0, np.float32)
    return np.concatenate(H_).astype(np.int32), np.concatenate(T), np.concatenate(F)
