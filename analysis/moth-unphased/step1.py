"""Step 1: the effect against its formula, and the exact inverse. Run: MU=work-folder python -B step1.py"""
from lib import *
rng = np.random.default_rng(1); worst = 0
for c, fb, wet in ((.23, .9, 1), (.05, .5, .5), (.004, .9, 1), (.02, -.7, .5), (.1, .99, .8)):
    g = (1 - c) / (1 + c); n = 1 << 21; x = np.zeros(n); x[0] = 1; y = fwd(x, fb, wet, g=g); f = np.fft.rfftfreq(n, 1 / SR); H = np.fft.rfft(y); m = (f > 50) & (f < 20000); u = np.pi * f[m] / SR
    A = np.exp(-48j * np.arctan(np.tan(u) / c)); h = wet * A / (1 - fb * np.exp(-2j * u) * A) + 1 - wet; e = np.abs(20 * np.log10(np.abs(H[m]) / np.abs(h))).max(); worst = max(worst, e); print(f"c {c}, feedback {fb}, wet {wet}: largest difference {e:.4f} dB")
print("1a", "met" if worst < .1 else "MISSED")
x = rng.standard_normal(int(678.08 * SR)).astype(np.float32); low = 999
for fb in (.5, .9, .99):
    v = inv(fwd(x, fb), fb); e = [20 * np.log10(x[a:a + SR].std() / (v[a:a + SR] - x[a:a + SR]).std()) for a in range(2 * SR, len(x) - 3 * SR, 5 * SR)]; low = min(low, min(e)); print(f"moving course, feedback {fb}, wet 1: error at least {min(e):.1f} dB below the sound")
print("1b", "met" if low > 40 else "MISSED")
