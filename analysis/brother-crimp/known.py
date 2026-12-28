"""Test 1 on copies already known. PY -B known.py > known_wave.txt"""
from common import *
def go(name, B, A, lo, hi, true, ts, ch, top, topA, **k):
    w = Wave(B, A, ts, chB=(ch[0],), chA=(ch[1],), top=top, topA=topA, **k); qs = w.speeds(lo, hi); R = np.array([w.run(q) for q in qs]); s = abs(R[:, :, 0]); print(f"{name}: true speed {true}; {len(ts)} pieces of {w.d(true):.2f} s, up to {w.f(true):.0f} Hz, {len(qs)} speeds {lo} to {hi}")
    ok = 0
    for i in range(len(ts)):
        j = s[:, i].argmax(); far = abs(np.log(qs/true)) > .01; good = abs(qs[j]/true-1) < .004; ok += good; print(f"   piece at {ts[i]:8.2f} s: best {s[j, i]:.3f} at {qs[j]:.3f} times slower, {R[j, i, 1]:.3f} s in the fast one{' backwards' if R[j, i, 3] else ''}; best at any wrong speed {s[far, i].max():.3f}")
    print(f"   right speed for {ok} of {len(ts)}", flush=True)
c = read("CLEAN 0"); cut = lambda a, b: c[int(a*SR):int(b*SR)]
z = lambda n, L: np.linspace(1, L-6, n)
go("CLEAN 0, 2.65 s stretch in the 42 s one", cut(42.2, 84.5), cut(2.4, 5.6), 1, 64, 16.005, z(8, 42), (0, 0), 1100, 17500)
go("CLEAN 0, 10.57 s stretch in the 725 s one", cut(725.4, 1055), cut(10.3, 21.4), 1, 64, 31.25, z(8, 320), (0, 0), 550, 17500)
go("CLEAN 0, 0.67 s stretch in the 42 s one", cut(42.2, 84.5), cut(.4, 1.6), 1, 80, 64.0, z(8, 42), (0, 0), 280, 17500, waves=250)
b = read("BELT 2"); s = read("SNB 32"); b14 = read("BELT 14")
go("⊕BELT 2, note at 328.17 s, in the note at 327 s", b[int(325*SR):int(330*SR)], b[int(327.9*SR):int(328.9*SR)], 1, 9, 2.2449, np.arange(1.5, 3.2, .2), (1, 0), 2300, 15000)
