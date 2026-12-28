"""Reads every candidate, beside 1,000 shuffled copies of the same texture found and read in the same way.   PY -B analysis/verdana-search/candidates.py > analysis/verdana-search/candidates.txt     (writes candidates.tsv)
For each picture above its limit: the best place of each size and style that is above its limit, at most 3 places that do not overlap. Copies: the surroundings (40 rows above and below, 60 columns left and right) shuffled; in each the best place
of the same size, style, view, polarity and position is sought and read."""
import sys, pickle; sys.path.insert(0, "analysis/verdana-search")
from scan import *
COPIES = int(sys.argv[1]) if len(sys.argv) > 1 else 1000
def test(a, q, seed=1):
    o = reading(a, q); T = table(q["size"], q["style"]); t = torch.rot90(torch.as_tensor(a, device=dev).float(), q["turn"] % 4, (0, 1)); t = t.flip(1) if q["turn"] > 3 else t; y0, x0 = max(0, q["y"] - 40), max(0, q["x"] - 60); reg = t[y0:q["y"] + T.H + 40, x0:q["x"] + q["k"] + 60]
    g = torch.Generator(dev); g.manual_seed(seed); B, ST, tx, lk = [], [], [], []; W = min(384, reg.shape[1]) + 144
    def flush():
        if not ST: return
        b, r = read(torch.stack([s[0] for s in ST]), torch.stack([s[1] for s in ST]), T, chunk=6); B.extend(b.tolist()); tx.extend(x[0] for x in r); lk.extend(like(*c, T, q["size"], q["style"], x[0], x[1]) for c, x in zip(ST, r)); ST.clear()
    for k in range(COPIES):
        c = (tiles if k % 2 == 0 else scramble)(reg, g); v = views(c.cpu().numpy()).get(q["view"])
        if v is None: v = views(reg.cpu().numpy()).get("highest")
        z, m = norm(v, q["dark"]); p = stage1(z[None], m[None], T, 1)[0]; s = cut(z, m, T, *p[2:], room=60, W=W); ST.append((s[0].float(), s[1].float()))
        if len(ST) == 24: flush()
    flush(); B = np.array(B); return o, B, np.array([share(x) for x in tx]), tx, lk
def mirrored(a, q):
    "the best sum at the same place in the three other positions of the same direction, as a share of its own"
    b = q["box"]; R = search(a[max(0, b[0] - 6):b[2] + 6, max(0, b[1] - 6):b[3] + 6], turns=[r for r in range(8) if r % 2 == q["turn"] % 2 and r != q["turn"]], sizes=(q["size"],), styles=(q["style"],), only=(q["view"],)); return max([x["S"] for x in R if x["dark"] == q["dark"]] or [0]) / q["S"]
if __name__ == "__main__":
    D = pickle.load(open(WORK + "/scan.pkl", "rb")); f = open(HERE + "candidates.tsv", "w"); f.write("picture\tshare of limit\tposition\tsize\tstyle\tpolarity\tview\trow0\tcolumn0\trow1\tcolumn1\tsum when read\thighest of the shuffled\tshuffled as high\tletters in words\tmost of the shuffled\tshuffled as many\tlikeness\tshuffled at most\tbest other position\treading\tperiod\tfolded\n")
    for n, R in D.items():
        c = []
        for q in R:
            if q["share"] <= 1 or len(c) == 3: break
            if not any(q["box"][0] < u["box"][2] and q["box"][2] > u["box"][0] and q["box"][1] < u["box"][3] and q["box"][3] > u["box"][1] for u in c): c.append(q)
        for q in c:
            a = np.load(f"{WORK}/pics/{n}.npy"); o, B, sh, tx, lk = test(a, q); s = share(o["text"]); num = letters(o["text"]); nu = np.array([letters(x) for x in tx]); m = mirrored(a, q); word = o["S"] > B.max() and num > nu.max()
            print(f"{n} | {q['share']:.2f} of the limit | position {q['turn']} | {q['size']} {q['style']} {'dark' if q['dark'] else 'light'} {q['view']} | rows {q['box'][0]}-{q['box'][2]} columns {q['box'][1]}-{q['box'][3]}\n    reads {o['text']!r}" + (f", repeats every {o['period']}: {o['folded']!r}" if o["period"] else "") + f"\n    sum {o['S']:.0f}, shuffled at most {B.max():.0f} ({(B >= o['S']).sum()} of {len(B)} as high) | letters in English words {num} of {sum(c.isalpha() for c in o['text'])}, shuffled at most {nu.max()} ({(nu >= num).sum()} as many) | likeness of the drawing {o['like']:.2f}, shuffled at most {max(lk):.2f} | other positions of the same direction {m:.2f} of its sum | {'WRITING' if word else 'not read'}", flush=True)
            f.write("\t".join(map(str, (n, round(float(q["share"]), 2), q["turn"], q["size"], q["style"], "dark" if q["dark"] else "light", q["view"], *q["box"], round(o["S"], 1), round(B.max(), 1), (B >= o["S"]).sum(), num, nu.max(), (nu >= num).sum(), round(o["like"], 2), round(max(lk), 2), round(m, 2), o["text"], o["period"], o.get("folded", "")))) + "\n"); f.flush()
    g = np.random.default_rng(8); a = np.load(f"{WORK}/pics/BROAD.npy"); r = []; COPIES = 200                     # OUR OWN lines, for comparison: 200 shuffled copies each
    for i in range(20):
        p = phrases(g, 1)[0]; b, x = plant(a, p, 4 + i % 5, "outline", 1., g); b = b[max(0, x[0] - 50):x[2] + 50]; q = search(b, turns=(0,), sizes=(4 + i % 5,), styles=("outline",))[0]; o, B, sh, tx, lk = test(b, q); num = letters(o["text"]); nu = max(letters(t) for t in tx); r.append((mirrored(b, q), o["like"], o["S"] > B.max(), num > nu)); print("   OUR OWN", 4 + i % 5, repr(p), "->", repr(o["text"]), f"sum {o['S']:.0f} against {B.max():.0f}, letters in words {num} against {nu}, likeness {o['like']:.2f} against {max(lk):.2f}, other positions {r[-1][0]:.2f}", flush=True)
    r = np.array(r, float); print(f"20 lines drawn by us into BROAD: above all shuffled in the sum {r[:, 2].sum():.0f}, in letters in words {r[:, 3].sum():.0f}, in both {(r[:, 2] * r[:, 3]).sum():.0f}; best other position, share of the sum: middle {np.median(r[:, 0]):.2f}, highest {r[:, 0].max():.2f}; likeness: middle {np.median(r[:, 1]):.2f}, lowest {r[:, 1].min():.2f}")
