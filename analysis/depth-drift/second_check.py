"""Second check of CHECKS.txt. Doesn't use lib.py's measures, only its pieces."""
from lib import pieces, JOIN, P; import sys, subprocess, numpy as np; from scipy.signal import welch, butter, sosfiltfilt
R = 44100; M, _, _ = pieces(); rng = np.random.default_rng(9); ed = 25*2**(np.arange(0, 22)/3); sos = butter(4, [400, 1500], "band", fs=R, output="sos")
def curve(x):
    e = np.convolve(sosfiltfilt(sos, x)**2, np.ones(17640), "valid")[::441]; i = int(np.argmin(e))*441; g, p = welch(x[i:i+17640], R, nperseg=8820, nfft=44100); return [10*np.log10(p[(g >= a) & (g < b)].mean()+1e-16) for a, b in zip(ed, ed[1:])]
A = np.array([curve(m[-48510:]) for m in M]); B = np.array([curve(m[:48510]) for m in M]); z = lambda X: (X-np.median(X, 0))/X.std(0); C = np.corrcoef(z(A), z(B))[:100, 100:]
k = np.array([1+sum(C[a, j] >= C[a, b] for j in range(100) if j not in (a, b)) for a, b in JOIN]); own = [int((C[i] >= C[i, i]).sum()) for i in range(100)]; a, b = np.array(JOIN).T; o = np.mean([C[q[a], q[b]].mean() >= C[a, b].mean() for q in (rng.permutation(100) for _ in range(10000))])
print(f"(i) rank of the 22 true next pieces of 99: median {np.median(k):.1f}, first 5: {(k <= 5).sum()}, first: {(k == 1).sum()}; mean correlation {C[a, b].mean():+.3f}, random orders as high {o:.3f} | start against end of the same piece: median {np.median(own):.1f} of 100")
T = next((P/"archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/Twitter").glob("*574016.mp4")); t = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(T), "-vn", "-ac", "1", "-ar", str(R), "-f", "f32le", "-"], capture_output=True, check=True).stdout, "<f4").astype(float)
x = t[int(1.2*R):int(21*R)][::1]; from scipy.signal import resample_poly; x = resample_poly(x, 1, 60); r = R/60; n = len(x); g, p = welch(x, r, nperseg=int(r)); fr = np.fft.rfftfreq(n, 1/r); amp = np.sqrt(np.interp(fr, g, p))
def wander(x):
    s = int(3*r); q = np.fft.rfftfreq(1 << 15, 1/r); F = np.abs(np.fft.rfft(np.stack([x[i:i+s]*np.hanning(s) for i in range(0, n-s+1, s)]), 1 << 15)); return [[float(q[(q > a) & (q < b)][np.argmax(y[(q > a) & (q < b)])]) for y in F] for a, b in ((45, 65), (130, 150))]
real = wander(x); fake = np.array([[np.ptp(v) for v in wander(np.fft.irfft(amp*(rng.standard_normal(len(fr))+1j*rng.standard_normal(len(fr))), n))] for _ in range(200)])
for i, nm in enumerate(("45 to 65", "130 to 150")): print(f"(ii) strongest line at {nm} Hz in steps of 3 s, 574016: {np.round(real[i], 1).tolist()}, range {np.ptp(real[i]):.1f} Hz | steady noise of the same spectrum: range middle {np.median(fake[:, i]):.1f}, 5% to 95% {np.quantile(fake[:, i], .05):.1f} to {np.quantile(fake[:, i], .95):.1f} Hz; as wide or wider in {np.mean(fake[:, i] >= np.ptp(real[i]))*100:.0f}%")
for j, s in ((35, 1.53), (39, .96)):
    y = M[j-1]; i = int((s-1024/R)*R); print(f"(iii) piece {j}, 10 ms steps from {s-.06:.2f} s, dB of full scale:", [round(float(10*np.log10(np.mean(y[i+h*441:i+(h+1)*441]**2)+1e-12))) for h in range(-6, 7)])
