"""Shared: load a soundtrack at its own rate, read it at one height a byte, solve size and position of an Unreal export table together."""
import subprocess, os, glob, numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); LIST = ROOT+"/analysis/side-difference/list.tsv"; W = os.environ.get("BELTWORK", "/tmp/beltwork"); UNIT = 1/506.9     # height of one unit of a byte: 2/3.96/256
def path(name): return ROOT+"/"+[l.rstrip("\n").split("\t")[4] for l in open(LIST) if name in l][0]
def sound(name):
    """whole soundtrack, two sides, at its own sample rate; kept as .npy in the work folder"""
    c = W+"/"+name.replace(" ", "_")+".npy"; f = path(name); sr = int(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries", "stream=sample_rate", "-of", "csv=p=0", f], capture_output=True, text=True).stdout.strip().strip(","))
    if not os.path.exists(c): np.save(c, np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", f, "-map", "0:a:0", "-f", "f32le", "-"], capture_output=True).stdout, "<f4").reshape(-1, 2))
    return np.load(c, mmap_mode="r"), sr
def side(x, ch): return {"L": x[:, 0], "R": x[:, 1], "D": (x[:, 0]-x[:, 1])/2, "M": (x[:, 0]+x[:, 1])/2}[ch].astype(float)
def at(x, p, K=24):
    """value of x between its samples, windowed sinc; p in samples, any shape"""
    p = np.asarray(p, float); s = p.shape; p = p.ravel(); i = np.floor(p).astype(int); y = np.zeros(len(p)); n = len(x)
    for j in range(-K+1, K+1):
        u = p-(i+j); q = i+j; y += np.where((q >= 0) & (q < n), x[np.clip(q, 0, n-1)], 0)*np.sinc(u)*np.cos(np.pi*u/(2*K+1))**2
    return y.reshape(s)
def grid(x, sr, t0, row, n, m=68, sub=1): return at(x, (t0+(np.arange(n)[:, None]+np.arange(m*sub)[None]/(m*sub))*row)*sr)
def w8(v): return (v+128) % 256-128
def solve(S0, S1, P0, P1, P2, smax=6, sig=(5, 3, 5, 5, 4), beam=6000):
    """integers size and position of all rows from the five heights in units; position(k+1) = position(k)+size(k). Beam over the rows. Returns sizes, positions, cost."""
    n = len(S0); c = lambda d, s: np.minimum((d/s)**2, 25.)
    def obs(p, k): return c(w8((p & 255)-P0[k]), sig[2])+c(w8((p >> 8 & 255)-P1[k]), sig[3])+c(w8((p >> 16 & 255)-P2[k]), sig[4])
    p1 = np.arange(round(P1[0])-14, round(P1[0])+15) % 256; p0 = np.arange(round(P0[0])-14, round(P0[0])+15) % 256; p2 = np.arange(round(P2[0])-9, round(P2[0])+10) % 256; p = (p0[:, None, None]+256*p1[None, :, None]+65536*p2[None, None]).ravel(); cost = obs(p, 0); H = []
    for k in range(n-1):
        o = np.argsort(cost)[:beam]; p, cost = p[o], cost[o]; s0 = np.arange(round(S0[k])-16, round(S0[k])+17); s = (s0 % 256)[:, None]+256*np.arange(smax)[None]; cs = (c(w8(s0-S0[k]), sig[0])[:, None]+c(np.arange(smax)[None]-S1[k], sig[1])).ravel(); s = s.ravel(); q = p[:, None]+s[None]; cc = (cost[:, None]+cs[None]).ravel(); q = q.ravel(); o = np.lexsort((cc, q)); keep = o[np.r_[True, q[o][1:] != q[o][:-1]]]; H.append((p, s, keep)); p, cost = q[keep], cc[keep]+obs(q[keep], k+1); H[-1] = (H[-1][0], s, keep, o.size); 
        f = np.argsort(cost)[:beam]; H[-1] = (H[-1][0], s, keep[f]); p, cost = p[f], cost[f]
    j = int(np.argmin(cost)); P = [int(p[j])]; S = []; best = cost[j]
    for k in range(n-2, -1, -1):
        pp, s, keep = H[k]; i, l = divmod(int(keep[j]), len(s)); S.append(int(s[l])); P.append(int(pp[i])); o = None; j = i
    return np.array(S[::-1]), np.array(P[::-1]), best
