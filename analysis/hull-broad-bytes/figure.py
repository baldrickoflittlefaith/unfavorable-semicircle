"""figure.py DIR OUT.png : the waves of HULL and BROAD with the public texts that lie on them. Run: PYTHON -B figure.py DIR hull-broad-files.png"""
import sys, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as p; from solver import *
D = sys.argv[1]; BG, FG, A, G = "#0c0c0c", "#e8e8e8", "#ff9d3c", "#7fb2ff"; p.rcParams.update({"text.color": FG, "axes.labelcolor": FG, "xtick.color": "#a0a0a0", "ytick.color": "#a0a0a0", "axes.edgecolor": "#555555", "font.size": 11})
P = [("hull", 1829.725, 3.0, 6.5, b"\7\0\0\0K2Node\0\7\0\0\0Target\0\7\0\0\0Target\0", 0, 33, "HULL: a pin of a Blueprint, a visual program of the Unreal Engine 4. The points 7 0 0 0 give the length of each word"),
     ("hull", 1829.725, 8.3, 8.8, b"Whether to sweep to the destination location", 0, 44, "HULL: a help text that the Unreal Engine writes into Blueprints"),
     ("broad", 4419.19, 3197.9, 3198.02, b'<assembly xmlns="urn:schemas-microsoft-com:asm.v1"', 0, 50, "BROAD: the beginning of the manifest, the text at the end of a Windows program")]
fig, ax = p.subplots(3, 1, figsize=(15, 10), facecolor=BG)
for a, (n, R, t0, t1, b, i0, i1, ti) in zip(ax, P):
    x = np.load(D+"/%s.npy" % n, mmap_mode="r"); per = 10; T = torch.tensor(np.frombuffer(b, "u1").astype("f4"), device=dev); pos = torch.arange(0, len(b), 1/per, device=dev); m = torch.clamp(kern(pos[:, None]-torch.arange(len(b), device=dev, dtype=torch.float32)[None], .955, 60)@T, 0, 255); s = slice(15, -15); best = (1e9,)
    N = int((t1-t0)*R); z = cuts(x, [t0], R, N, per)[0]; F = z.unfold(0, len(m), 1); e = ((F[:, s].clamp(min=0)-m[s])**2).mean(1).sqrt(); i = int(e.argmin()); y = F[i].cpu().numpy(); q = pos.cpu().numpy()
    a.set_facecolor(BG); a.plot(q, y, color="#8a8a8a", lw=2.2, label="The sound"); a.plot(q, m.cpu().numpy(), color=G, lw=1.1, label="The text, calculated as sound")
    for k, c in enumerate(b): a.plot(k, c, "o", color=A, ms=4); a.text(k, c+9, chr(c) if c > 32 else "space" if c == 32 else str(c), ha="center", color=A, fontsize=12 if c > 32 else 8)
    a.set_ylim(-12, 158); a.set_xlim(-.8, len(b)-.2); a.set_ylabel("Byte"); a.set_title("%s (%d:%05.2f)" % (ti, (t0+i/per/R)//60, (t0+i/per/R) % 60), loc="left", color=FG, fontsize=12); [a.spines[w].set_visible(False) for w in ("top", "right")]; print(n, "misfit %.2f at %.3f s" % (e[i], t0+i/per/R))
ax[0].legend(loc="upper right", facecolor=BG, edgecolor="#555555", labelcolor=FG, ncol=2, fontsize=10); ax[2].set_xlabel("Bytes, in order (1,829.725 a second in HULL, 4,419.19 in BROAD)"); p.tight_layout(); p.savefig(sys.argv[2], dpi=90, facecolor=BG)
