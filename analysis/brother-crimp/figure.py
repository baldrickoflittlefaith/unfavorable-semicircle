"""spectrograms.png, and two sound files to compare by ear: ⊕BROTHER 2 from 2:28 to 2:46, and the nearest-looking 2.9 s of CRIMP slowed 6.17 times like a tape, so that its 6,374 Hz lands on ⊕BROTHER's 1,034 Hz."""
from common import *; from scipy.signal import resample, spectrogram; import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
Q = 6374/1034; B = read("SNB 2")[148*SR:166*SR, 0]; C = read("CRIMP")[int(30.3*SR):int(30.3*SR+18*SR/Q), 0]; C = resample(C, len(B)); F = np.fft.rfft(C); F[int(2400*18):] = 0; C = np.fft.irfft(F, len(B)); B = B/B.std(); C = C/C.std()
BG, INK, DIM = "#0c0c0c", "#f3f3f1", "#a5a5a2"; plt.rcParams.update({"font.family": "Noto Sans", "font.size": 15, "figure.facecolor": BG, "axes.facecolor": BG, "savefig.facecolor": BG, "text.color": INK, "axes.labelcolor": DIM, "xtick.color": DIM, "ytick.color": DIM})
fig, ax = plt.subplots(2, 1, figsize=(12, 9), sharey=True, layout="constrained")
for a, x, t0, k, n in ((ax[0], B, 148, 1, "Stabilitory Newing, BROTHER 2, left side, 2:28 to 2:46"), (ax[1], C, 30.3, Q, "CRIMP, left side, 0:30.3 to 0:33.2, slowed 6.17 times like a tape")):
    f, t, S = spectrogram(x, SR, nperseg=2048, noverlap=1536); m = f < 2500; D = 10*np.log10(S[m]+1e-12); a.pcolormesh(t/k+t0, f[m], D, cmap="magma", vmin=np.percentile(D, 99.8)-50, vmax=np.percentile(D, 99.8), shading="auto", rasterized=True); a.set_title(n, loc="left"); a.set_ylabel("Hz"); a.set_xlabel("seconds in the video")
fig.savefig(H+"/spectrograms.png", dpi=90)
for x, n in ((B, "brother2-from-2m28"), (C, "crimp-from-0m30-slowed-6.17")): subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-b:a", "160k", f"{H}/{n}.mp3"], input=(.15*x).clip(-1, 1).astype(np.float32).tobytes())
