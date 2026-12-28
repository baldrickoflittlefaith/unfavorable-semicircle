"""coverage.py : which seconds of LOCK's left side, and which bytes of the two programs, has no earlier test used? No sound and no program is read: only the places written in the earlier scripts.
A use is a time span in which a program was compared with, or fitted to, the sound at its place. MARGIN is added on both sides of every use.
Kinds: PLACE = used to find or refine the place or speed; SCORE = a passage scored or sought by itself; WHOLE = used only inside one average over the whole sound (analysis/resampler/run.py)."""
import numpy as np
R = 48000; N = 5836800; P = 32.697826; T0 = 2.64; MARGIN = .25; END = 1643.85; DOOM = 96.87, 1642.6; HS = 1.2, 1643.85
t = lambda p, L: (T0 + (N - p - L) * P / R, T0 + (N - p) * P / R)                 # bytes p to p + L of DOOM3.exe -> seconds
hs = lambda p, L: ((11236452 - p - L) / 1500, (11236452 - p) / 1500)
D = []; H = []
def d(kind, who, spans): D.append((kind, who, spans))
def h(kind, who, spans): H.append((kind, who, spans))
top = 11234624
h("PLACE", "lock-ico, the icon of 256 pixels", [(1.218, 175.98)])
h("SCORE", "lock-ico/online.py, 602 slices of 4,096 bytes, end to end", [hs(a, 4096) for a in range(top + 1024, 0, -4096) if (11236452 - a) / 1500 < 1644.4])
h("SCORE", "mnat-round20/lock20.py, 465 blocks end to end (Unity's player, the same bytes there)", [(372, 372 + 465 * 4096 / 1500)])
h("SCORE", "lock-page/places.py and under_icon.py, 40 pieces of 4 s", [(s, s + 4) for s in range(50, 1650, 40)])
h("SCORE", "lock-ico/lead_find.py, 20 pieces of 4 s", [(s, s + 4) for s in range(60, 1640, 79)])
h("PLACE", "resampler/lock_line.py, windows of 4 s every 8 s", [(s, s + 4) for s in range(3, 1636, 8)])
h("WHOLE", "resampler/run.py, both programs solved together", [(100, 1640)])
d("PLACE", "lock-icons, cube, wheel and three stars", [(374.5, 445.8), (448.6, 532.0), (270.7, 280.8), (317.6, 328.0), (543.0, 552.8)])
d("PLACE", "resampler/lock_line.py, windows of 4 s every 8 s", [(s, s + 4) for s in range(3, 1636, 8)])
d("PLACE", "lock-page/figures, filter learned 1,219 to 1,282 s", [(1219, 1282)])
d("SCORE", "lock-icons/program.py, every second slice of 16,384 bytes", [t(a, 16384) for a in range(0, N - 16384, 32768)])
d("SCORE", "lock-icons/lead_check.py, 40 stretches of 20,000 bytes", [t(p, 20000) for p in range(3440000, N - 20000, 60000)])
d("SCORE", "family-pages/lock_steps.py, 10 stretches of 20,000 bytes", [t(3470000 + 220000 * j, 20000) for j in range(10)])
d("SCORE", "family-pages/lock_figures.py, 20,000 bytes", [t(3910000, 20000)])
d("SCORE", "lock-page/places.py and under_icon.py, 40 pieces of 4 s", [(s, s + 4) for s in range(50, 1650, 40)])
d("SCORE", "checks/lock-sound/lock_doom3.py, 20 pairs of 4,096 bytes", [(s + k * 6000 * P / R, s + (k * 6000 + 4100) * P / R) for s in range(300, 1620, 66) for k in (0, 1)])
n = int(1644.74 * R / P); d("SCORE", "checks/lock-sound/lock_shares.py, 40 pieces of 4,096 bytes", [(a * P / R, (a + 4096) * P / R) for a in np.linspace(100, n - 4196, 40).astype(int)])
d("SCORE", "refute/locksound.py, 80 random passages of 2,048 bytes (seed 7)", [(T0 + a * P / R, T0 + (a + 2048) * P / R) for a in np.random.default_rng(7).integers(0, 2410000 - 2048, 80)])
d("SCORE", "lock-page/doom_stop.py and doom_end.py, the end", [(1500, 1505), (1600, 1605), (1620, 1625), (1630, 1644)])
d("SCORE", "lock-icons/extras.py and mnat-repo/files/font.py, the table of letters and its neighbourhood", [(1519.8, 1550)])
d("SCORE", "lock-ico/with_doom.py, fitted with the icons", [(36, 94), (179.08, 370.78)])
d("WHOLE", "resampler/run.py, both programs solved together", [(100, 1640)])
step = .01; g = np.arange(0, 1644.74, step)
def used(rows, kinds, m=MARGIN):
    u = np.zeros(len(g), bool)
    for k, _, S in rows:
        if k in kinds:
            for a, b in S: u[max(0, int((a - m) / step)):max(0, int(np.ceil((b + m) / step)))] = True
    return u
def runs(free): i = np.flatnonzero(np.diff(np.r_[0, free.astype(int), 0])).reshape(-1, 2); return [(a * step, b * step) for a, b in i]
if __name__ == "__main__":
    for name, rows, (a, b) in (("HEARTHSTONE", H, HS), ("DOOM 3", D, DOOM)):
        ins = (g >= a) & (g < b); print(f"{name}: heard from {a} to {b} s, {b - a:.1f} s")
        for k, who, S in rows: print(f"   {k}  {who}: {100 * (used([(k, who, S)], (k,), 0) & ins).sum() / ins.sum():.1f}% of that time")
        for kinds, word in ((("PLACE", "SCORE", "WHOLE"), "never used by any earlier test"), (("PLACE", "SCORE"), "never scored or fitted by itself (only inside the whole average)")):
            f = runs(~used(rows, kinds) & ins); s = sum(y - x for x, y in f); print(f"   LEFT, {word}, margin {MARGIN} s: {s:.1f} s ({100 * s / (b - a):.1f}%), {len(f)} spans, longest {max([y - x for x, y in f], default=0):.2f} s; spans of 1 s or more: {sum(y - x >= 1 for x, y in f)}")
            if s: print("      ", " ".join(f"{x:.2f}-{y:.2f}" for x, y in f if y - x >= 1))
