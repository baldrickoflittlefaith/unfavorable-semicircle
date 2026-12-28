"""Smallest part of the phrase that would be found (CHECKS.txt, part 1).   python -B parts.py FOLDER   writes parts.tsv. Parts at random places of the phrase, laid at equal loudness and 6 dB under the ten soundtracks of the control; one speed 1 and one random speed each."""
import sys; import control; from control import *
control.rng = rng = np.random.default_rng(2); M = Detector({"phrase": src["phrase"]}); H = hosts(); rng = np.random.default_rng(4); x = src["phrase"]; L = len(x) / SR; out = open(D / "parts.tsv", "w"); print("host\tlength\tfrom\tspeed\tat\tdb\tshape\twave", file=out)
for hi, (f, t, h) in enumerate(H):
    for d in (.25, .4, .6, .8, 1.1, 1.5):
        for s in (1., 2 ** rng.uniform(-3, 3)):
            a = rng.uniform(0, L - d); p = fade(x[int(a * SR):int((a + d) * SR)]); y = change(p, "speed", s, 0, 0); full = L / s; at = rng.uniform(1 + a / s, 59 - (L - a) / s)
            for db in (0, 6):
                g = code(lay(h, y, at, db, LO * s, HI * s), ("mp3", "aac", "ogg")[hi % 3]); rows, _ = M.look(g); u, v = near(rows, "phrase", at - a / s, L, "speed", s, 0); print("%d\t%.2f\t%.2f\t%.3f\t%.2f\t%d\t%.3f\t%.3f" % (hi, d, a, s, at, db, u, v), file=out, flush=True)
