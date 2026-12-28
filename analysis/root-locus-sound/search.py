"""search.py QUERY PART PARTS [PIECE_SECONDS PIECES]: pieces of the soundtrack whose name has QUERY, laid over every other soundtrack of 60 s or more, at speeds 1/2 to 2, 12 semitones up or down
besides, forwards and backwards (see CHECKS.txt). PART of PARTS runs side by side. -> out/QUERY.PART.tsv: piece, soundtrack, side, seconds, score, start, speed, extra semitones, direction"""
import os, re, subprocess, sys, zlib
from fractions import Fraction
import numpy as np
from scipy.fft import rfft, irfft, next_fast_len
from scipy.ndimage import uniform_filter1d
from scipy.signal import resample_poly
H = os.path.dirname(os.path.abspath(__file__)); P = os.path.dirname(os.path.dirname(H)); SR = 2000; FPS = 4; NB = 40; NS = 8; W = 1000
SPEEDS = [1.02**k for k in range(-35, 36)]
_f = np.fft.rfftfreq(4096, 1/SR); _e = 20*2**(np.arange(NB+1)/8); _band = np.stack([((_f >= a) & (_f < b))/max(1, ((_f >= a) & (_f < b)).sum()) for a, b in zip(_e, _e[1:])], 1).astype(np.float32); _w = np.hanning(W).astype(np.float32)
DEPTH = P+"/one-offs/twitter/depth-joined/DEPTH concat full length-k77jUxAMAo0.mp4"


def items():
    out, seen = [], set()
    for l in open(P+"/analysis/sound-files/items.tsv"):
        k, sr, ch, du, n, name, f = l.rstrip("\n").split("\t")
        if name.startswith(("CLIP", "TW ")) or "web-finds" in f: continue
        v = re.sub(r"(-[\w-]{11}|\.mp4|\.webm)$", "", name.replace("♐", "").strip()).strip() or name
        if v in seen: continue
        seen.add(v); out.append((v, float(du), int(ch), P+"/"+f))
    return out


def sound(f, ch, sr, start=0, secs=None):
    b = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-ss", str(start), "-i", f, *(["-t", str(secs)] if secs else []), "-map", "0:a:0", "-ar", str(sr), "-ac", str(ch), "-f", "f32le", "-"], capture_output=True).stdout
    x = np.frombuffer(b[:len(b)//4//ch*ch*4], "<f4").reshape(-1, ch)
    if ch == 1: return {"": x[:, 0]}
    a, b = x[:, 0], x[:, 1]; ea, eb = float(a@a), float(b@b)
    if min(ea, eb) < 1e-6*max(ea, eb, 1e-9): return {"L": a} if ea >= eb else {"R": b}
    return {"": x.mean(1)} if a@b/np.sqrt(ea*eb) > .9 else {"L": a, "R": b}


def feat(x, loud=None):
    """bands x moments, and which moments have sound"""
    h = SR//FPS; m = (len(x)-W)//h+1
    if m < 12: return None
    v = np.lib.stride_tricks.sliding_window_view(x, W)[::h][:m]; o = np.empty((m, NB), np.float32); lv = np.empty(m, np.float32)
    for i in range(0, m, 4096):
        p = np.abs(rfft(v[i:i+4096]*_w, 4096, axis=1))**2; o[i:i+4096] = p@_band; lv[i:i+4096] = p.sum(1)
    loud = np.percentile(lv, 99) if loud is None else loud; on = lv > 1e-6*max(loud, 1e-9)
    y = 10*np.log10(o+1e-6*o.sum(1, keepdims=True)+1e-12); y -= uniform_filter1d(y, 3*FPS, axis=0, mode="nearest"); y -= y.mean(1, keepdims=True); y[~on] = 0
    y /= np.maximum(y[on].std(0) if on.any() else 1, 1.); return y.T.astype(np.float32), on


def search(pieces, B, on):
    """pieces: list over pieces of {(speed, direction): features}. Best (score, start, speed, semitones, direction) of each."""
    n = B.shape[1]; E = np.cumsum(np.pad(B.astype(np.float64)**2, ((0, 0), (1, 0))), 1); C = np.cumsum(np.pad(on.astype(np.float64), (1, 0))); best = [(0., 0., 0., 0., "") for _ in pieces]
    M = next_fast_len(n+4*60, True); F = rfft(B, M, axis=1); EB = {s: E[max(0, s):NB+min(0, s)].sum(0) for s in range(-NS, NS+1)}
    for i, pc in enumerate(pieces):
        for (q, d), A in pc.items():
            m = A.shape[1]
            if m > n: continue
            G = np.conj(rfft(A, M, axis=1)); full = C[m:]-C[:-m] >= m/2
            X = np.stack([np.einsum("ij,ij->j", F[max(0, s):NB+min(0, s)], G[max(0, -s):NB-max(0, s)]) for s in range(-NS, NS+1)]); Z = irfft(X, M, axis=1)[:, :n-m+1]
            for j, s in enumerate(range(-NS, NS+1)):
                a = float((A[max(0, -s):NB-max(0, s)]**2).sum()); e = EB[s][m:]-EB[s][:-m]; z = np.where(full & (e > .1*a), Z[j]/np.sqrt(np.maximum(e*a, 1e-9)), 0); t = int(z.argmax())
                if z[t] > best[i][0]: best[i] = (float(z[t]), t/FPS, q, 1.5*s, d)
    return best


def cut(it, secs, count):
    v, du, ch, f = it; out = []
    for i in range(count):
        t = (du-secs)/2 if count == 1 else .05*du+i*(.9*du-secs)/(count-1)
        for side, x in sound(f, ch, 8000, t, secs).items():
            pc = {}
            for q in SPEEDS:
                r = Fraction(SR/8000/q).limit_denominator(400); y = resample_poly(x, r.numerator, r.denominator).astype(np.float32)
                g = feat(y)
                if g is not None and g[1].mean() >= .5: pc[(q, "f")] = g[0]; pc[(q, "b")] = g[0][:, ::-1].copy()
            if pc: out.append(("%d%s@%.2f" % (i, side, t), pc))
    return out


if __name__ == "__main__":
    query, part, parts = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); secs, count = (float(sys.argv[4]), int(sys.argv[5])) if len(sys.argv) > 4 else (30., 6)
    I = items(); me = next(i for i in I if i[0] == query or i[0].startswith(query+" ") or i[0] == query.strip()); P_ = cut(me, secs, count); os.makedirs(H+"/out", exist_ok=True)
    rest = sorted([i for i in I if i[0] != me[0] and i[1] >= 60], key=lambda i: -i[1]); o = open("%s/out/%s.%d.tsv" % (H, query.replace(" ", "_"), part), "w")
    for it in rest[part::parts]:
        for side, x in sound(it[3], it[2], SR, 0, None if query == "ROOT" or it[0] == "HARVEST" else 1800).items():
            g = feat(x)
            if g is None: continue
            for (name, _), b in zip(P_, search([p for _, p in P_], *g)): print(name, it[0], side or "-", "%.0f" % it[1], "%.4f\t%.2f\t%.4f\t%+.1f\t%s" % b, sep="\t", file=o, flush=True)
