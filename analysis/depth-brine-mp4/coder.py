"""A model of what the two YouTube coders did to BRINE, learnt from the eight places, for own controls. Used by pauses2.py and nine.py"""
from lib import *; import joined as J
def learn():
    """per scale-factor band: chance that right is a plain multiple of left, by loudness of the true difference against the left; error of the difference otherwise (share of the left)"""
    if not J.F: J.C = pieces(); J.places()
    T = {}
    for b in range(J.NB):
        s = lambda Z: (Z[:, SFB[b]:SFB[b+1]]**2).sum(1); x = []; l = []; e = []
        for f in J.F.values(): L = f["hissL"][b]; g = f["good"]; x.append(10*np.log10(s(f["S"][g])/L+1e-12)); l.append(f["lock"][g, b]); e.append(s(f["B"][1][g]-f["S"][g])/L)
        for f in J.F.values(): k = f["hiss"]; x.append(np.full(k.sum(), -60.)); l.append(f["lock"][k, b]); e.append(s(f["B"][1][k])/f["hissL"][b])      # silence: the plain hiss around the place
        x, l, e = map(np.concatenate, (x, l, e)); q = np.arange(-60, 21, 4.); p = np.array([l[(x >= u-4) & (x < u+4)].mean() if ((x >= u-4) & (x < u+4)).sum() > 8 else np.nan for u in q]); ok = ~np.isnan(p); p = np.interp(q, q[ok], p[ok]) if ok.any() else np.ones(len(q)); er = np.array([np.median(e[(x >= u-6) & (x < u+6) & ~l]) if ((x >= u-6) & (x < u+6) & ~l).sum() > 5 else np.nan for u in q]); ok = ~np.isnan(er)
        T[b] = (q, p, np.interp(q, q[ok], er[ok]) if ok.any() else np.full(len(q), 1e-3))
    return T
def aac(L, D, T, rng):
    """L left side, D = right - left x 2^(-3/4) as made; -> the MP4's version of D, in MDCT numbers, and which block-bands are plain multiples"""
    l, d = mdct(L), mdct(D); o = np.zeros_like(d); lock = np.ones((len(d), 49), bool)
    for b in range(J.NB):
        c = slice(SFB[b], SFB[b+1]); m = np.median((l[:, c]**2).sum(1)); x = 10*np.log10((d[:, c]**2).sum(1)/m+1e-12); q, p, er = T[b]; k = rng.random(len(d)) < np.interp(x, q, p); n = SFB[b+1]-SFB[b]; sd = np.sqrt(np.interp(x, q, er)*m/n); o[:, c] = np.where(k[:, None], 0, d[:, c]+rng.standard_normal((len(d), n))*sd[:, None]); lock[:, b] = k
    return o, lock
def vorbis(L, D, q, tmp):
    """real Vorbis coding of both sides at quality q"""
    mix = np.stack([L, L*G3+D]).astype("<f4"); subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(R), "-ac", "2", "-i", "-", "-c:a", "libvorbis", "-q:a", str(q), str(tmp)], input=mix.T.tobytes(), check=True); y = load(tmp); return np.pad(y, ((0, 0), (0, max(0, len(L)-y.shape[1]))))[:, :len(L)]
