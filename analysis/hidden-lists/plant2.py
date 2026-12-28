"""What panels.py would have seen: pieces of CULLET's list in a panel 240 wide of BROAD 3 and GOLDEN, each piece scaled so that its own squares have the given side. Marks in CHECKS.txt, 5 and 6."""
import resource; resource.setrlimit(resource.RLIMIT_AS, (3 << 30, 3 << 30))
import numpy as np
from lists import raw, C
from panels import look, passed
rng = np.random.default_rng(6); L0 = raw(C + "one-offs/cullet.rgb").astype(float); L0 = L0[:len(L0) // 6 * 6]
pics = {"BROAD 3": raw(C + "series/broad-3.rgb").reshape(-1, 1000, 3)[:100, :500], "GOLDEN": raw(C + "one-offs/golden.rgb").reshape(769, 769, 3)[:200, :500]}
def seen(p, every):
    q = [p[:, ::2], p[:, 1::2]] if every else [p]; m = 1 if False else (2 if every else 0)
    return any(passed(b[0][m], (6, 4, 3)[m], b[1]) for y in q for b in look(y, ("rgb", "direction")).values())
for nm, P in pics.items():
    h, W = P.shape[:2]; print(nm, "without a planted list:", seen(P, 0), seen(P, 1))
    for sd in (1., 2., 4.):
        for kind in ("as it is", "brightness changed", "brightness changed, every second pixel"):
            row = []
            for k in (16, 32, 64, 128):
                if k > h: row.append(f"{k} rows: -"); continue
                hits = 0
                for trial in range(5):
                    while True:
                        a = rng.integers(0, len(L0) // 6 - 241 * k // 6) * 6; q = L0[a:a + 241 * k]; g = np.linalg.norm(q[6::6][:-1] - q[7::6][:len(q[6::6]) - 1], axis=1) if False else np.linalg.norm(np.diff(q, axis=0)[::6], axis=1); s = np.median(g)
                        if s > .5: break
                    q = q.reshape(k, 241, 3)[:, :240].reshape(-1, 3)                                # 241 a row in the list, 240 shown: the phase moves by 60 degrees a row
                    q = (q - q.mean(0)) * sd / s; q = (q + 40) % 160 - 80 if False else np.clip(q, -80, 80); q = q + 120
                    if kind != "as it is": q = q * rng.uniform(.4, 1, (len(q), 1))
                    q = np.clip(np.round(q + rng.normal(0, 1, q.shape)), 0, 255).astype(np.uint8).reshape(k, 240, 3); p = P.copy(); r0 = rng.integers(0, h - k + 1); c0 = rng.integers(0, W - 240 + 1)
                    if "second" in kind: p[r0:r0 + k, c0:c0 + 240:2] = q[:, ::2]
                    else: p[r0:r0 + k, c0:c0 + 240] = q
                    hits += seen(p, "second" in kind)
                row.append(f"{k} rows: {hits}/5")
            print(f"{nm}, side {sd:.0f}, {kind}: " + ", ".join(row), flush=True)
