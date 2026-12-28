"""The slow wave of about 342.5 frames in SLIM, as posted: size and phase in red, green, blue.   python analysis/slim-order/wave.py > analysis/slim-order/wave.txt"""
import numpy as np; from periods import raw, slim
V = [raw(f"series/slim-{v}") for v in range(4)]; t = np.arange(len(V[0])); c = []
for q in (342.4, 342.5, 342.6, 342.857):
    e = np.exp(-2j * np.pi * t / q); print("period", q)
    for v in range(4): z = e @ (V[v] - V[v].mean(0)) * 2 / len(t); print(f"  SLIM {v}: size in levels {np.abs(z).round(2)}, phase in degrees {np.degrees(np.angle(z)).round(0)}")
print("by quarter of the video, period 342.5, phase in green"); [print(f"  SLIM {v}", [int(np.degrees(np.angle((np.exp(-2j * np.pi * t / 342.5) * (V[v][:, 1] - V[v][:, 1].mean()))[k:k + 5400].sum()))) for k in range(0, 21600, 5400)]) for v in range(4)]
a, b = slim(); s = np.arange(len(a)); e = np.exp(-2j * np.pi * s / 342.5)
def rem(x, off): u = np.c_[np.cos(2 * np.pi * s / 342.5), np.sin(2 * np.pi * s / 342.5)]; return x - u @ np.linalg.lstsq(u, x, rcond=None)[0]
f = lambda x, y: float(np.sqrt(((x - y) ** 2).sum(1).mean())); print("difference SLIM 0 - SLIM 3 turned back: %.2f levels; with the wave taken out of both: %.2f" % (f(a, b), f(rem(a, 0), rem(b, 0))))
