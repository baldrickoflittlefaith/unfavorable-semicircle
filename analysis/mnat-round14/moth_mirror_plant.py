"""Test 3m: would the reversal tests find a sound that runs backwards? MOTH's first half and itself reversed, through Vorbis. Run with scipy: python -B moth_mirror_plant.py"""
import sys, subprocess, numpy as np
sys.path.insert(0, "analysis/mnat-round14"); from moth_turn import *
x = load(V["MOTH 0 WebM"], 6900.0, 679); c = int((361.83 + .4928) * SR)
def texture(x, name):
    H, N = 128, 512; w = np.hanning(N); e = np.unique(np.geomspace(12, 93, 29).astype(int)); K = (len(x) - N) // H; T = np.zeros((K, len(e) - 1), np.float32)
    for ch in (0, 1):
        for a in range(0, K, 4000): i = np.arange(a, min(a + 4000, K)); T[i] += np.log(np.add.reduceat(np.abs(np.fft.rfft(x[i[:, None] * H + np.arange(N), ch] * w)) ** 2, e, axis=1)[:, :-1] + 1e-9)
    k = np.ones(103) / 103; T -= np.stack([np.convolve(v, k, "same") for v in T.T], 1); T /= T.std(0); h = H / SR; T[:int(1 / h)] = 0; FT = np.fft.rfft(T, 1 << 19, axis=0); m = np.fft.irfft((FT * FT).sum(1), 1 << 19); turn = np.arange(len(m)) * h / 2 + N / 2 / SR - .4928
    ok = (turn > 356) & (turn < 368); v = m[ok]; j = int(np.abs(v).argmax()); r = np.abs(np.arange(len(v)) - j) > 20; print(f"{name}: texture, best turn {turn[ok][j]:.3f} s, {(v[j] - v[r].mean()) / v[r].std():.1f} spreads, next {np.abs((v[r] - v[r].mean()) / v[r].std()).max():.1f}")
def wave(x, name):
    x = x.astype(np.float64)
    for k in (0, 1): f_ = np.fft.rfft(x[:, k]); f_[:int(500 * len(x) / SR)] = 0; x[:, k] = np.fft.irfft(f_, len(x))
    o = []
    for u in (10, 30, 60, 100, 150, 200, 250, 300):
        p = x[c - (u + 5) * SR:c - u * SR, 0][::-1]; q = x[c + int((u - 1.5) * SR):c + int((u + 6.5) * SR), 0]; n = 1 << 20; r = np.fft.irfft(np.fft.rfft(q, n) * np.conj(np.fft.rfft(p, n)), n)[:len(q) - len(p)]; s = np.append(0, np.cumsum(q ** 2)); o.append(round(float(np.abs(r / np.sqrt((p ** 2).sum() * np.maximum(s[len(p):-1] - s[:-len(p) - 1], 1e-9))).max()), 3))
    print(f"{name}: wave, reversed, at 10 to 300 s from the turn: {o}")
y = np.concatenate([x[:c], x[:c][::-1]])[:len(x)]; p = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-c:a", "libvorbis", "-b:a", "96k", "-f", "webm", "-"], input=y.tobytes(), capture_output=True).stdout; y = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", "-", "-f", "f32le", "-ar", str(SR), "-"], input=p, capture_output=True).stdout, "<f4").reshape(-1, 2)
for z, n in ((x, "MOTH 0"), (y, "planted, runs backwards")): texture(z, n); wave(z, n)
