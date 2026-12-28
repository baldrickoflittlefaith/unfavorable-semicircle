"""Change 9.   nice PY -B analysis/drawn-letters/broad_luna.py > analysis/drawn-letters/broad_luna.txt"""
import contextlib, io
src = open("analysis/drawn-letters/broad_dog2.py").read(); a = src.split('print("DOG\'s cut-out')[0] + "def anywhere" + src.split("def anywhere")[1].split('l = anywhere("LUNA")')[0]
with contextlib.redirect_stdout(io.StringIO()): exec(a)
V0 = V.copy()
for nm, X in (("BROAD", V0), ("mirrored left-right", V0[:, ::-1]), ("upside down", V0[::-1]), ("turned by 180", V0[::-1, ::-1])):
    V = X; f = {w: anywhere(w)[0] for w in ["LUNA"] + c4[:60]}; o = sorted(f, key=lambda k: -f[k]); print(f"{nm}: LUNA {f['LUNA']:.3f}, place {o.index('LUNA') + 1} of 61; best five " + ", ".join(f"{w} {f[w]:.3f}" for w in o[:5]), flush=True)
