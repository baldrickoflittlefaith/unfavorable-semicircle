"""kind.py JOBS.tsv OUT.txt: stage 3 of CHECKS.txt, descriptive. For each clock (three stretches of 40,000 values at the place in the step with the largest kurtosis, and again with the smallest):
kurtosis; flat = entropy of 256 heights over 8 bits; top = share of the 16 commonest heights; lag = strongest likeness with itself at 2 to 64 values, after a running mean of 9 is taken off, and the same at a rate 1.37% wrong; groups = largest ratio of spread between the places of a group of 2, 3, 4 and 8 (luck: 5, 7).
Then the same for stretches made BY US (ours) of code, function tables, text, a picture and packed bytes, in four readings, through Vorbis at 1,500 values a second."""
import sys, subprocess, pathlib, zlib, numpy as np; sys.path.insert(0, str(pathlib.Path(__file__).parent)); import texts as X, clock as C
P = pathlib.Path(__file__).resolve().parents[2]; ku = lambda v: float(((v-v.mean())**4).mean()/(v.var()**2+1e-20))
def lags(v): w = v-np.convolve(v, np.ones(9)/9, "same"); w = w/(w.std()+1e-12); r = [float((w[k:]*w[:-k]).mean()) for k in range(2, 65)]; j = int(np.argmax(np.abs(r))); return r[j], j+2
def grp(v, g): s = [v[p::g].std() for p in range(g)]; return max(s)/(min(s)+1e-9)
def one(v, bad):
    lo, hi = np.quantile(v, [.001, .999]); h = np.bincount(((v-lo)/(hi-lo+1e-9)*255).clip(0, 255).astype(int), minlength=256)/len(v); q = h[h > 0]; a, k = lags(v); b, _ = lags(bad)
    return "kurtosis %.2f flat %.2f top %.2f lag %+.2f at %d (wrong rate %+.2f) groups 2:%.2f 3:%.2f 4:%.2f 8:%.2f luck %.2f" % (ku(v), -(q*np.log2(q)).sum()/8, np.sort(h)[-16:].sum(), a, k, b, grp(v, 2), grp(v, 3), grp(v, 4), grp(v, 8), max(grp(v, 5), grp(v, 7)))
def look(x, r, sr):
    A = [X.at(x, r, sr, d) for d in range(8)]; K = [ku(v) for v in A]; bad = X.at(x, r*1.0137, sr, 0); return [(w, one(A[int(f(K))], bad)) for w, f in (("largest", np.argmax), ("smallest", np.argmin))]
if __name__ == "__main__":
    o = open(sys.argv[2], "w"); say = lambda s: (o.write(s+"\n"), o.flush())
    for l in open(sys.argv[1]):
        i, side, r, ch, f = l.rstrip("\n").split("\t"); r = float(r); ch = int(ch); c, nat = C.probe(P/f); sr = next((q for q in (1000, 2000, 4000, 8000, 16000, 32000) if q >= 3*r and q < nat), nat); d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(P/f)], capture_output=True, text=True).stdout or 0); n = int(min(40000/r, d/3)*sr)
        for t in (.15, .5, .8):
            a = C.cut(P/f, ch, sr, d*t, n)
            if a.shape[1] < 2000 or np.abs(a).max() < 1e-3: continue
            x = dict(C.sides(a)); x = x.get(side, a[1] if side == "R" and len(a) > 1 else a[0])
            for w, s in look(x.astype("f8"), r, sr): say(f"{i} {f.split('/')[-1][:22]} {side} {r:.1f} at {t:.2f} of the length, {w} kurtosis | {s}")
    import struct; dll = open("/usr/lib/nvidia/wine/nvngx.dll", "rb").read(); pe = struct.unpack("<I", dll[60:64])[0]; ns = struct.unpack("<H", dll[pe+6:pe+8])[0]; op = struct.unpack("<H", dll[pe+20:pe+22])[0]; S = {}
    for k in range(ns): q = dll[pe+24+op+40*k:][:40]; S[q[:8].strip(b"\0").decode()] = struct.unpack("<II", q[16:24])
    sec = lambda n: dll[S[n][1]:][:S[n][0]]; src = b"".join(p.read_bytes() for p in sorted((P/"analysis/locus-values").glob("*.py"))); yy, xx = np.mgrid[:200, :200]; pic = np.stack([xx, yy, (xx*yy >> 7), 0*xx+255], 2).astype("u1").tobytes()
    D = {"code": sec(".text"), "function table": sec(".pdata"), "text": src*3, "picture, 4 bytes a point": pic, "packed": zlib.compress(dll, 9)}; g = np.random.default_rng(3)
    def w16(b): a = np.empty(2*len(b)); a[1::2] = X.alaw(X.arr(b) ^ 128); a[::2] = X.alaw(g.integers(0, 6, len(b))); return a
    from scipy.signal import resample; import wave, tempfile
    for k, b in D.items():
        for rn, f in {"8 bit": lambda b: X.lin(X.arr(b)), "A-law": lambda b: X.alaw(X.arr(b)), "16 bit": lambda b: X.lin(X.arr(b)[1::2]), "unsigned, 16 bit, A-law": w16}.items():
            v = f(b[:80000])[:40000]; x = resample(v, len(v)*6); T = tempfile.mkdtemp(dir=sys.argv[3]); q = wave.open(T+"/a.wav", "wb"); q.setnchannels(1); q.setsampwidth(2); q.setframerate(9000); q.writeframes((x.clip(-1, 1)*32000).astype("<i2").tobytes()); q.close(); subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", T+"/a.wav", "-ar", "44100", "-c:a", "libvorbis", "-b:a", "96k", T+"/a.webm"], check=True)
            for w, s in look(C.cut(T+"/a.webm", 1, 9000, 0, len(x))[0].astype("f8"), 1500., 9000): say(f"ours: {k}, {rn}, {w} kurtosis | {s}")
