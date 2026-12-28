"""Do the two pictures of a weave show the same thing? Marks in CHECKS.txt.   nice PY -B analysis/shared-sources/same.py > analysis/shared-sources/same.txt"""
import sys; sys.path.insert(0, "analysis/shared-sources")
from second import fit
from lib import *
S = load(); N = lambda k: S[k][0].to(dev)
def quarters(sec, fst, size):
    h, w = size; a, b = resize(sec, h, w), resize(fst, h, w); vb, mb = views(b); out = []
    for i in (0, 1):
        for j in (0, 1):
            y, x = i * (h // 2), j * (w // 2); v, m = views(a[:, y:y + h // 2, x:x + w // 2]); r, ok = fit((v[0], m), (vb[0], mb), need=.8); ys = (torch.arange(-2, 3, device=dev) + y) % r.shape[0]; xs = (torch.arange(-2, 3, device=dev) + x) % r.shape[1]; at = float(r[ys][:, xs].max()); near = torch.zeros_like(ok); near[ys[:, None], xs[None]] = True; out.append((at, float(r[ok & ~near].max()), int(ok.sum())))
    return out
PAIR = [(f"{v} {p}, second", f"{v} {p}, first") for v, L in (("GOLDEN", ("top left", "top right", "bottom left", "bottom right", "strip")), ("HARVEST", ("top left",))) for p in L] + [("FOND bands", "FOND lines"), ("JALVINSACH even rows", "JALVINSACH odd rows")]
def show(t, q): n = sum(a > b for a, b, _ in q); print(t, "|", "; ".join("%.2f in place, %.2f best elsewhere" % (a, b) for a, b, _ in q), "| places about", q[0][2], "| quarters", n, "of 4", "SAME" if n >= 3 else "", flush=True); return n
def size(k): st = S[k][2]; h, w = S[k][0].shape[1] * st[0], S[k][0].shape[2] * st[1]; f = min(1, 128 / math.sqrt(h * w)); return round(h * f), round(w * f)
print("WOVEN PAIRS, quarters: top left; top right; bottom left; bottom right")
for a, b in PAIR: show(f"{a} on {b}", quarters(N(a), N(b), size(b)))
print("CONTROLS that must fail"); n = t = 0
for a, _ in PAIR:
    for _, b in PAIR:
        if (a, b) not in PAIR: t += 1; q = quarters(N(a), N(b), size(b)); n += sum(x > y for x, y, _ in q) >= 3
print(f"   the second picture of another weave: {n} of {t} pass")
print("CONTROLS that must pass, one picture split the same way")
for k in ("RUN", "HARVEST top right", "HARVEST bottom", "PORT"):
    a = N(k); b = a.clone(); b[:, 1::2, 1::2] = 0; show(k, quarters(a[:, 1::2, 1::2], b, size(k)))
