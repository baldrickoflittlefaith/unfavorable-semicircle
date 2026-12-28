"""end.py LOCK.mkv : does LOCK's right side stop before the end, and where? mnat: the file ends about 54.3 s before the end.
Set before the run: the end is seen if the loudness from sample to sample (differences, so a slow drift does not count) falls to under 1/20 at one moment and stays there."""
from common import *
x = sound(sys.argv[1]).astype(float); SR = 48000; B = 11815.4
for ch, n in ((1, "right"), (0, "left")):
    d = np.diff(x[:, ch]); r = np.array([np.sqrt((d[i:i + SR // 10] ** 2).mean()) for i in range(0, len(d) - SR // 10, SR // 10)])
    med = np.median(r); loud = np.nonzero(r > med / 20)[0]
    print(f"{n}: middle loudness of the steps {med:.2e}; last tenth above 1/20 at {loud[-1] / 10:.1f} s of {len(x) / SR:.2f}; after it at most {r[loud[-1] + 2:].max() if loud[-1] + 2 < len(r) else 0:.2e}; first tenth above at {loud[0] / 10:.1f} s")
    if ch == 1: last = loud[-1]
y = x[:, 1].astype(np.float32).copy(); del x, d; a = int(last * SR / 10) - SR
d = np.abs(np.diff(y)); w = np.convolve(d, np.ones(48) / 48, "same"); i = np.nonzero(w > np.median(w[:SR * 600]) / 10)[0][-1]
print(f"finer: last sound at sample {i}, {i / SR:.3f} s; silence after it {(len(y) - i) / SR:.2f} s; that is {i / B:.1f} blocks of 11,815.4 samples from 0:00, or {i / B * 33:,.0f} bytes at 33 a block")
s = y[i + 2000:]; print("height just after the last sound, then 0.1, 0.5, 5 and 50 s later:", [round(float(y[min(len(y) - 1, i + int(t * SR))]), 5) for t in (0.01, .1, .5, 5, 50)])
np.save("/tmp/ufsc_lockright_end.npy", y[i - 4 * SR:])
