"""dual_pieces.py FILE: is DUAL's audible whirr the sentence, slowed by laying short pieces? Marks in CHECKS.txt."""
import sys, subprocess, numpy as np
from scipy.signal import butter, sosfiltfilt
SR = 5000; S = "THERE IS ALWAYS MORE "; TC = .0566926; TG = 1/42.7265
x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-nostdin", "-i", sys.argv[1], "-t", "80", "-vn", "-af", "pan=mono|c0=c0", "-ar", str(SR), "-f", "f32le", "-"], stdout=subprocess.PIPE).stdout, "<f4").astype(float)
low = butter(4, 8.2, fs=SR, output="sos"); band = butter(3, (10, 130), "band", fs=SR, output="sos"); a, b = 40*SR, 52*SR; t = np.arange(a-SR, b+SR)/SR
L = sosfiltfilt(low, x)[a:b]; Y = sosfiltfilt(band, x)[a:b]
def text(s, sig):
    """the wave of the text at 420 points a round, evenly blurred by sig characters"""
    v = np.repeat([float(ord(c)-128) for c in s], 20); k = np.fft.rfftfreq(420, 1/20.); return np.fft.irfft(np.fft.rfft(v)*np.exp(-2*(np.pi*k*sig)**2), 420)
def wave(w, tc): p = (tc % 21)*20; i = p.astype(int); f = p-i; return w[i % 420]*(1-f)+w[(i+1) % 420]*f
def cor(u, v): u = u-u.mean(); v = v-v.mean(); return u@v/np.sqrt(u@u*(v@v))
def pieces(w, ps, pg, R, g):
    """piece j is centred on j*TG and runs R times faster than the slowed text; neighbours cross-fade over the share g of TG"""
    u = t/TG+pg; j = np.floor(u+.5); d = (u-j)*TG; near = lambda jj: wave(w, ps+((jj-pg)*TG+(t-(jj-pg)*TG)*R)/TC)
    y = near(j)
    if g > 0:
        e = .5-np.abs(d)/TG; m = np.where(e < g/2, .5-e/g, 0.); o = near(j+np.sign(d)); y = y*(1-m)+o*m
    return y
def score(w, ps, pg, R, g): return cor(sosfiltfilt(band, pieces(w, ps, pg, R, g))[SR:-SR], Y)
w0 = text(S, .45); ps = max((cor(sosfiltfilt(low, wave(w0, t/TC+p))[SR:-SR], L), p) for p in np.arange(0, 21, .05)); print("start of the sentence from the part under 8.2 Hz: %.2f characters, agreement %.4f" % (ps[1], ps[0]))
best = max((score(text(S, .3), ps[1], pg, R, g), pg, R, g, .3) for R in np.arange(2, 30, 1.) for pg in np.arange(0, 1, .1) for g in (0, .5)); print("coarse", [round(float(v), 3) for v in best])
for step in (1, .3, .1):
    for _ in range(2):
        s0, pg, R, g, sig = best; P = ps[1]
        best = max([best]+[(score(text(S, max(.02, sig+a)), P, pg+c, R+d, min(1, max(0, g+e))), pg+c, R+d, min(1, max(0, g+e)), max(.02, sig+a)) for a in (-.15*step, 0, .15*step) for c in (-.05*step, 0, .05*step) for d in (-.6*step, 0, .6*step) for e in (-.25*step, 0, .25*step)])
        for q in np.arange(-.3, .31, .1)*step:
            z = score(text(S, best[4]), ps[1]+q, *best[1:4])
            if z > best[0]: ps = (ps[0], ps[1]+q); best = (z,)+best[1:]
s0, pg, R, g, sig = best
print("pieces: agreement %.4f from 10 to 130 Hz | original speed %.2f times higher = %.1f characters a second | cross-fade %.2f of a piece | blur %.2f characters" % (s0, R, R/TC, g, sig))
print("plain slowing, no pieces: %.4f" % score(text(S, sig), ps[1], pg, 1., 0))
rng = np.random.default_rng(1); q = sorted(max(score(text("".join(rng.permutation(list(S))), sig), ps[1]+k, pg, R, g) for k in (0,)) for _ in range(300)); print("300 other orders of the characters: best %.4f, middle %.4f" % (q[-1], q[150]))
for r in (5, 8, 9, 10, 10.5, 11, 11.34, 12, 13, 15, 20): print("  speed %.2f: %.4f" % (r, max(score(text(S, sig), ps[1], c, r, g) for c in pg+np.arange(-.1, .11, .02))))
print("speed again, with the blur chosen anew each time:")
for r in (4, 4.5, 5, 5.25, 5.5, 5.67, 5.85, 6, 6.25, 6.5, 7, 7.5): z = max((score(text(S, h), ps[1]+q, c, r, gg), h, gg) for h in (.2, .35, .5, .65, .8, 1.) for q in (-.1, 0, .1) for c in pg+np.arange(-.04, .041, .02) for gg in (.03, .3)); print("  %.2f times, %.1f characters a second: %.4f with blur %.2f, cross-fade %.2f" % (r, r/TC, *z))
# kept aside: the same numbers, nothing fitted, 50 s later and in higher bands
def later(c0, lo, hi, s=S):
    global t
    t = np.arange((c0-1)*SR, (c0+13)*SR)/SR; f = butter(3, (lo, hi), "band", fs=SR, output="sos"); X = sosfiltfilt(f, x)[c0*SR:(c0+12)*SR]; return cor(sosfiltfilt(f, pieces(text(s, sig), ps[1], pg, R, g))[SR:-SR], X)
print("kept aside, nothing fitted:", [(c0, "%d to %d Hz" % h, round(float(later(c0, *h)), 3)) for c0 in (20, 40, 60) for h in ((10, 130), (130, 300), (300, 1000))])
print("  backwards sentence, 60 s, 10 to 130 Hz: %.3f" % later(60, 10, 130, S[::-1]))
