"""figure.py WORK: where RUN's handshake falls between the rounding steps of ZUFCHO's WebM. Uses hs_step.py. Run from the project folder."""
import sys, numpy as np
exec(open("analysis/reuse-source/hs_step.py").read().split('if __name__')[0])
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
P = [("CAB", "CAB, Twitter 2016", "#8a8a8a"), ("DUAL", "DUAL, YouTube 2017", "#8a8a8a"), ("RUN", "RUN, the disputed third channel, 2018", "#c2410c"), ("ZUFCHO 16-bit > 48k > 96k", "Made by us from ZUFCHO's WebM", "#2563eb")]
fig, ax = plt.subplots(1, 4, figsize=(12, 3.5), sharey=True); bins = np.linspace(-.5, .5, 21)
for a, (k, nm, col) in zip(ax, P):
    x, u0, v0 = X[k]; F = []
    for u, v in ((0, .5), (.5, 1)):
        if u < u0 or v > v0: continue
        y = lineup(x, int(u*R), int(v*R)-1)[0]; I = [j for j, (i, s) in enumerate(B) if s+300 > H0+u*R and s+2*M-300 < H0+v*R]; q = (lines(y, B)/st)[I][k0[I] != 0]; F.append(q-np.round(q))
    F = np.concatenate(F); a.hist(F, bins, weights=np.full(len(F), 100/len(F)), color=col, rwidth=.9); a.axhline(5, color="k", lw=1, ls=":"); a.set_title(nm, fontsize=10); a.set_xticks([-.5, 0, .5], ["halfway", "on a\nstep", "halfway"]); a.spines[["top", "right"]].set_visible(False)
    print("%-28s values %d, within a tenth of a step of a step: %.1f%% (even spread 20%%)" % (k, len(F), 100*(abs(F) < .1).mean()))
ax[0].set_ylabel("share of values, %"); ax[0].text(-.5, 7.9, "dotted line: an even spread", fontsize=8); plt.tight_layout(); plt.savefig("analysis/reuse-source/run-steps.png", dpi=110)
