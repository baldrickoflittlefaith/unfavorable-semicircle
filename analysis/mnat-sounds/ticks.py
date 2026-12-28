"""RUN: the delays measured in steps.txt, counted in steps ("ticks") of each part's own rate, and the one base delay that fits all when rounded up, down or to the nearest. Usage: python3 ticks.py > ticks.txt"""
T = [("01", 377.402, 439.85), ("02", 377.396, 471.65), ("06", 377.713, 381.23), ("07", 376.592, 1202.89), ("08", 375.933, 4447.62), ("09", 376.431, 1059.95), ("10", 375.943, 5633.86), ("11", 376.093, 2571.19), ("12", 375.944, 6612.71)]
for n, d, f in T: print(f"part {n}: {f} steps a second, delay {d} ms = {d * f / 1000:.3f} steps")
for name, a, b in (("rounded up", 1, 0), ("rounded down", 0, 1), ("rounded to the nearest", .5, .5)):
    lo = max((round(d * f / 1000) - a) / f * 1000 for _, d, f in T); hi = min((round(d * f / 1000) + b) / f * 1000 for _, d, f in T); print(f"{name}: base delay above {lo:.3f} and below {hi:.3f} ms:", "possible" if lo < hi else "impossible")
