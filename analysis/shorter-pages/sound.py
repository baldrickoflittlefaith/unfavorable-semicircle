"""Drawings of LOCK's and HARVEST's sound with letters that can be read on a phone. The first four run the code of the older drawings with larger letters. From the project folder:
nice python3 -B analysis/shorter-pages/sound.py LOCK.f32 DOOM3.exe      (made as on LOCK's page)"""
import sys; sys.path[:0] = ["analysis/shorter-pages", "analysis/diagrams-sound", "analysis/lock-icons", "analysis/lock-right"]
src = open("analysis/family-pages/lock_figures.py").read(); part = lambda a, b=None: src[src.index(a):src.index(b) if b else None]
big = lambda s: s.replace("fontsize=27", "fontsize=48").replace("fontsize=23", "fontsize=42").replace('OUT = "analysis/family-pages/"', 'OUT = "analysis/shorter-pages/"').replace("dpi=70", "dpi=50")
G = {"__name__": "x"}; exec(big(src[:src.index("# 1. frames")]), G); exec("plt.rcParams['font.size'] = 40", G)
s = part("# 4. bytes", "# 5. cube"); s = s.replace("bytes of DOOM3.exe, last first (values 0 to 255)", "bytes of DOOM3.exe, last first").replace("2. The same less the average of the nine around each", "2. Less the average of the nearest nine").replace(", one value for each 32.698 samples, treated alike", ", treated alike").replace("hspace=.42", "hspace=.6").replace("3. LOCK, left channel", "3. LOCK's sound"); exec(big(s), G)
s = part("# 6. right"); s = s.replace("1. LOCK, right channel, {s / R // 60:.0f}:{s / R % 60:05.2f}, nine blocks of 11,815.4 samples", "1. Right channel at {s / R // 60:.0f}:{s / R % 60:05.2f}, nine blocks").replace("2. The nine blocks one below another; the width is 160 old samples", "2. The same nine, one below another").replace("hspace=.3", "hspace=.36"); exec(big(s), G)
exec("""x = left(64, 64 + 264 * 256 * 128).reshape(-1, 128); peak = x.max(1); k0 = 60 * 375; w = x[k0:k0 + 14]; p = peak[k0:k0 + 14]
f, a = plt.subplots(2, 1, figsize=(20, 11), height_ratios=(5, 1)); f.subplots_adjust(.02, .02, .98, .92, hspace=.3); a[0].plot(np.arange(14 * 128) / 128, w.ravel(), color=BLUE, lw=5); a[0].plot([w[i].argmax() / 128 + i for i in range(14)], p, "o", color=ORANGE, ms=18); a[0].set_xlim(0, 14); a[0].set_ylim(-.3, .86); bare(a[0])
for i, q in enumerate(p): a[0].text(i + w[i].argmax() / 128, q + .05, f"{q:.2f}"[1:], ha="center", fontsize=42)
a[0].set_title("1. The wave at 1:00, and the height of its peaks", loc="left", fontsize=48); img(a[1], p[None], cmap="gray", vmin=0, vmax=1, aspect="auto").set_title("2. Each peak as one pixel", loc="left", fontsize=48); f.savefig(OUT + "lock-peaks.png", dpi=50)""", G)
s = open("analysis/lock-right/figure.py").read().replace("fontsize=28", "fontsize=42").replace("Part of DOOM3.exe, read as GSM phone sound", "DOOM3.exe, read as GSM").replace("dpi=70", "dpi=50").replace("analysis/lock-right/held-frames.png", "analysis/shorter-pages/held-frames.png").replace("f,ax=plt.subplots", "plt.rcParams['font.size']=38; f,ax=plt.subplots").replace("sample in the block", "place in the block").replace(".07,.09", ".11,.12"); exec(s, {"__name__": "x"})
# HARVEST: every layer that is identified
from kit import *
Z = [l.rstrip().split("\t") for l in open("analysis/harvest-elsewhere/plays.tsv") if l.split("\t")[0] in ("long", "early", "late")]; X = lambda s: 20 + s / 35000 * 960; EP = 33853.9; im, d = sheet(1010); Y = dict(long=70, early=230, late=390); K = dict(long=BLUE, early=ORANGE, late=GREEN)
for k, t in (("long", "Long recording, with REDLOC: 31 plays"), ("early", "First tone recording: 11 stretches"), ("late", "Second tone recording: 29 stretches")): words(d, 20, Y[k] - 16, t, K[k], 34); d.rectangle([X(0), Y[k], X(EP), Y[k] + 70], fill="#242424")
for n, s, e, a0, b0, *_ in Z: s, e, a0 = float(s), float(e), float(a0); d.rectangle([X(s + a0), Y[n], max(X(e), X(s + a0) + 3), Y[n] + 70], fill=K[n])
words(d, 20, 534, "Slowest layer: one recording, 70.56 times slower", INK, 34); A, B = 12216, 21654; d.rectangle([X(0), 550, X(A), 640], fill=ORANGE); d.rectangle([X(A), 550, X(B), 640], fill="#d8d8d5"); d.rectangle([X(B), 550, X(EP), 640], fill=GREEN)
for a, b, t in ((0, A, "first tones"), (A, B, "200 Hz tone"), (B, EP, "second tones")): d.text((X((a + b) / 2), 595), t, font=font(34), fill="#0c0c0c", anchor="mm")
words(d, 20, 706, "Voice", INK, 34); words(d, 20, 806, "Handshake", INK, 34)
for y, T in ((736, [1.15, 417, 738, 1025, 2108, 4129, 12076, 15606, 16930, 17073, 22414, 22832, 23138, 23585, 23932]), (836, [0, 3424.6, 7957.6, 10543, 24272])): d.line([X(0), y, X(EP), y], fill="#444444", width=2); [d.ellipse([X(t) - 9, y - 9, X(t) + 9, y + 9], fill=INK) for t in T]
for h in range(10): d.line([X(h * 3600), 880, X(h * 3600), 896], fill=DIM, width=3); d.text((X(h * 3600), 922), str(h), font=font(34), fill=DIM, anchor="mm")
words(d, 20, 985, "Hours into the video", DIM, 34); save(im, "harvest-layers.png")
