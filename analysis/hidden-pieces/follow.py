"""follow.py NAME SIDE RATE [at ...] : is a steady rate one of pieces laid with repeats? (CHECKS.txt, mark PIECES)
For stretches of 30 s: the exact rate from the curve M; how M runs over one piece; and, cut at that rate, the likeness of the beginning of each piece with the piece before (best place 0.03 to 1.2 pieces back), at eight phases, and at rates 3% off.
NAME of sounds.tsv or own~... ; at: seconds (else eight of the scanned stretches)."""
import sys, pathlib, numpy as np, torch; from sounds import *; import scan
O = pathlib.Path("SCRATCH/hidden-pieces") if not pathlib.Path("OUT").exists() else pathlib.Path(open("OUT").read().strip()); F2 = 22050
def find(n):
    if n.endswith((".wav", ".webm", ".mp3")): q = probe(n); return pathlib.Path(n), min(2, q[2]), q[1], O/"scan"
    for l in open(H/("own.tsv" if n.startswith("own~") else "sounds.tsv")):
        v = l.rstrip("\n").split("\t")
        if v[0] == n: return (O/"own/a"/(n+(".mp4" if v[1] == "aac" else ".webm")), 1, int(v[2]), O/"own") if n.startswith("own~") else (P/v[5], min(2, int(v[3])), int(v[2]), O/"scan")
def fine(Ms, F, rate, w=.03):
    """rate and phase that gather M best, over all stretches together (each with its own phase)"""
    g = np.arange(F-w, F+w, .0005); s = np.zeros(len(g)); nh = max(1, min(5, int(110/F)))
    for M in Ms:
        t = np.arange(len(M))/rate; v = (M-M.mean())*np.hanning(len(M))
        for h in range(1, nh+1): s += np.abs(np.exp(-2j*np.pi*h*g[:, None]*t)@v)**2
    return g[s.argmax()]
def back(y, c, P, lo=.03, hi=1.2, a=.08, b=.38):
    """for each piece: likeness of its part a..b with the best place lo..hi pieces earlier, that way back in samples, and the likeness of the second best place"""
    n = int((b-a)*P); s = np.round(c+a*P).astype(int); s = s[(s-int(hi*P) > 0) & (s+n < len(y))]; L0, L1 = int(lo*P), int(hi*P); A = np.stack([y[i:i+n] for i in s]); B = np.stack([y[i-L1:i-L0+n] for i in s]); N = 1 << int(np.ceil(np.log2(B.shape[1]+n)))
    r = np.fft.irfft(np.conj(np.fft.rfft(A, N))*np.fft.rfft(B, N), N)[:, :L1-L0+1]; q = np.concatenate([np.zeros((len(s), 1)), np.cumsum(B*B, 1)], 1); e = q[:, n:n+L1-L0+1]-q[:, :L1-L0+1]; a2 = (A*A).sum(1); C = r/np.sqrt(e*a2[:, None]+1e-9); C[e < .05*a2[:, None]] = 0; i = C.argmax(1); k = np.arange(len(s)); v = C[k, i]; far = np.abs(np.arange(C.shape[1])[None]-i[:, None]) > max(6, .03*P); return v, L1-i, np.where(far, C, -1).max(1)
def report(name, side, F, at=None, raw=False, quiet=False, w=.03):
    f, ch, sr, D = find(name); z = np.load(D/("%s_%d.npz" % (name.replace("/", "~"), side))); L = float(z["L"]); at = at or list(np.unique(z["at"][np.linspace(0, len(z["at"])-1, 8).round().astype(int)])); Y = []; Ms = []
    for a in at:
        x = read(f, a, L, ch, sr)[side]; x = torch.from_numpy(x.copy()); y = scan.shape(x, sr, 100, 5000, 11025); M, _ = scan.agree(y); M = torch.nan_to_num(M, nan=float(torch.nanmedian(M))).numpy(); Ms.append(M); Y.append(scan.shape(x, sr, 100 if not raw else 20, 9000, F2).numpy())
    rate = 11025/44; F = fine(Ms, F, rate, w); out = []
    if not quiet: print("%s side %d: rate %.4f, piece %.2f samples at 44,100 (%.2f ms)" % (name, side, F, 44100/F, 1000/F))
    for a, M, y in zip(at, Ms, Y):
        t = (np.arange(len(M))*44+2756+55)/11025; ph = (t*F) % 1; prof = np.array([M[(ph >= i/8) & (ph < (i+1)/8)].mean() for i in range(8)]); PP = F2/F; R = []
        def tryit(PP, p): v, d, s2 = back(y, (np.arange(2, int(len(y)/PP)-1)+p)*PP, PP); return v, d, s2
        res = [tryit(PP, p) for p in np.arange(8)/8]; m = [np.median(r[0]) for r in res]; i = int(np.argmax(m)); off = max(np.median(tryit(PP*q, p)[0]) for q in (.97, 1.03) for p in np.arange(8)/8); v, d, s2 = res[i]; ok = v > .7; d = d/PP; o = [m[i], min(m), off, np.median(s2), ok.mean(), np.median(d[ok]) if ok.any() else np.nan, np.mean(d[ok]) if ok.any() else np.nan, *(np.percentile(d[ok], [10, 90]) if ok.any() else (np.nan, np.nan))]; out.append(o)
        if not quiet: print("  %7.0f s: M over a piece %.2f to %.2f | likeness with the piece before %.2f (worst phase %.2f, rate 3%% off %.2f, second place %.2f), %d%% over .7 | way back in pieces: median %.3f, mean %.3f, 10 to 90%%: %.3f to %.3f" % (a, prof.min(), prof.max(), *o[:4], 100*o[4], *o[5:]), flush=True)
    o = np.nanmedian(np.array(out), 0); print("%-28s %d rate %.4f piece %8.2f | likeness %.2f worst %.2f off %.2f second %.2f, %3.0f%% | way back %.3f (mean %.3f; %.3f to %.3f) -> advance %.3f, piece^2/advance %.0f" % (name[:44], side, F, 44100/F, *o[:4], 100*o[4], *o[5:], 1-o[6], 44100/F/(1-o[6])), flush=True); return F, out
if __name__ == "__main__": report(sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), [float(a) for a in sys.argv[4:]] or None)
