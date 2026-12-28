"""K1 to K4 of CHECKS.txt.   PY -B analysis/verdana-search/controls.py > analysis/verdana-search/controls.txt"""
import sys, time; sys.path.insert(0, "analysis/verdana-search")
from lib import *
from scan import limit_of, judge, plant, phrases, GROUPS
load = lambda n: np.load(f"{WORK}/pics/{n}.npy"); say = lambda *a: print(*a, flush=True); g = np.random.default_rng(5)
short = lambda q: f"S {q['S']:.1f} = {q['share']:.2f} of its limit | position {q['turn']} | Verdana {q['size']} {q['style']} | {'dark' if q['dark'] else 'light'} | {q['view']} | rows {q['box'][0]}-{q['box'][2]} columns {q['box'][1]}-{q['box'][3]}"
TRUE = {"HARVEST": "Art is a diverse range of human activities in creating visual, auditory or performing artifacts - artworks, expressing the author's", "GOLDEN": "THERE IS ALWAYS MORE"}
if "known" in sys.argv:
    for n in ("HARVEST", "HARVEST top right", "GOLDEN, video", "GOLDEN top right, first"):
        a = load(n); t = time.time(); lim = limit_of(a, n); R = judge(search(a), lim); say(f"== {n}: limits " + ", ".join(f"{s} {st} {lim[s, st]:.0f}" for s, st in GROUPS) + f"; {time.time() - t:.0f} s"); say("  best  ", short(R[0]))
        for r in range(8): say(f"    position {r}: {max((q['share'] for q in R if q['turn'] == r), default=0):.2f}")
        o = reading(a, R[0]); say("  read  ", o); tr = TRUE[n.split()[0].strip(",")]
        for k in ("text", "folded"):
            if k in o: say(f"  {k}: characters right {right(o[k], tr):.2f}, letters in English words {share(o[k]):.2f}")
        if tr[0] == "A": say(f"  without the four covered characters: {right(o['text'], tr.replace('range', 'ran').replace(' of human', 'f human')):.2f}")
if "black" in sys.argv:
    say("== K4: HELD-OUT PHRASES ON BLACK, one line each, place known: characters right, mean (share of phrases with 70% or more)")
    for st in STYLES:
        for s in SIZES:
            r = []
            for p in phrases(g, 24):
                m = drawing(p, s, st, 30); z, k = norm(torch.tensor(F.pad(torch.tensor(m), (0, 0, 8, 8)).numpy() * 255, device=dev)); T = table(s, st); b, t = read(z[None, 8:8 + T.H], k[None, 8:8 + T.H], T); r.append(right(t[0][0], p))
            say(f"  {st:8s} {s:2d} pixels: {np.mean(r):.2f} ({np.mean(np.array(r) >= .7):.2f})")
if "planted" in sys.argv:
    say("== K3: 20 PHRASES DRAWN BY US INTO EACH OF FIVE PICTURES")
    for n in ("BROAD", "RAPID", "BRILL", "BROTHER", "CLEAN"):
        a = load(n); lim = limit_of(a, n); hit = []; ac = []; ex = []
        for i in range(20):
            s = 4 + i % 5; p = phrases(g, 1)[0]; b, box = plant(a, p, s, "outline", 1., g); y0, x0, y1, x1 = box; c = b[max(0, y0 - 30):y1 + 30]; oy = max(0, y0 - 30); R = [q for q in judge(search(c, turns=(0,), sizes=(s - 1, s, s + 1), styles=("outline",), keep=4), lim) if q["box"][0] + oy < y1 and q["box"][2] + oy > y0 and q["box"][1] < x1 and q["box"][3] > x0]
            ok = bool(R) and R[0]["share"] > 1; hit.append(ok); o = reading(c, R[0], 20) if R else dict(text=""); ac.append(right(o["text"], p) if ok else 0); ex.append((s, round(float(R[0]["share"]), 2) if R else 0, p, o["text"], round(right(o["text"], p), 2)))
        say(f"  {n}: limits outline {' '.join('%.0f' % lim[s, 'outline'] for s in range(3, 10))} for 3 to 9 pixels; found {sum(hit)} of 20; read with 70% or more right: {sum(x >= .7 for x in ac)} of {sum(hit)}; mean characters right of the found {np.mean([x for x, h in zip(ac, hit) if h] or [0]):.2f}")
        for e in ex: say("     ", e)
