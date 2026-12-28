"""Follow-up of test 2: what does the detector hear in three knock sounds?   PY -B knocks17b.py SILERO.onnx FOLDER > knocks17b.txt"""
import sys; from common17 import *
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
R = 16000; rng = np.random.default_rng(18); S = seasons(); K = [(f, t) for f, t in S["12"].values()]; X = [dec(D + f) for f, _ in K]; vad = Vad(sys.argv[1])
def dis(x, n=R // 2):
    o = np.zeros(len(x) + n); w = np.hanning(n)
    for a in range(0, len(x) - n, n // 2): F = np.fft.rfft(x[a:a + n] * w); o[a:a + n] += np.fft.irfft(np.abs(F) * np.exp(2j * np.pi * rng.random(len(F))), n)
    return o[:len(x)]
q = sorted((round(vad(dis(x))[0], 2) for x in X), reverse=True); print("knocks with disordered phases:", q[:8], "over 0.1:", sum(v > .1 for v in q)); q = sorted((round(vad(x[::-1])[0], 2) for x in X), reverse=True); print("knocks backwards:", q[:8])
for s, w in (("15", None), ("20", "odd music")): q = sorted((round(vad(dec(D + f)[:60 * R])[0], 2) for f, t in S[s].values() if w is None or t == w), reverse=True); print("season", s, len(q), "sounds:", q[:8], "over 0.1:", sum(v > .1 for v in q))
def track(y):
    y = y - y.mean(); y = (y / np.abs(y).max() * .9).astype("f4"); st = np.zeros((2, 1, 128), "f4"); c = np.zeros(64, "f4"); p = []
    for i in range(0, len(y) - 511, 512): b = y[i:i + 512]; o, st = vad.m.run(None, {"input": np.concatenate([c, b])[None], "state": st, "sr": np.array(16000, "i8")}); c = b[-64:]; p.append(float(o[0, 0]))
    return np.array(p)
def pitch(x, t):
    a = int(t * R); q = x[a:a + 1280]; q = q - q.mean(); b = [np.corrcoef(q[:640], q[k:k + 640])[0, 1] for k in range(R // 350, R // 75 + 1)]; return max(b), R / (R // 350 + int(np.argmax(b)))
V = [vad(x)[0] for x in X]; o = np.argsort(V)[::-1][:4]; fig, ax = plt.subplots(4, 1, figsize=(14, 13), facecolor="#0c0c0c")
for i, j in enumerate(o):
    x = X[j]; p = track(x); on = np.flatnonzero(p > .5) * 512 / R; runs = np.split(on, np.flatnonzero(np.diff(on) > .1) + 1); print(K[j], "%.1f s, share %.2f; runs (s):" % (len(x) / R, V[j]), [(round(float(r[0]), 2), round(float(r[-1]) + .032, 2)) for r in runs if len(r)][:20])
    tt = np.arange(0, len(x) / R - .1, .02); pc = np.array([pitch(x, t) for t in tt]); inn = np.array([p[min(len(p) - 1, int(t * R / 512))] > .5 for t in tt]); print("   pitched moments (likeness 0.5 or more): where the detector says speech %.2f, elsewhere %.2f; middle pitch there %.0f Hz" % ((pc[inn, 0] >= .5).mean(), (pc[~inn, 0] >= .5).mean(), np.median(pc[inn & (pc[:, 0] >= .5), 1]) if (inn & (pc[:, 0] >= .5)).any() else 0)); print("   level where it says speech %.1f dB, whole sound %.1f dB" % tuple(20 * np.log10(np.sqrt((v ** 2).mean())) for v in (x[np.repeat(p > .5, 512).nonzero()[0]], x)))
    ax[i].specgram(x + rng.normal(size=len(x)) * 1e-7, 512, R, noverlap=384, cmap="magma", vmin=-140, vmax=-60); ax[i].plot(np.arange(len(p)) * 512 / R, 6000 + p * 1500, color="#6cf", lw=.8); ax[i].tick_params(colors="#ddd"); ax[i].set_title(K[j][0][-15:-4] + "  blue line: detector", color="#ddd")
plt.tight_layout(); plt.savefig(sys.argv[2] + "/knocks.png", dpi=75)
