"""words16.py VDIR [test]: SLIM's right side back into 16-bit numbers (VOX, low byte first). VDIR holds adpcm.so. Marks in CHECKS.txt. 'test': on a sound made by this project."""
import sys, numpy as np; sys.argv += ["."]*(len(sys.argv) < 2); from place import search, L, S, u1, f4; from edge import raw; import ctypes as C
L.decode.argtypes = [C.c_int, u1, C.c_long, f4, C.c_int, C.c_int]; M = 8; EDGE = [.474, .484]; TOP = 128.7
def dec(c, kind=0): o = np.zeros(len(c), "f4"); L.decode(kind, np.ascontiguousarray(c, "u1"), len(c), o, 0, 0); return o/S
def smooth(d, edge=EDGE):
    """values -> the joined wave, M places a value; nothing above the edge"""
    n = len(d); F = np.fft.rfft(d); q = np.arange(len(F))/n; g = np.clip((edge[1]-q)/(edge[1]-edge[0]), 0, 1); return np.fft.irfft(np.r_[F*g, np.zeros(n*M//2+1-len(F))], n*M)*M
def cut(w): return np.clip(w, -TOP, TOP)
def halves(v):
    """16-bit numbers -> half bytes, low byte first, upper half first"""
    v = np.asarray(v, int) & 65535; lo, hi = v & 255, v >> 8; return np.stack([lo >> 4, lo & 15, hi >> 4, hi & 15], 1).ravel().astype("u1")
def join(c, off): c = c[off:]; c = c[:len(c)//4*4].reshape(-1, 4).astype(int); v = c[:, 0]*16+c[:, 1]+c[:, 2]*4096+c[:, 3]*256; return np.where(v > 32767, v-65536, v)
def wave(nm):
    """the sound at M places a value, value k at place k*M; the tone's peak (tone.txt) stands at a whole value"""
    x = raw(nm, 4560); ph = {"SLIM 0": 84.6, "SLIM 1": -11.2}[nm]/90 % 1; n = len(x)//16*16; F = np.fft.rfft(x[:n]); d = ph if ph < .5 else ph-1; x = np.fft.irfft(F*np.exp(2j*np.pi*np.arange(len(F))/n*d*16), n); k = int(n//16//2*2); F = np.fft.rfft(x[:k*16]); return np.fft.irfft(F[:k*M//2+1], k*M)/2, int(round({"SLIM 0": 84.6, "SLIM 1": -11.2}[nm]/90-d))
def solve(w, it=16, kind=0, B=200, say=None, prior=0., start=0):
    """repeat: decode, make the sound, add the difference at the values"""
    d = w[::M].copy(); L.search.argtypes[7] = C.c_float; best = None
    for i in range(it):
        s = max(6, 10*.8**i)
        z = np.ascontiguousarray(d*S, "f4"); c = np.zeros(len(z), "u1"); f = np.zeros(len(z), "f4"); L.search(kind, z, np.ones(len(z), "f4"), len(z), s*S, B, start, prior, c, f); f = f/S; e = w-cut(smooth(f)); r = float(np.sqrt((e**2).mean())); m = float(np.median(np.abs(e)))
        if say: say(i, r, m, c)
        if best is None or r < best[0]: best = (r, m, c.copy(), f.copy())
        d = f+e[::M]
    return best
if __name__ == "__main__":
    if "test" in sys.argv:
        g = np.random.default_rng(7); n = 5000; t = np.arange(n); F = lambda a: np.convolve(g.normal(size=n+60), np.hanning(a)/np.hanning(a).sum()*a**.5, "same")[:n]
        for name, v in (("stereo", np.stack([F(9)*1.5+2*np.sin(t/40), F(9)*1.5+2*np.sin(t/40)], 1).ravel()), ("mono", np.repeat(F(25)*2+2*np.sin(t/90), 1))):
            v = np.clip(np.round(v*32767), -32767, 32767).astype(int); c = halves(v); w = cut(smooth(dec(c)))+np.random.default_rng(1).normal(size=len(c)*M)*1.; busy = np.abs(v) < 32767; print("OUR TEST FILE,", name, "busy", busy.mean().round(2))
            def say(i, r, m, q): u = join(q, 0); print("  pass", i, "miss %.2f / %.2f, half bytes right %.3f, in busy numbers: high byte %.3f, number within 512 %.3f" % (r, m, (q == c).mean(), ((u >> 8) == (v >> 8))[busy].mean(), (np.abs(u-v) < 512)[busy].mean()), flush=True)
            solve(w, say=say)
    if "rivals" in sys.argv:
        for nm in ("SLIM 0", "SLIM 1"):
            w, k = wave(nm); print(nm, "peak of the tone at place", k, "of 4; floor in the wave", round(float(np.median(w[w < -122])), 1), flush=True); a = len(w)//M//3//4*4; q = w[a*M:(a+20000)*M]
            for name, v, kind in (("VOX", q, 0), ("IMA", q, 1), ("VOX, wrong step table", q, 2), ("VOX, backwards", q[::-1], 0), ("VOX, upside down", -q, 0)):
                v = np.roll(v, 1) if name == "VOX, backwards" else v; r = solve(np.ascontiguousarray(v), kind=kind); print("  %-24s miss %.2f, middle miss %.2f" % (name, *r[:2]), flush=True)
    if "whole" in sys.argv:
        for nm in ("SLIM 0", "SLIM 1"):
            w, k = wave(nm); r, m, c, f = solve(w); off = (k+2) % 4; v = join(c, off); np.save(f"{sys.argv[1]}/{nm.replace(' ', '')}.v.npy", v); np.save(f"{sys.argv[1]}/{nm.replace(' ', '')}.c.npy", c); np.save(f"{sys.argv[1]}/{nm.replace(' ', '')}.f.npy", f); print(nm, "miss %.2f, middle %.2f; first number at half byte %d; %d numbers; at or over 32,512: %.3f, at or under -32,512: %.3f" % (r, m, off, len(v), (v >= 32512).mean(), (v < -32512).mean()), flush=True)
