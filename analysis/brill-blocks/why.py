"""1d: does the length of a block follow from anything simple?   PY why.py > why.txt"""
B, e = .78331644, 1.2e-8
print(f"B = {B} +- {e} s"); hit = 0; exp = 0.; n = 0; near = []
def row(nm, v, step=1., tol=None):
    global hit, exp, n
    t = v * e / B * 2 if tol is None else tol; d = abs(v / step - round(v / step)) * step; ok = d <= max(t, 1e-9); hit += ok; exp += min(1, 2 * t / step); n += 1; near.append((d / step, nm, v)); 
    if ok: print("   FITS", nm, v)
for sp, sn in ((1, "as it is"), (18.375, "before slowing 18.375 (44,100 to 2,400)"), (20, "20 (48,000 to 2,400)"), (8.82, "8.82 (44,100 to 5,000)"), (9.6, "9.6 (48,000 to 5,000)"), (4.41, "4.41"), (2.205, "2.205")):
    for r in (2400, 5000, 8000, 11025, 16000, 22050, 24000, 32000, 44100, 48000, 88200, 96000):
        for q, qn in ((1, "samples"), (512, "x 512 samples"), (1024, "x 1,024"), (1152, "x 1,152 (MP3 frame)")): row(f"{r} a second, {sn}, {qn}", B / sp * r / q)
for fr in (23.976024, 24, 25, 29.97003, 30, 38, 50, 59.94006, 60): row(f"frames at {fr}", B * fr); row(f"half frames at {fr}", B * fr * 2)
for beats in (.25, .5, 1, 2, 3, 4, 8, 16): row(f"{beats} beats: whole beats a minute", 60 * beats / B); row(f"{beats} beats: tenths", 600 * beats / B); row(f"{beats} beats: hundredths", 6000 * beats / B)
for T, tn in ((39474 / 30, "the picture's length"), (50000 / 38, "50,000 pixels at 38 a second")): row(f"{tn} / B whole", T / B, tol=.001)
print(f"{n} simple candidates tried, {hit} fit within twice the error; {exp:.2f} expected by chance"); near.sort(); print("nearest (share of a step):", *[f"\n   {a[1]}: {a[2]:.4f}" for a in near[:8]])
print(f"The whole: 1,691 blocks = {1691 * B:.5f} s = {1691 * B * 44100:.1f} samples +- {1691 * e * 44100:.1f} at 44,100; {1691 * B * 48000:.1f} at 48,000. A sound of any whole number of samples divided into 1,691 equal parts gives such an odd length; this cannot be tested, for one of every possible length fits.")
