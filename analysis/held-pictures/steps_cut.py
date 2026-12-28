"""python -B steps_cut.py : change 1 of CHECKS.txt, the reuploads of 128 x 128, cut out, against the copies of the original size. Prints the same columns as steps.py."""
from lib import *
import lib, steps
from steps import *
OUT = S / "cut"; OUT.mkdir(exist_ok=True)
for v, big, sizes in (("LOVE", "sources/web-finds/youtube-reuploads/U4GtoIUQeYo.mp4", 32), ("DELOCK", "archive-org/youtube-VnKjjBgF3Vc/VnKjjBgF3Vc.mp4", 100), ("DDR DONE", "sources/web-finds/youtube-reuploads/rBz9bUTsRMM.mp4", 50)):
    c = load(big); mid = (128 - sizes) // 2; h = {f: head(f, 300) for f in [r["file"] for r in groups()[v]] if f != big and os.path.exists(real(f))}
    for f, x in h.items():
        best = min((m(x[::3] - c[:300:3][:, mid + dy:mid + dy + sizes, mid + dx:mid + dx + sizes].astype(np.int16)[:len(x[::3])]).mean(), dy, dx) for dy in range(-3, 4) for dx in range(-3, 4)); _, dy, dx = best
        cut = c[:, mid + dy:mid + dy + sizes, mid + dx:mid + dx + sizes]; name = OUT / f"{v}.raw"; name.write_bytes(cut.tobytes()); np.save(OUT / f"{v}.npy", cut)
        old = steps.stream; steps.stream = lambda g, *a, **k: iter([cut[i:i + 1000] for i in range(0, len(cut), 1000)]) if g == big else old(g, *a, **k)
        out, r = pair(f, big); steps.stream = old
        print(v, f, big, f"place {mid + dy},{mid + dx}", *[z if isinstance(z, (int, np.integer)) else f"{z:.2f}" for z in out], sep="\t", flush=True)
