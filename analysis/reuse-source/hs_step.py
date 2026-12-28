"""hs_step.py WORK: do other copies of the handshake sit on the rounding steps of ZUFCHO's WebM file? Run from the project folder. See CHECKS.txt, step test."""
import sys, subprocess, numpy as np
from scipy.optimize import least_squares
W = sys.argv[1]; R = 44100; T = "archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/"; S = "one-offs/second-channel/"; Z0 = S+"ZUFCHO-VVUJIxHRHUU.webm"
src = open("analysis/root-source/vorbis_step.py").read(); exec(src[src.index("class Bits"):src.index("pk = packets")])          # the Vorbis reader of root-source
def load(p, ch=0, ss=0, t=6): return np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", p, "-map", "0:a:0", "-af", "pan=mono|c0=c%d" % ch, "-ar", str(R), "-f", "f32le", "-"], capture_output=True).stdout[int(ss*R)*4:int((ss+t)*R)*4], np.float32).astype(float)
def aac(x, rate, pad):
    y = np.r_[np.zeros(pad), x, np.zeros(3000)].astype(np.float32); p = W+"/h.m4a"; subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "f32le", "-ar", str(R), "-ac", "1", "-i", "-", "-c:a", "aac", "-b:a", rate, p], input=y.tobytes(), check=True); return load(p)
subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", Z0, "-map", "0:a:0", "-c", "copy", W+"/zuf.ogg"], check=True)
pk = packets(W+"/zuf.ogg"); idh = pk[0]; ch = idh[11]; bs = (1 << (idh[28] & 15), 1 << (idh[28] >> 4)); books, floors, maps, modes = setup(pk[2], ch); mb = il(len(modes)-1); pk = pk[3:]
long = np.array([modes[(p[0] >> 1) & ((1 << mb)-1)][0] if p else 0 for p in pk]); size = np.where(long, bs[1], bs[0]); M = bs[1]//2; centre = np.r_[0, np.cumsum(size[:-1]//4+size[1:]//4)]
J = np.arange(3, 186); n = np.arange(2*M); win = np.sin(np.pi/2*np.sin(np.pi*(n+.5)/(2*M))**2); TT = np.sqrt(2/M)*win[:, None]*np.cos(np.pi/M*(n[:, None]+.5+M/2)*(J+.5)); K = np.sqrt(M/2)
def step(i):
    r = Bits(pk[i]); r(1); md = modes[r(mb)]; r(2); fl = floors[maps[md[1]][0]]; a = curve(r, fl, books, M); return curve(r, fl, books, M) if ch == 2 else a       # right side
Z = load(Z0, 1); H0, H1 = int(2.80*R), int(3.80*R); blocks = lambda off: [(i, int(centre[i]+off)-M) for i in range(1, len(pk)-1) if long[i-1] and long[i] and long[i+1] and H0-600 < centre[i]+off-M and centre[i]+off+M < H1+600]
lines = lambda x, B: np.array([x[s:s+2*M]@TT for i, s in B])
STEP = {i: step(i) for i in range(len(pk)) if long[i]}; best = (9, 0)
for off in range(-3*M, 3*M+1, 64):
    B = [b for b in blocks(off) if STEP[b[0]] is not None]; q = lines(Z, B)/np.array([STEP[i][J]*K for i, s in B]); best = min(best, (abs(q-np.round(q)).mean(), off))
B = [b for b in blocks(best[1]) if STEP[b[0]] is not None]; st = np.array([STEP[i][J]*K for i, s in B]); C = lines(Z, B); q0 = C/st; k0 = np.round(q0)
print("ZUFCHO: %d long blocks in the handshake, line-up off by %d, distance from whole numbers: middle %.4f, 99%% %.3f ; lines not 0: %.0f%% of %d" % (len(B), best[1], np.median(abs(q0-k0)), np.percentile(abs(q0-k0), 99), 100*(k0 != 0).mean(), k0.size))
zz = C**2; print("   own error from the steps, squared/12, lines not 0 and lines all, share of the sound: %.2e  %.2e" % ((st**2/12)[k0 != 0].sum()/zz.sum(), np.minimum(st**2/12, 1e9).sum()/zz.sum()))
ref = Z[H0-5000:H1+5000]; N = len(ref)
def lineup(x, a, b):
    "x on ZUFCHO's time and loudness, fitted between a and b (samples of the handshake)"
    m = 1 << (N+len(x)).bit_length(); w = np.zeros(N); w[5000+a:5000+b] = ref[5000+a:5000+b]; c = np.fft.irfft(np.fft.rfft(w, m)*np.conj(np.fft.rfft(x, m)), m); e = np.r_[0, np.cumsum(x**2)]; L = b-a
    pos = (5000+a-np.arange(m)) % m; ok = pos < len(x)-L; sc = np.where(ok, c/np.sqrt(np.maximum(e[np.minimum(pos+L, len(x))]-e[np.minimum(pos, len(x))], 1e-2)), 0); k = int(sc.argmax()); k -= m if k > m//2 else 0
    y = np.zeros(N); i0, i1 = max(0, k), min(N, k+len(x)); y[i0:i1] = x[i0-k:i1-k]; F = np.fft.rfftfreq(N, 1/R); Y = np.fft.rfft(y); r = ref[5000+a:5000+b]
    def f(p): z = np.fft.irfft(Y*np.exp(-2j*np.pi*F*p[0]/R), N)[5000+a:5000+b]; return r-z*(r@z)/(z@z)
    p = min((least_squares(f, [d], diff_step=.01, x_scale=.1) for d in (-.4, .1, .4)), key=lambda o: o.cost); z = np.fft.irfft(Y*np.exp(-2j*np.pi*F*p.x[0]/R), N); u = z[5000+a:5000+b]; g = (r@u)/(u@u)
    out = np.zeros(len(Z)); out[H0-5000:H1+5000] = z*g; return out, 2*p.cost/(r@r), k+p.x[0], g
