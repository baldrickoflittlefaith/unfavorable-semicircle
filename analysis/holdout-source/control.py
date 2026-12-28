"""control.py READING.mp3 : our own stereo sounds (speech, noise, tone, silence; second channel silent, saved twice with Audacity's filter) through HOLDOUT's chain, MP3 and Vorbis, 60 copies averaged, read back by the same program. Needs chain_measured.npz; writes chain_control.npz."""
import subprocess
from chain import *
g0 = np.random.default_rng(21); d = np.load(OUT+"chain_measured.npz"); nodes, k, h, dc, C = [d[x] for x in ("nodes", "k", "h", "dc", "C")]; C = float(C)
def dith(x):
    c = [2.033, -2.165, 1.959, -1.590, .6149]; e = [0.]*5; o = np.zeros(len(x)); q = g0.random(len(x))+g0.random(len(x))-1
    for i in range(len(x)): xe = x[i]+sum(a*b for a, b in zip(c, e)); u = np.floor(xe+q[i]+.5); o[i] = u; e = [xe-u]+e[:-1]
    return o
wav = lambda p: np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-ac", "1", "-ar", "44100", "-f", "f32le", "-"], capture_output=True).stdout, "<f4").astype(float)
sp = wav(sys.argv[1]); a = int(np.argmax(np.convolve(sp**2, np.ones(1300), "valid"))); s = sp[a:a+1251]; m = 1251
x = dith(dith(np.r_[s/abs(s).max()*9000, g0.normal(size=m)*4000, 3000+5000*np.sin(2*np.pi*np.arange(m)*.1183), np.zeros(m)])); z = dith(dith(np.zeros(len(x)))); I0 = [I[c] for c in "abcd"]
by = np.frombuffer(np.stack([x, z], 1).astype("<i2").tobytes(), "u1"); j1 = int(np.ceil((S[I0[0]]-c0)/8.82)); j1 += (1-j1) % 4
r = Run("abcd"); V0 = np.zeros(r.N); V0[j1-r.j0:j1-r.j0+len(by)] = (by.astype(float)-128)/128; w0 = np.clip(r.f(V0, np.interp(r.q, nodes, k, right=0)), -C, C); P = [w0[S[g]-r.s0:S[g]-r.s0+44106] for g in I0]; row = g0.permutation(np.repeat(range(4), 60)); full = np.concatenate([P[q] for q in row])
subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "s16le", "-ar", "44100", "-ac", "1", "-i", "-", "-c:a", "libmp3lame", "-b:a", "128k", OUT+"ctl.mp3"], input=(full*32767).astype("<i2").tobytes(), check=True); subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", OUT+"ctl.mp3", "-c:a", "libvorbis", "-b:a", "80k", OUT+"ctl.ogg"], check=True)
o = wav(OUT+"ctl.ogg"); yc = np.zeros(NS)
for q, g in enumerate(I0): yc[S[g]+3:S[g]+44103] = np.mean([o[i*44106:i*44106+44106] for i in np.flatnonzero(row == q) if (i+1)*44106 <= len(o)], 0)[3:44103]
nc[I0] = 60; rd = Run("d", y=yc); vl = {"d": np.where(V0[rd.j-r.j0] > 0, 127/128, -1.)}; k, h, dc, _ = calib(vl, {"d": rd}, nodes, k, h, C, 3, {"d": 1.}, verbose=False)
for _ in range(3): vl["d"] = solve2(rd, vl["d"], np.interp(rd.q, nodes, k, right=0), h, dc, C, pr(True, True), 3, 80, box=False); k, h, dc, _ = calib(vl, {"d": rd}, nodes, k, h, C, 2, {"d": 1.}, verbose=False)
np.savez(OUT+"chain_control.npz", nodes=nodes, k=k, h=h, dc=dc, C=C); nb = lambda v: np.corrcoef(v[1:], v[:-1])[0, 1]
for c, nm in zip("abc", ("speech", "noise", "tone")):
    r = Run(c, y=yc); v, m = decode(r, k, nodes, h, dc, C, False, True); l, H, j = numbers(r, v, I[c]); t = x[(j-j1)//4]; Th = np.floor(t/256); print("%-7s numbers %.2f like the true ones; high bytes wrong by %.1f units, low by %.1f; neighbours %.2f, true %.2f" % (nm, np.corrcoef(256*np.round(H)+l, t)[0, 1], np.sqrt(np.mean((H-Th)**2)), np.sqrt(np.mean((l-t % 256)**2)), nb(H), nb(Th)), flush=True)
