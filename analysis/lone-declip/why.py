"""Added after planted.txt, no mark: why does the undoing not help speech in noise? Six other stretches (seed 2), at the loudness that gives a rise nearest 6.4 dB. Three variants of the undoing, two of them with help that a real case does not give.
python -B analysis/lone-declip/why.py FOLDER > analysis/lone-declip/why.txt"""
import re
from scipy.signal import welch
src = open("analysis/lone-declip/planted.py").read().split("\nT = []")[0].replace("default_rng(1)", "default_rng(2)"); exec(src)      # the same stretches, mixtures and measure of quality, other draws
print("quality in dB against the speech alone (first) and against speech and noise together (second)\n      loudness | cut and coded, tone subtracted | undone, frozen | undone, true average spectrum given | the same, without the coders' errors | not cut at all"); G = []
for j in (0, 2, 4, 5, 7, 9):
    state = rng.bit_generator.state; y, s, ph, k = lay(S[j]); rng.bit_generator.state = state; both = noise(N + 2 * HALF, rng) + s
    f, p = welch(both, R, nperseg=2048); z = coders(y, sys.argv[1]); t = tone(len(y), ph); q = dict(power=(f, p / 2), limit=.45)
    V = [less_tone(z, ph), undo(z, t, **FROZEN), undo(z, t, err=.2, **q), undo(y, t, err=.03, treble=2e4, **q), both]; r = [(quality(v, s), quality(v, both)) for v in V]; G.append([a for a, _ in r]); print(f"   {j + 1:2d}  x{k:<4g}", " | ".join(f"{a:5.1f} {b:5.1f}" for a, b in r), flush=True)
G = np.array(G); print("   average gain over the untreated sound, against the speech alone:", " ".join(f"{v:+.1f}" for v in (G - G[:, :1]).mean(0)[1:]))