X = {"RUN": (load(T+"Third YouTube/♐RUN.mp4", 0, 0, 3), 0, 1), "DDR DONE": (load(T+"Twitter/♐DDR_DONE.mp4", 0, 0, 3), 0, 1), "CAB": (load(T+"Twitter/CAB series/♐CAB 942 - 713934750742941696.mp4"), 0, .5), "HARVEST": (load(W+"/harv.wav", 0, 0, 2), .5, 1)}
X["DUAL"] = (load(W+"/dual.wav", 0, 0, 2), .5, 1)
zc = Z[H0-4000:H1+3000]; X["ZUFCHO > AAC 96k"] = (aac(zc, "96k", 777), 0, 1); X["ZUFCHO > AAC 64k > 72k"] = (aac(aac(zc, "64k", 777), "72k", 311), 0, 1); X["ZUFCHO > AAC 128k > 64k > 72k"] = (aac(aac(aac(zc, "128k", 99), "64k", 777), "72k", 311), 0, 1)
cc = X["CAB"][0]; X["CAB > AAC 96k"] = (aac(cc, "96k", 777), 0, .5); X["CAB > AAC 64k > 72k"] = (aac(aac(cc, "64k", 777), "72k", 311), 0, .5)
cut16 = np.clip(zc, -1, 1)
def chain(x, rates):
    for i, r in enumerate(rates): x = aac(x, r, 311+466*i)
    return x
for rates in (["128k", "96k"], ["64k", "96k"], ["48k", "96k"], ["40k", "96k"], ["32k", "96k"], ["24k", "96k"]): X["ZUFCHO 16-bit > "+" > ".join(rates)] = (chain(cut16*.88, rates), 0, 1)
dd = X["DUAL"][0]*8
for rates in (["64k", "96k"], ["40k", "96k"], ["32k", "96k"]): X["CAB > "+" > ".join(rates)] = (chain(cc, rates), 0, .5); X["DUAL > "+" > ".join(rates)] = (chain(dd, rates), .5, 1)
if __name__ == "__main__":
  print("distance: whole difference from ZUFCHO, share of the sound. R-Z: the same on the tested lines, in units of ZUFCHO's own error E. H: value (highest of 100 shifts; lines), then H for 60-500, 500-1500, 1500-4000 Hz")
  for nm, (x, a, b) in X.items():
      out = ""
      for h, (u, v) in (("first", (0, .5)), ("second", (.5, 1))):
          if u < a or v > b: out += " | %s: -" % h; continue
          y, d, k, g = lineup(x, int(u*R), int(v*R)-1); I = [j for j, (i, s) in enumerate(B) if s+300 > H0+u*R and s+2*M-300 < H0+v*R]; q = lines(y, B)[I]/st[I]; ok = k0[I] != 0; H = np.cos(2*np.pi*q)[ok].mean(); EE = (st[I]**2/12)[ok].sum(); DD = ((lines(y, B)[I]-C[I])[ok]**2).sum()/EE; C1 = lines(y, B)[I]; rng = []
          for sh in range(1, len(I)):
              for dj in (0, 7, -7, 13, -13): kk = np.roll(np.roll(st[I], sh, 0), dj, 1); rng.append(np.cos(2*np.pi*C1/kk)[ok].mean())
          rng = np.array(rng)[:100]; low = [np.cos(2*np.pi*q)[ok & (J*R/2/M >= lo)[None] & (J*R/2/M < hi)[None]].mean() for lo, hi in ((60, 500), (500, 1500), (1500, 4000))]
          out += " | %s: distance %.1e  R-Z %.2f E  H %.3f (%.3f; %d)  by pitch %s" % (h, d, DD, H, rng.max(), ok.sum(), " ".join("%.2f" % v for v in low))
      print("%-32s%s" % (nm, out))
