"""icons.py WORK planted|hull|broad|brill|brine|belt : pictures stored without compression in the bytes of sounds (step 6 of CHECKS.txt)."""
import sys, glob, subprocess, os, csv, numpy as np
from PIL import Image
from scipy import fft as sf
P = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); W = sys.argv[1]; what = sys.argv[2]; rng = np.random.default_rng(10); WN = (1024, 4096, 16384, 65536)
def dec(f, ch=0, sr=48000):
    b = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", f, "-map", "0:a:0", "-ac", "2", "-ar", str(sr), "-f", "f32le", "-"], stdin=subprocess.DEVNULL, stdout=subprocess.PIPE).stdout; return np.frombuffer(b, "<f4").reshape(-1, 2)[:, ch]
def read(x, R, sr=48000):
    """one value a step: the mean of the wave over the middle half of the step, start chosen for the most even steps"""
    n = int(len(x)/sr*R)-2; c = np.r_[0, np.cumsum(x, dtype=float)]; g = lambda t: np.interp(t*sr/R, np.arange(len(c)), c); best = (0, 0)
    for p in np.arange(0, 1, .125): t = np.arange(min(n, 40000))+p; v = np.diff(np.r_[g(t+.25)[:, None], ].ravel()); v = (g(t+.75)-g(t+.25)); best = max(best, (v.std(), p))
    t = np.arange(n)+best[1]; return ((g(t+.75)-g(t+.25))/(sr/R/2)).astype("f4")
