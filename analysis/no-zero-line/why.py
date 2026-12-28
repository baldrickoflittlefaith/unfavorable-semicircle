"""why.py OUT.tsv : added after the gate had failed. The known texts with their true rate given. Every window, 256 places, all four sums. One line for each text."""
import sys; sys.dont_write_bytecode = True
import numpy as np, core, known_list as K
with open(sys.argv[1], "w") as o:
    for n, (f, ch, st, r) in K.K.items():
        if r < 40: continue
        sr = 48000 if st else 44100; x = core.load(K.P/f, ch, sr); x = core.undo(x, st, sr) if st else x; x = x[:1700*sr]; out = []; L = 60*sr; top = core.top_pitch
        for w in range(0, max(1, len(x)-L//2), L//2):
            y = x[w:w+L]
            if y.std() < 1e-4 or len(y) < 5*sr: continue
            core.top_pitch = lambda *_: r/2/1.0001*.9                     # lets the search see this rate
            keep = []; one = core.best; core.best = lambda V, ws, tag, k: one(V, ws, tag, k) if abs(tag[1]-r) < .5 else None
            core.smooth(y, sr, keep); core.best = one; core.top_pitch = top
            if keep: j = core.judge(keep); out.append((j[1][0], j[1][1], j[1][2], j[3], j[5], w/sr))
        out.sort(reverse=True); hits = [q for q in out if q[0] >= 5]
        o.write(f"{n}\trate {r}\twindows {len(out)}, over 5: {len(hits)}\tbest Z {out[0][0]:.2f}, groups {out[0][1]}, mean {out[0][2]:.2f}, sum {out[0][3]}, step {out[0][4]:.3f}, at {out[0][5]:.0f} s\n"); o.flush()
