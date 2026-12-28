"""slow.py libcef.dll VIDEO N SECOND: test 6. Response of the slowing step: spectrum of the video's sound over that of the wave predicted with its noise (check.py), 240 seconds in pieces of 20 seconds, by cross-spectrum; and power above 181 Hz."""
import sys, subprocess, numpy as np
from check import wav, heights, SEED, START, like
PL = {12: 15961237, 0: 28143578, 3: 1810548}; lib = np.memmap(sys.argv[1], "u1", "r"); N, t = int(sys.argv[3]), float(sys.argv[4]); R = 5760; U = R // 360; n = 43200
x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t), "-t", "240", "-i", sys.argv[2], "-map", "0:a:0", "-af", "pan=mono|c0=c0", "-ar", str(R), "-f", "f32le", "-"], capture_output=True, check=True).stdout, "<f4").astype("f8")
f = START + PL[N] + int(t * 180) - 7; h = heights(wav(lib, f - 10, n // 1 + 20, SEED)); z = np.zeros(len(h) * U); z[::U] = h * U   # the values as separate spikes: the ideal input of a band limiter
M = R * 20; w = np.hanning(M); Z = np.fft.rfft(z[:len(x)]); L = min(len(x), len(z)); a, b = np.fft.rfft(x[:L]), np.fft.rfft(z[:L]); q = np.fft.rfftfreq(L, 1 / R); a[q > 150] = 0; b[q > 150] = 0; c = np.fft.irfft(a * np.conj(b), L); d = int(c.argmax()); d = d - L if d > L // 2 else d
P = Q = S = 0; i = max(0, d); 
while i + M <= len(x) and i - d + M <= len(z): A, B = np.fft.rfft(w * x[i:i + M]), np.fft.rfft(w * z[i - d:i - d + M]); P = P + A * np.conj(B); Q = Q + np.abs(B) ** 2; S = S + np.abs(A) ** 2; i += M // 2
q = np.fft.rfftfreq(M, 1 / R); K = 10; H = np.abs((P.real * 0 + P)[:].reshape(-1)); bins = np.arange(20, 200, .5); r = []
for y in bins: k = (q >= y - .25) & (q < y + .25); s = np.exp(-2j * np.pi * 0 * q[k]); r.append(np.abs(P[k].sum()) / Q[k].sum())
r = 20 * np.log10(np.array(r) / np.median(np.array(r)[(bins > 60) & (bins < 140)])); g = lambda v: float(np.interp(-v, -r[(bins > 150) & (bins < 180)], bins[(bins > 150) & (bins < 180)]))
print(f"LOCUS {N}, second {t:.0f}: response 30 to 163 Hz between {r[(bins >= 30) & (bins <= 163)].min():+.2f} and {r[(bins >= 30) & (bins <= 163)].max():+.2f} dB; -0.5 dB at {g(-.5):.1f}, -3 dB at {g(-3):.2f}, -6 dB at {g(-6):.2f}, -20 dB at {g(-20):.1f} Hz; power 181 to 700 Hz over 20 to 170 Hz {10*np.log10(S[(q > 181) & (q < 700)].sum() / S[(q > 20) & (q < 170)].sum()):.1f} dB"); print("   by Hz:", *(f"{y:.0f}:{v:+.1f}" for y, v in zip(bins, r) if y in (20, 40, 80, 120, 150, 160, 162, 164, 166, 168, 169, 170, 171, 172, 173, 174, 176, 178, 180)))
