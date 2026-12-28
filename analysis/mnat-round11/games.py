"""Seeks the heads of sounds and uncompressed pictures in the bytes that LOCUS 2 plays, and takes them out. Marks: CHECKS.txt, test 1. No file of the game is used.
   nice PY -B analysis/mnat-round11/games.py WORKFOLDER            (first: locus2.py)
A byte f stands in the sound as the A-law height of f, one less where the low byte is negative. Distances are between that height and the height heard."""
import os, struct, sys, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + "/../locus-values"); from decode import law
L = law("alaw").astype("f4"); W = sys.argv[1]; hi = np.load(W + "/locus2.hi.npy")[21:]; neg = (np.load(W + "/locus2.lo.npy")[21:] > 127).astype(int); GAME, EXE, END = 0, 2485312, 3596616
def dist(h, g, f): return np.abs(h - L[(f - g) & 255])
def lay(h, g, pat, top=3000):
    """pat: {offset: byte}. The places with the least greatest distance (first by the sum of distances, each at most 8)"""
    n = len(h) - max(pat) - 1; s = np.zeros(n, "f4"); cache = {}
    for o, f in pat.items():
        if f not in cache: cache[f] = np.minimum(dist(h, g, f), 8)
        s += cache[f][o:o + n]
    p = np.argpartition(s, top)[:top]; m = np.array([np.median([dist(h[q + o], g[q + o], f) for o, f in pat.items()]) for q in p]); w = np.array([max(dist(h[q + o], g[q + o], f) for o, f in pat.items()) for q in p]); i = np.lexsort((m, w)); return [(int(p[k]), float(m[k]), float(w[k])) for k in i]
def far(h, g, p, b): return float(np.median([dist(h[p + i], g[p + i], f) for i, f in enumerate(b)])), float(max(dist(h[p + i], g[p + i], f) for i, f in enumerate(b)))
def near(h, g):
    return ((np.abs(h[:, None] - L).argmin(1) + g) & 255).astype("u1")
RIFF = {i: c for i, c in enumerate(b"RIFF")} | {8 + i: c for i, c in enumerate(b"WAVEfmt \x10\0\0\0\1\0")}
def sounds(h, g, limit):
    out = []
    for p, m, w in lay(h, g, RIFF):
        if w > 3: continue
        best = min((far(h, g, p + 22, struct.pack("<HIIHH", c, r, r * c * b // 8, c * b // 8, b)), r, c, b) for r in (8000, 11025, 16000, 22050, 24000, 32000, 44100, 48000, 96000) for c in (1, 2) for b in (8, 16)); d = far(h, g, p + 36, b"data"); size = struct.unpack("<I", near(h[p + 40:p + 44], g[p + 40:p + 44]).tobytes())[0]; riff = struct.unpack("<I", near(h[p + 4:p + 8], g[p + 4:p + 8]).tobytes())[0]
        out.append(dict(place=p, median=round(m, 2), worst=round(w, 2), rate=best[1], channels=best[2], bits=best[3], fields=[round(q, 2) for q in best[0]], data=[round(q, 2) for q in d], size=size, riff=riff))
    return out
def likeness(h, g, p, n, c, off):
    x = near(h[p + off:p + off + n], g[p + off:p + off + n]); x = np.frombuffer(x.tobytes()[:len(x) // (2 * c) * 2 * c], "<i2").reshape(-1, c).astype("f8"); return float(np.mean([np.corrcoef(x[:-1, k], x[1:, k])[0, 1] for k in range(c)])), x
def head(bits, w=None): return {0: 40, 1: 0, 2: 0, 3: 0, 6: 0, 7: 0, 10: 0, 11: 0, 12: 1, 13: 0, 14: bits, 15: 0, 16: 0, 17: 0, 18: 0, 19: 0}
def pictures(h, g, limit):
    out = []
    for bits in (1, 4, 8, 24, 32):
        for p, m, w in lay(h, g, head(bits)):
            if w > 3: continue
            z = near(h[p:p + 40], g[p:p + 40]).tobytes(); wd, ht = struct.unpack("<ii", z[4:12]); out.append(dict(place=p, bits=bits, median=round(m, 2), worst=round(w, 2), width=wd, height=ht))
    return out
def draw(h, g, p, w, ht, bits):
    """returns the pixels as grey and, for 8 to 300 pixels a row, the likeness of neighbouring rows"""
    q = p + 40; pal = None
    if bits <= 8: k = 1 << bits; pal = near(h[q:q + 4 * k], g[q:q + 4 * k]).reshape(k, 4)[:, :3].astype("f8"); q += 4 * k
    st = lambda v: (v * bits + 31) // 32 * 4; n = st(w) * ht; raw = near(h[q:q + n], g[q:q + n])
    def rows(v):
        s = st(v); r = raw[:len(raw) // s * s].reshape(-1, s)
        if bits == 8: a = pal[r[:, :v]]
        elif bits == 4: a = pal[np.stack([r >> 4, r & 15], 2).reshape(len(r), -1)[:, :v]]
        elif bits == 1: a = pal[np.unpackbits(r, axis=1)[:, :v]]
        else: a = r[:, :v * bits // 8].reshape(len(r), v, -1)[:, :, :3].astype("f8")
        return a
    def like(v):
        a = rows(v).mean(2)
        if len(a) < 4: return -1
        x, y = a[:-1].ravel(), a[1:].ravel(); return float(np.corrcoef(x, y)[0, 1]) if x.std() > 0 and y.std() > 0 else -1
    widths = [v for v in range(8, 301) if st(v) != st(w)] ; own = like(w); other = max((like(v), v) for v in widths); return rows(w)[::-1], own, other
def png(h, g): return lay(h, g, {i: c for i, c in enumerate(b"\x89PNG\r\n\x1a\n\0\0\0\rIHDR")})
if __name__ == "__main__":
    res = (hi - L[(near(hi, neg).astype(int) - neg) & 255])[(np.abs(hi) > 60)]; print("file bytes read:", len(hi), "| scatter of far heights", round(float(res.std()), 3), "| first 16 bytes of the launcher", near(hi[EXE:EXE + 16], neg[EXE:EXE + 16]).tolist(), "distance from 'MZ'", far(hi, neg, EXE, b"MZ"))
    B, Bn = hi[::-1].copy(), neg[::-1].copy(); lr = lay(B, Bn, RIFF)[0]; lb = {b: lay(B, Bn, head(b))[0] for b in (1, 4, 8, 24, 32)}; lp = png(B, Bn)[0]; print("backwards, best: sound", lr, "pictures", lb, "png", lp)
    S = sounds(hi, neg, lr[1]); print("SOUND HEADS", len(S)); [print("  ", s) for s in S]
    P = pictures(hi, neg, {b: v[1] for b, v in lb.items()}); print("PICTURE HEADS", len(P)); [print("  ", s) for s in sorted(P, key=lambda s: s["place"])[:120]]
    print("PNG", [q + tuple(int(z) for z in struct.unpack(">IIBB", near(hi[q[0] + 16:q[0] + 26], neg[q[0] + 16:q[0] + 26]).tobytes())) for q in sorted(png(hi, neg)) if q[2] <= 3])
