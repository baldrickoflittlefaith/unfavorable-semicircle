"""LANYARD: draws the level of every beat and two of them enlarged. From the project folder: nice PYTHON -B analysis/lanyard-page/beats.py"""
import sys; sys.path[:0] = ["analysis/lanyard-page", "analysis/shorter-pages"]
from measure import *
from kit import *
x = sound(FILE); T = .6666; at = lambda k: .1406 + k * T; h = [float(np.quantile(np.abs(x[int((at(k) - .1) * R):int((at(k) + .1) * R)]), .99)) for k in range(1, 133)]
im, d = sheet(860); words(d, 0, 40, "Height of the wave on each beat", n=36); X = lambda t: 50 + t * 10.6; Y = lambda v: 330 - v * 250
for v, t in ((0, "0"), (.48, ".5"), (.95, "1")): d.line([50, Y(v), 1000, Y(v)], fill="#444444", width=2); words(d, 0, Y(v) + 12, t, DIM, 32)
for k, v in enumerate(h, 1): d.rectangle([X(at(k)) - 3, Y(v), X(at(k)) + 2, Y(0)], fill=ORANGE if v > .91 else BLUE)
for t in (0, 20, 40, 60, 80): d.text((X(t), 342), f"{t // 60}:{t % 60:02d}", font=font(34), fill=DIM, anchor="ma")
for i, (k, t, c) in enumerate(((8, "Beat 8, at 0:05.4", ORANGE), (77, "Beat 77, at 0:51.4", BLUE))):
    x0 = i * 510; words(d, x0, 440, t, c, 34); Z = lambda v: 650 - v * 170
    for v in (.95, .475, 0, -.475, -.95): d.line([x0, Z(v), x0 + 490, Z(v)], fill="#444444", width=2)
    s = int((at(k) - .085) * R); w = x[s:s + 3000]; d.line([(x0 + j * 490 / 3000, Z(q)) for j, q in enumerate(w)], fill=INK, width=2)
im.save("analysis/lanyard-page/beats.png", optimize=True)