def scan(v, tag, steps=(1, 3, 4)):
    """list of (peak over the luck of its window size and step, width, window, start, like at w, 2w, 8w, neighbours, step, peak); the luck is 1 by definition"""
    out = []; v = np.asarray(v, "f4")
    for N in WN:
        if len(v) < N+8: continue
        st = np.arange(4, len(v)-N+1, N//2); M = min(8192, N//6); w = np.arange(16, M+1)
        for step in steps:
            dv = v.copy(); dv[step:] -= v[:-step]; dv[:step] = 0; luck = 0.; mine = []
            for a in range(0, len(st), 64):
                A = np.stack([dv[s:s+N] for s in st[a:a+64]])
                for real in (1, 0):
                    B = A if real else A.reshape(len(A), -1, 64)[:, rng.permutation(N//64)].reshape(len(A), N)
                    B = B-B.mean(1, keepdims=True); F = sf.rfft(B, 2*N, axis=1); c = sf.irfft(np.abs(F)**2, 2*N, axis=1)[:, :min(8*M+1, N)]; cs = np.cumsum(np.pad((B**2).astype(float), ((0, 0), (1, 0))), 1); L = np.arange(c.shape[1]); e = np.sqrt(np.maximum(cs[:, N-L]*(cs[:, N:N+1]-cs[:, L]), 1e-12)); c = c/e
                    lo = np.stack([np.take(c, np.maximum(w-d, 8), 1) for d in (12, 14, 16, 18, 20)]).max(0); hi = np.stack([c[:, w+d] for d in (12, 14, 16, 18, 20)]).max(0); pk = c[:, 16:M+1]-np.maximum(lo, hi); pk = np.where(c[:, 2*w] >= .5*c[:, w], pk, -1)
                    if not real: luck = max(luck, float(pk.max())); continue
                    for i in range(len(B)):
                        j = int(pk[i].argmax()); wd = int(w[j]); k8 = min(8, (c.shape[1]-1)//wd)*wd; u = v[st[a+i]:st[a+i]+N]; mine.append((float(pk[i][j]), wd, N, int(st[a+i]), float(c[i, wd]), float(c[i, 2*wd]), float(c[i, k8]), float(np.corrcoef(u[step:], u[:-step])[0, 1]) if u.std() > 0 else 0., step))
            out += [(r[0]/max(luck, .02),)+r[1:]+(r[0],) for r in mine]
    return out, 1.
def picture(r): return r[6] < .8*r[4] and r[7] > .5 and r[1] % r[8] == 0 and 16 <= r[1]//r[8] <= 2048
def show(tag, v, R, res, luck, keep=48):
    g = sorted([r for r in res if r[0] > luck], reverse=True); pc = [r for r in g if picture(r)]; print("%s: %d values, %d windows, over the luck %d, of them picture-like %d" % (tag, len(v), len(res), len(g), len(pc)), flush=True); seen = []
    for r in pc:
        if any(abs(r[3]-s[3]) < max(r[2], s[2]) for s in seen): continue
        seen.append(r); print("   %.1f times the luck (peak %.2f), row %d values = %d of %d, window %d from %.2f s; next row %.2f, two on %.2f, eight on %.2f; neighbours %.2f" % (r[0], r[9], r[1], r[1]//r[8], r[8], r[2], r[3]/R, r[4], r[5], r[6], r[7]), flush=True)
        if len(seen) >= keep: break
    return seen
def draw(v, r, name):
    a = max(0, r[3]-r[2]//4); u = v[a:a+int(r[2]*1.5)]; lo, hi = np.percentile(u, (1, 99)); u = np.clip((u-lo)/(hi-lo+1e-9)*255, 0, 255).astype(np.uint8); ims = []
    for w in (r[1], r[1]+5): h = len(u)//w; q = u[:h*w].reshape(h, w); q = q[:600]; s = max(1, 500//max(q.shape[1], 1)); ims.append(np.kron(q, np.ones((min(s, 4), min(s, 4)), np.uint8)))
    H = max(i.shape[0] for i in ims); im = np.concatenate([np.pad(np.pad(i, ((0, H-i.shape[0]), (0, 12)), constant_values=128), ((0, 0), (0, 0))) for i in ims], 1); Image.fromarray(im).save(W+"/icon-%s.png" % name)
def do(tag, v, R):
    res, luck = scan(v, tag); s = show(tag, v, R, res, luck)
    for i, r in enumerate(s): draw(v, r, "%s-%d" % (tag.replace(" ", "_"), i))
if __name__ == "__main__":
    if what == "planted":
        lib = np.frombuffer(open(sorted(glob.glob(sys.prefix+"/lib/python3*/site-packages/numpy/_core/_multiarray_umath*.so"))[0], "rb").read(), np.uint8)[300000:]; pool = sorted(p for p in glob.glob("/usr/share/icons/hicolor/*/apps/*.png")); hit = 0; n = 0
        for i, (sz, R) in enumerate([(s, r) for s in (32, 64, 128, 256) for r in (4419.2, 1829.725)]):
            c = [p for p in pool if "/%dx%d/" % (sz, sz) in p]
            if not c: print("no public icon of", sz); continue
            im = np.asarray(Image.open(c[int(rng.integers(len(c)))]).convert("RGBA")).ravel(); b = np.r_[lib[:60000], im, lib[60000:120000]].astype(float); t = np.arange(int(len(b)/R*48000)); x = (b[np.minimum((t/48000*R).astype(int), len(b)-1)]-128)/128; x = np.clip(x*1.5, -1, 1)*.8; x.astype("<f4").tofile(W+"/i.f32"); subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "f32le", "-ar", "48000", "-i", W+"/i.f32", "-ac", "2", "-c:a", "libvorbis", "-b:a", "96k", W+"/i.ogg"], stdin=subprocess.DEVNULL)
            v = read(dec(W+"/i.ogg"), R); res, luck = scan(v, ""); s = show("planted %d pixels at %.0f a second" % (sz, R), v, R, res, luck); ok = any(r[1] == 4*sz and r[8] == 4 and r[3]+r[2] > 60000 and r[3] < 60000+len(im) for r in s); hit += ok; n += 1; print("   ", "FOUND" if ok else "missed")
        print("found", hit, "of", n)
    elif what == "hull": 
        for c in (0, 1): do("HULL "+"LR"[c], read(dec(glob.glob(P+"/one-offs/second-channel/*HULL*.webm")[0], c), 1829.725), 1829.725)
    elif what == "broad": do("BROAD", read(dec(glob.glob(P+"/archive-org/unfavorablesemicircle_201912/youtube2/*BROAD 0-*.webm")[0]), 4419.2), 4419.2)
    elif what == "brill":
        f = glob.glob(P+"/one-offs/second-channel/*BRILL 49999-D9X*.webm")[0]
        for c in (0, 1):
            x = dec(f, c)
            for R in (2400., 5000.): do("BRILL49999 %s %d" % ("LR"[c], R), read(x, R), R)
    elif what == "brine":
        for f in sorted(glob.glob(sys.argv[3]+"/*.npy"), key=lambda p: int(os.path.basename(p)[:-4])): do("BRINE "+os.path.basename(f)[:-4], np.load(f).astype("f4").ravel(), 5000.)
    elif what == "belt":
        import collections; rows = [r for r in csv.DictReader(open(P+"/analysis/sn-clock/verdict-BE.tsv"), delimiter="\t") if r["clock"] == "1" and float(r["length"]) > .12]; by = collections.defaultdict(list); tot = collections.Counter(); luck = 0; al = []
        for r in rows: by[r["track"], r["side"]].append(r)
        for (t, s), rs in by.items():
            f = [q for q in glob.glob(P+"/stabilitory-newing-BELT/*")+glob.glob(P+"/*/stabilitory-newing-BELT/*") if q.endswith("BELT %s.mp4" % t[2:])]
            if not f: tot["no file"] += 1; continue
            x = dec(f[0], "LR".index(s) if s in "LR" else 0)
            for r in rs:
                a, l, R = float(r["start"]), float(r["length"]), float(r["rate"]); v = read(x[int(a*48000):int((a+l)*48000)], R); res, lk = scan(v, ""); luck = max(luck, lk); tot["sounds"] += 1; tot["values"] += len(v); al += [(q, t+s, a, R, v) for q in res]
        g = sorted([q for q in al if q[0][0] > luck and picture(q[0])], key=lambda q: -q[0][0]); print("BELT", dict(tot), "over the luck %d, picture-like %d" % (sum(q[0][0] > luck for q in al), len(g)))
        for i, (r, t, a, R, v) in enumerate(g[:48]): print("  ", t, a, R, [round(z, 2) for z in r]); draw(v, r, "BELT-%d" % i)
