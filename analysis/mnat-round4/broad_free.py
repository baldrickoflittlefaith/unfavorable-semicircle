"""broad_free.py AUDIO FOLDER HP.tsv : BROAD's bytes without the file, with a free layer under 480 Hz; tested where the file is known. One-sided limits after mnat (hull_ue4.rs, MIT, Copyright (c) 2026 MaheshNat). Marks: CHECKS.txt, step 7"""
import sys; sys.path.insert(0, "../broad-rest"); from common import *
from box import load as wav; from scipy.signal import correlate
RR = 4419.1909; F = load(sys.argv[2]); xw = np.asarray(wav(sys.argv[1] + "/broad0.w.wav", 0)[0]); xm = np.asarray(wav(sys.argv[1] + "/broad0.m.wav", 0)[0]); a = xw[200 * FS:204 * FS]; b = xm[200 * FS - 5000:204 * FS + 5000]; lag = int(correlate(b, a, "valid", "fft").argmax()) - 5000; print("MP4 later than WebM by", lag, "samples; lowest and highest:", [np.quantile(v[::50], [.02, .999]).round(3).tolist() for v in (xw, xm)])
sc = 127.; n = FS // 2; M = 2048; OSS = 4; pad = 64; rows_ = [l.split("\t") for l in open(sys.argv[3])]; sel = [r for r in rows_ if r[4] == "1" and r[5].strip() == "1"][::9][:64]
N = M * OSS; f = torch.fft.rfftfreq(N, 1 / (OSS * RR), device=dev); HB = OSS * (.5 * (1 - torch.cos(np.pi * ((.98 * RR / 2 - f) / (.04 * RR / 2)).clamp(0, 1)))); LOW = (f < 480).float(); ff = lambda v, H: torch.fft.irfft(torch.fft.rfft(v) * H, N); w = torch.hann_window(N, device=dev)
def up(b): u = torch.zeros(len(b), N, device=dev); u[:, ::OSS] = b - 128; return ff(u, HB)
def solve(z, g, it=1200, free=True):
    b = torch.full((len(z), M), 90., device=dev); B = torch.zeros(len(z), N, device=dev) + 128.; yb, yB = b, B; t = 1.; pull = .02
    for i in range(it):
        m = g * up(yb) + yB; e = m - z; e = torch.where((m < 0) & (z < 15), 0 * e, torch.where((m > 255) & (z > 240), 0 * e, e)) if i > 300 else torch.where(z < 2, e.clamp(min=0), torch.where(z > 253, e.clamp(max=0), e)); G = g * ff(e, HB)[:, ::OSS]; nb = (yb - (G / OSS + pull) / (2.2 * g * g)).clamp(0, 255); nB = yB - ff(e, LOW) / 2.2 if free else yB - e.mean(1, keepdim=True) / 2.2; t2 = .5 * (1 + (1 + 4 * t * t) ** .5); yb = nb + (t - 1) / t2 * (nb - b); yB = nB + (t - 1) / t2 * (nB - B); b, B, t = nb, nB, t2
        if i % 150 == 149: pull = .6 / (b + 12); t = 1.
    return b, B
hpb = lambda v: torch.fft.irfft(torch.fft.rfft(v - v.mean(1, keepdim=True)) * (torch.fft.rfftfreq(M, 1 / RR, device=dev) > 520).float(), M)
def heights(x, t0): k = (t0 + np.arange(N) / (OSS * RR)) * FS; i = np.floor(k).astype(int); s0 = i[0] - 40; from box import at; return at(x[s0:i[-1] + 40].astype(float), k - s0) * sc + 128
T = []; Z = {"WebM": [], "MP4": [], "both": []}; rng = np.random.default_rng(0)
for r in sel:
    t = float(r[0]) + .5; y, t1 = wave(xw * 1., t, n) if False else (torch.tensor(xw[int(round(t * FS)):int(round(t * FS)) + n].astype("f4") * sc + 128, device=dev), round(t * FS) / FS); q, v = place(F[r[1]], y, float(r[2]) + (t1 - float(r[0])) * RR, 1.)
    k = int(np.ceil(q)) + 4; t0 = t1 + (k - q) / RR; tr = F[r[1]][k:k + M]
    if len(tr) < M or tr.std() < 20: continue
    zw = heights(xw, t0); zm = heights(xm, t0 + lag / FS); T.append(tr.astype("f4")); Z["WebM"].append(zw); Z["MP4"].append(zm); Z["both"].append((zw + zm) / 2)
T = torch.tensor(np.array(T), device=dev); c = slice(100, M - 100); print("windows", len(T))
def show(nm, b): e = (b - T)[:, c].abs(); h = [hpb(v)[:, c] for v in (b, T)]; r = (h[0] * h[1]).sum(1) / h[0].norm(dim=1) / h[1].norm(dim=1); q = lambda v: [round(float(x), 3) for x in torch.quantile(v, torch.tensor([.25, .5, .75], device=dev))]; print("%-34s bytes within 3: %.2f, 10: %.2f, 30: %.2f | middle error %.1f | likeness over 520 Hz, quarters %s | windows at 0.95: %d" % (nm, (e < 3).float().mean(), (e < 10).float().mean(), (e < 30).float().mean(), e.median(), q(r), (r > .95).sum())); return r
for k, z in Z.items():
    z = torch.tensor(np.array(z), dtype=torch.float32, device=dev); b, B = solve(z, .9); r = show(k + ", free layer", b); P = torch.roll(b, 1, 0); 
    if k == "both": show("CONTROL, answers of other windows", P); cutoff = ((z > 2) & (z < 253)).float().mean(1); print("likeness in thirds by share inside the limits:", [round(float(x.median()), 3) for x in r[cutoff.argsort()].chunk(3)], "shares", [round(float(x.median()), 2) for x in cutoff.sort()[0].chunk(3)])
Y = (.9 * up(T) + 128).clamp(0, 255); b, B = solve(Y, .9); show("MADE: perfect sound, no layer", b)
