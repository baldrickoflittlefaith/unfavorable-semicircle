"""One drawing for the wiki page on season 15: how much of the sound the best GSM block leaves unexplained. Read from analysis/gsm-bytes/isgsm.txt; nothing is measured here.
Run from the project folder: nice python3 -B analysis/season-15-page/gsm_fit.py"""
import re, sys, numpy as np
sys.path.insert(0, "analysis/shorter-pages"); from kit import *
R = {m[1].strip(): [float(v) * 100 for v in m.groups()[1:]] for l in open("analysis/gsm-bytes/isgsm.txt") if (m := re.match(r"(.+?)\s+true decoder\s+blocks \d+\s+power left: median ([\d.]+), quarter below ([\d.]+), quarter above ([\d.]+)", l))}
im, d = sheet(660); words(d, 20, 50, "Share of the sound that GSM cannot explain", n=38); X = lambda v: 340 + (np.log10(v) + 1) * 300
for v, t in ((.1, "0.1%"), (1, "1%"), (10, "10%")): d.line([X(v), 90, X(v), 580], fill="#3a3a3a", width=2); d.text((X(v), 630), t, font=font(34), fill=DIM, anchor="ms")
for i, (k, t, c) in enumerate((("621998", "621998", ORANGE), ("781246", "781246", ORANGE), ("Unreal test", "known: Unreal", BLUE), ("JPEG test", "known: JPEG", BLUE), ("not GSM", "not GSM", INK))):
    y = 135 + i * 100; m, a, b = R[k]; words(d, 20, y + 12, t, c); d.line([X(a), y, X(b), y], fill=c, width=16); d.ellipse([X(m) - 17, y - 17, X(m) + 17, y + 17], fill=BG, outline=c, width=7)
im.save("analysis/season-15-page/gsm-fit.png", optimize=True); print(R)
