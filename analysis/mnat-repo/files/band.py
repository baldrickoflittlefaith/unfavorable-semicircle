"""band.py SOUND... : up to which pitch does DEPTH's recording reach? mnat: it was cut off steeply at or below 506 Hz before BRINE's hiss was added.
Set before the run. A steep cut-off shows as a fall of 20 dB or more within 50 Hz at one pitch, in 574016 and in DEPTH, where there is no hiss, and nothing but noise above it. Also given: share of the
energy up to 506 Hz. Rival: a voice whose energy simply lies low falls gradually; the share alone (his 99%) does not tell the two apart."""
from common import *
from scipy.signal import welch
for a in sys.argv[1:]:
    f, s, n = (a.split("@") + ["0", "20"])[:3]; x = sound(f, 44100, float(s), float(n)).mean(1); fr, p = welch(x, 44100, nperseg=8820); d = 10 * np.log10(p + 1e-20)
    r = [d[(fr >= u) & (fr < u + 50)].mean() for u in range(50, 6000, 50)]; k = np.diff(r); i = int(np.argmin(k[1:60])) + 1; b = fr >= 40
    print(os.path.basename(f)[:30], s, f"energy from 40 Hz up to 506 Hz {p[b & (fr <= 506)].sum() / p[b].sum():.3f}, 99% below {fr[b][np.searchsorted(np.cumsum(p[b]) / p[b].sum(), .99)]:.0f} Hz")
    print("  level in steps of 100 Hz from 50 to 1,550:", [round(float(v - max(r))) for v in r[::2][:16]], "then at 2, 3, 4, 5 kHz", [round(float(r[int((u - 50) / 50)] - max(r))) for u in (2000, 3000, 4000, 5000)])
    print(f"  steepest fall below 3,000 Hz: {k[i]:.1f} dB from {50 + 50 * i} to {100 + 50 * i} Hz")
