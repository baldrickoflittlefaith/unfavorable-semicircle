"BRING on BROAD's bright corner at full fineness. Marks in CHECKS.txt.   nice PY -B analysis/shared-sources/bring_broad.py > analysis/shared-sources/bring_broad.txt"
import sys; sys.path.insert(0, "analysis/shared-sources")
from second import fit, rows
from lib import *
S = load(); B = S["BROAD"][0].to(dev)[:, 740:, 740:]; vb, mb = views(B); L = sorted([r for r in rows("search_b.tsv") if r["upon"] == "BROAD" and r["kind"] == "real" and r["shape"] != "gaps open"], key=lambda r: -float(r["score"])); done = set()
for r in L:
    k = (r["laid"], r["ratio"]) if r["laid"] == "BRING" else r["laid"]
    if k in done or int(r["row"]) < 750 or int(r["column"]) < 750 or min(int(r["height"]), int(r["width"])) < 20 or max(int(r["height"]), int(r["width"])) > 130: continue
    done.add(k); c = VIEW.index(r["view"]); h0, w0, y0, x0 = (int(r[k]) for k in ("height", "width", "row", "column")); A = turn(S[r["laid"]][0].to(dev), TURN.index(r["turn"])); best = (-1,)
    for dr in (.94, .97, 1, 1.03, 1.06):
        h, w = round(h0 * dr), round(w0 * dr); a = resize(A, h, w); q = []
        for i in (0, 1):
            for j in (0, 1):
                y, x = i * (h // 2), j * (w // 2); v, m = views(a[:, y:y + h // 2, x:x + w // 2]); g, ok = fit((v[c], m), (vb[c], mb), need=.9); g = g * (1 if r["sign"] == "+" else -1); cy, cx = y0 - 740 + (h0 - h) // 2 + y, x0 - 740 + (w0 - w) // 2 + x
                Y, X = divmod(int(torch.where(ok, g, -9.).argmax()), g.shape[1]); q.append((abs(Y - cy) <= 2 and abs(X - cx) <= 2, round(float(g.max()), 2)))
        n = sum(a for a, _ in q)
        if n > best[0]: best = (n, dr, q)
    print(r["laid"], "ratio", r["ratio"], "| quarters best at their place:", best[0], "of 4 | size", best[1], "| best likeness of each", [b for _, b in best[2]], flush=True)
