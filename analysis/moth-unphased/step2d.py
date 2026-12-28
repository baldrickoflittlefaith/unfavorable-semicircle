"""Step 2d: a finer grid round the best source of step 2c. Run: python -B step2d.py"""
from step2c import *
R = np.load(f"{W}/meas_c.npy"); o, e = summary(R[ODD]), summary(R[~ODD]); To, Te = T[ODD][::2], T[~ODD]; res = []
for f0 in (15, 23, 35, 55):
    for fb in (.93, .96, .98, .99):
        for wet in (1., .5):
            Y = sim(f0, 6, fb, wet, To)
            for db in range(-20, 21, 10): m = summary(np.array([measure(y, t) for y, t in zip(lim(Y, db, "vorbis"), To)])); res.append((cost(m, o), f0, 6, fb, wet, db, m))
    b = min((r for r in res if r[1] == f0), key=lambda r: r[0]); print(f"corner {f0}: best feedback {b[3]}, wet {b[4]}, loudness {b[5]}, cost {b[0]:.2f} | {tell(b[6], o)}", flush=True)
for i, n in ((3, "feedback"), (4, "wet"), (5, "loudness")):
    print(n, {v: round(min(r[0] for r in res if r[i] == v), 2) for v in sorted({r[i] for r in res})})
res.sort(key=lambda r: r[0])
for r in res[:4]: m = summary(np.array([measure(y, t) for y, t in zip(lim(sim(*r[1:5], Te, 5), r[5], "vorbis"), Te)])); print(f"JUDGED {r[1:6]}, odd cost {r[0]:.2f}; even: {tell(m, e)}\n   thirds, model less MOTH: {np.round((m - e)[2:43], 1)}")
