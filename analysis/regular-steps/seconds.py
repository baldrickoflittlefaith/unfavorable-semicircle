"""HARVEST: do all rates belong to a sound that repeats each second, slowed 70.56 times?   PY seconds.py PCM > seconds.txt"""
from common import *; from beats import best
for name, f in (("16,000 s (new)", "h6"), ("28,000 s (other part of the layer)", "h4")):
    x = sound(f, 1, 0)[:1500 * R]; n = 0
    for kind in ("click", "level"):
        q = [70.56 * a for a, _ in best(events(x, kind, .03), 1500, 10)]; h = sum(abs(a - round(a)) < .1 for a in q); n += h; print(f"HARVEST {name}, {kind}: 70.56 s x rate = {', '.join(f'{a:.2f}' for a in q)}: {h} of 10 whole")
    print(f"   together {n} of 20", flush=True)
