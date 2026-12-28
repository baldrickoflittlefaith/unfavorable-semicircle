"""Step 4d: do Vorbis's own setting and the loudness explain where MOTH differs from the noise controls? Run: python -B step4d.py"""
import lib; from step4 import *
def band_lr(y):
    o = []
    for l, h in ((100, 4000), (4000, 10000), (10000, 16000)):
        v = []
        for a in range(0, 660, 60): A = [np.fft.rfft(y[a * SR:(a + 20) * SR, k]) for k in (0, 1)]; f = np.fft.rfftfreq(20 * SR, 1 / SR); m = (f > l) & (f < h); v.append((A[0][m] * np.conj(A[1][m])).real.sum() / np.sqrt((abs(A[0][m]) ** 2).sum() * (abs(A[1][m]) ** 2).sum()))
        o.append(round(float(np.mean(v)), 3))
    return o
if __name__ == "__main__":
    def show(n, y): z = np.stack([undo(y[:, k]) for k in (0, 1)], 1); o, X = tests(z); print(f"{n} | " + " ".join(f"{k} {'/'.join(f'{v:.2f}' for v in vs)}" for k, vs in o.items()) + f" | left-right likeness at 100-4,000, 4,000-10,000, 10,000-16,000 Hz: {band_lr(y)}", flush=True)
    show("MOTH", moth()[:TOT]); s = np.stack([loud(c) for c in source("noise1", []).T], 1).astype(np.float32); s = np.stack([fwd(s[:, k], FB, WET).astype(np.float32) for k in (0, 1)], 1)
    for db, br in ((10, "96k"), (10, "160k"), (5, "96k"), (5, "128k"), (0, "128k")): lib.CODEC["vorbis"][0][3] = br; show(f"noise1, loudness {db} dB, Vorbis {br}", codec(np.clip(10 ** (db / 20) * s, -1, 1), "vorbis"))
