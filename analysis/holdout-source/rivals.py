"""rivals.py READING.mp3 : step 8 of CHECKS.txt. The same sound in five number formats, through the same chain and coding, solved by the same program. Needs chain_control.npz in HOLDOUT_OUT (control.py)."""
import subprocess
from chain import *
import chain as K
g0 = np.random.default_rng(33); d = np.load(OUT+"chain_measured.npz"); nodes, k, C = d["nodes"], d["k"], float(d["C"]); e = np.load(OUT+"chain_control.npz")
def dith(x):
    c = [2.033, -2.165, 1.959, -1.590, .6149]; b = [0.]*5; o = np.zeros(len(x)); q = g0.random(len(x))+g0.random(len(x))-1
    for i in range(len(x)): xe = x[i]+sum(p*r for p, r in zip(c, b)); u = np.floor(xe+q[i]+.5); o[i] = u; b = [xe-u]+b[:-1]
    return o
sp = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", sys.argv[1], "-ac", "1", "-ar", "44100", "-f", "f32le", "-"], capture_output=True).stdout, "<f4").astype(float); a = int(np.argmax(np.convolve(sp**2, np.ones(1300), "valid"))); s = sp[a:a+1300]; s = s/abs(s).max()*8000; z = np.zeros(1300)
st = lambda f: np.stack([f(s), f(z)], 1); b24 = lambda t: np.frombuffer(np.ascontiguousarray(t.astype("<i4")).tobytes(), "u1").reshape(-1, 4)[:, :3].ravel()
FM = {"16 bit, low first": np.frombuffer(st(lambda x: dith(dith(x))).astype("<i2").tobytes(), "u1"), "16 bit, high first": np.frombuffer(st(lambda x: dith(dith(x))).astype(">i2").tobytes(), "u1"), "24 bit": b24(st(lambda x: dith(x*256))), "32-bit floating": np.frombuffer((st(lambda x: dith(dith(x)))/32768).astype("<f4").tobytes(), "u1"), "32-bit whole": np.frombuffer(st(lambda x: dith(dith(x*65536.))).astype("<i4").tobytes(), "u1")}
I0 = [I[c] for c in "abcde"]; r = Run("abcde"); V0 = np.zeros(r.N); by = {}
for g, (nm, b) in zip(I0, FM.items()): i = np.flatnonzero(r.let == g); i = i[(r.j[i] % 4 == 1).argmax():]; m = min(len(i), len(b)); V0[i[:m]] = (b[:m].astype(float)-128)/128
w0 = np.clip(r.f(V0, np.interp(r.q, nodes, k, right=0)), -C, C); P = [w0[S[g]-r.s0:S[g]-r.s0+44106] for g in I0]; row = g0.permutation(np.repeat(range(5), 60)); full = np.concatenate([P[q] for q in row])
subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "s16le", "-ar", "44100", "-ac", "1", "-i", "-", "-c:a", "libmp3lame", "-b:a", "128k", OUT+"riv.mp3"], input=(full*32767).astype("<i2").tobytes(), check=True); subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", OUT+"riv.mp3", "-c:a", "libvorbis", "-b:a", "80k", OUT+"riv.ogg"], check=True)
o = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", OUT+"riv.ogg", "-f", "f32le", "-"], capture_output=True).stdout, "<f4").astype(float); yc = np.zeros(NS)
for q, g in enumerate(I0): yc[S[g]+3:S[g]+44103] = np.mean([o[i*44106:i*44106+44106] for i in np.flatnonzero(row == q) if (i+1)*44106 <= len(o)], 0)[3:44103]
nc[I0] = 60
for c, nm in zip("abcde", FM):
    r = Run(c, y=yc); v, m = decode(r, e["k"], e["nodes"], e["h"], e["dc"], float(e["C"]), False, False, stages=((8, 150), (4, 300))); b = v[r.let == I[c]][:4996]; b = b[:len(b)//4*4].reshape(-1, 4) > 0
    n1 = [np.mean(b[:, a] == b[:, a+1]) if a < 3 else np.mean(b[:-1, 3] == b[1:, 0]) for a in range(4)]; u = b[:, int(np.argmax(n1))]; f = [np.mean(u[t:] != u[:-t]) for t in range(1, 6)]
    ok = max(n1) >= .985 and sorted(n1)[2] <= .7 and max(abs(np.array(f)-[.82, .27, .61, .44, .5])) <= .06
    print("%-20s miss %.0f/1000; neighbours on one side %s; changes %s  %s" % (nm, list(m.values())[0], np.round(n1, 2), np.round(f, 2), "as HOLDOUT" if ok else "REFUSED"), flush=True)
