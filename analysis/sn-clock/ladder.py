"""ladder.py : on which ladder of notes do the clocks lie? 44,100 a second lowered by n quarter semitones, moved by an offset: the share of clocks within 0.02 of a step (chance 16%), and the best offset. One count for each soundtrack, side and clock."""
import numpy as np
from lib import *
for s in ("BE", "RATE"):
    R = [l.rstrip("\n").split("\t") for l in open(f"{H}/survey-{s}.tsv")][1:]; q = np.array([float(r[6]) for r in R if r[11] == "1"]); u = np.array(sorted({(r[0], r[1], round(float(r[6]), 2)) for r in R if r[11] == "1"}, key=lambda t: t[2])); v = np.array([float(a) for *_, a in u])
    sh = lambda w, o: float((np.abs((w-o+.125) % .25-.125) <= .02).mean()); g = np.arange(0, .25, .005)
    print(f"{s}: {len(q)} sounds, {len(v)} different (soundtrack, side, clock). On the ladder of 44,100: {sh(v, .01):.0%}. Best offsets:", [(round(float(o), 3), f"{sh(v, o):.0%}") for o in sorted(g, key=lambda o: -sh(v, o))[:3]], "| lowest", f"{min(sh(v, o) for o in g):.0%}"); print("   offsets, steps of 0.01:", np.histogram((v+.005) % .25, 25, (0, .25))[0])
    if s == "BE":
        for T in sorted({r[0] for r in R}): w = np.array([float(a) for t, _, a in u if t == T]); print("  ", T, len(w), f"on 44,100: {sh(w, .01):.0%}; on 0.135 under it: {sh(w, .135):.0%}")
w = v[np.abs((v-.13+.125) % .25-.125) <= .03]; print("RATE: middle offset over the ladder", round(float(np.median((w-.13+.125) % .25-.125)+.13), 4), "= slowing of the whole ladder by", [round(2**((k+np.median((w-.13+.125) % .25-.125)+.13-.01)/12), 4) for k in (2,)])
