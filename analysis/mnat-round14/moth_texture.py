"""Test 3f: how good can a course be, Audacity's own numbers, and is the sound itself mirrored? Run with scipy: python -B moth_texture.py"""
import sys, subprocess, numpy as np
sys.path.insert(0, "analysis/mnat-round14"); from moth_half import *; from scipy.signal import lfilter
x = load(V["MOTH 0 WebM"], 6900.0, 679); fine = lambda T, t: wave(T - np.abs(t - T), .001, 0., 100., 4.)
def whole(y, off, name, T):
    S = [spec(y[:, k]) for k in (0, 1)]; t = (np.arange(len(S[0])) + .5) * STEP * (W // 2) / SR + W / 4 / SR - off; fr = free(*S); c = fine(T, t); print(f"{name}: free settings right {fr[1]:.2f} dB; the course 0.001, 0, 100, exponent 4, mirrored at {T}: left {score(S[0], c):.2f}, right {score(S[1], c):.2f} ({score(S[1], c) / fr[1]:.0%})")
    for q in (dict(F=.0011), dict(ph=10.), dict(D=90.), dict(D=110.)): p = dict(F=.001, ph=0., D=100.) | q; print(f"     with {q}: right {score(S[1], wave(T - np.abs(t - T), p['F'], p['ph'], p['D'], 4.)):.2f}")
whole(x, .4928, "MOTH 0", 361.8)
rng = np.random.default_rng(8); n = SR * 678; B = 441; y = np.zeros((n, 2), np.float32); c = fine(361.8, (np.arange(0, n, B) + B / 2) / SR); G = (1 - c) / (1 + c)
for ch in (0, 1):
    z = rng.standard_normal(n); Z = [np.zeros(1) for _ in range(ST)]; o = np.zeros(n)
    for i, g in enumerate(G):
        m = z[i * B:(i + 1) * B]; d = m
        for k in range(ST): m, Z[k] = lfilter([-g, 1], [1, -g], m, zi=Z[k])
        o[i * B:(i + 1) * B] = (m + d) / 2
    y[:, ch] = np.clip(o * 6, -1, 1)
p = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-c:a", "libvorbis", "-b:a", "96k", "-f", "webm", "-"], input=y.tobytes(), capture_output=True).stdout; y = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", "-", "-f", "f32le", "-ar", str(SR), "-"], input=p, capture_output=True).stdout, "<f4").reshape(-1, 2); whole(y, 0, "planted", 361.8)
H = 128; N = 512; w = np.hanning(N); e = np.unique(np.geomspace(12, 93, 29).astype(int)); x = x[:, 0:2]; K = (len(x) - N) // H; T = np.zeros((K, len(e) - 1), np.float32)
for ch in (0, 1):
    for a in range(0, K, 4000): i = np.arange(a, min(a + 4000, K)); P = np.abs(np.fft.rfft(x[i[:, None] * H + np.arange(N), ch] * w)) ** 2; T[i] += np.log(np.add.reduceat(P, e, axis=1)[:, :-1] + 1e-9)
k = np.ones(103) / 103; T -= np.stack([np.convolve(v, k, "same") for v in T.T], 1); T /= T.std(0); h = H / SR; o = N / 2 / SR - .4928; T[:int(1 / h)] = 0
n2 = 1 << 19; FT = np.fft.rfft(T, n2, axis=0); mir = np.fft.irfft((FT * FT).sum(1), n2); fwd = np.fft.irfft((np.abs(FT) ** 2).sum(1), n2)          # sum of T[i] T[j] by i + j, and by j - i
s = np.arange(len(mir)); turn = s * h / 2 + o; ok = (turn > 356) & (turn < 368); v = mir[ok]; j = int(np.abs(v).argmax()); rest = np.abs(np.arange(len(v)) - j) > 20; z = (v - v[rest].mean()) / v[rest].std(); print(f"texture, reversed: best turn {turn[ok][j]:.4f} s, {z[j]:.1f} spreads of the other turns; next best {np.abs(z[rest]).max():.1f}; likeness {v[j] / (T ** 2).sum():.4f}")
a = (s * h > 5) & (s * h < 340); u = fwd[a]; zz = (u - u.mean()) / u.std(); print(f"texture, not reversed: best distance {(s * h)[a][zz.argmax()]:.3f} s, {zz.max():.1f} spreads")
