"""Parts 0 and 1 of CHECKS.txt: how many samples can be trusted, and the gate on LONE's two handshakes.   python -B analysis/lone-declip/gate.py FOLDER > analysis/lone-declip/gate.txt   (from the project folder; FOLDER for temporary files)"""
from declip import *
x = dec(O + "LONE*")[:, 0]; H = bp(dec(O + "ZUFCHO*", 2)[:, 1], 60, 3500)[int(2.81 * R):int(3.79 * R)]; like = lambda u: ncc(bp(u, 60, 3500), H).max(); EDGE = 800
def handshake(near, a, b):                                     # the piece of LONE that holds the handshake, and the phase of the tone there, taken from seconds a to b
    s = int(near * R); k = s + int(ncc(bp(x[s:s + int(1.3 * R)], 60, 3500), H).argmax()) - EDGE; return x[k:k + len(H) + 2 * EDGE], (phase_of(x, a, b) + TONE * k / R) % 1, k
print("0. TRUST: share of samples under 0.7 of the limit in the file, and what an imitation says about them")
rng = np.random.default_rng(5); n = 8 * R; v = noise(n, rng) + tone(n, .3); y = coders(.45 * np.clip(v, -1, 1), sys.argv[1]) / .45; k = int(np.argmax([np.dot(y[3000:-3000], np.clip(v, -1, 1)[3000 - s:n - 3000 - s]) for s in range(-60, 61)])) - 60
print(f"   opening handshake {(abs(x[2000:42000]) < .315).mean():.2f}; noise, 17 to 25 s {(abs(x[17 * R:25 * R]) < .315).mean():.2f}; imitation {(abs(y) < .7).mean():.2f} (shift by the coders {k} samples)")
i = abs(y) < .7; print(f"   imitation: truly under the limit {(abs(v) < 1).mean():.2f} of all samples; of those that seem so, {(abs(v)[i] < 1).mean():.2f}; error of the file {(y - np.clip(v, -1, 1)).std():.2f} limits; LONE's heights over 0.45: spread {(abs(x[17 * R:25 * R]) / .45).std():.2f}, imitation {abs(y).std():.2f}", flush=True)
print("1. GATE: likeness to ZUFCHO's handshake")
for name, q in (("opening (settings chosen here)", handshake(0, 14.7, 16.2)), ("CLOSING", handshake(74, 72.5, 74.0))):
    y, ph, k = q; print(f"   {name}: starts at {(k + EDGE) / R:.3f} s, tone's phase {ph:.2f}; as in the file {like(y):.3f}, tone subtracted {like(less_tone(y, ph)):.3f}, undone {like(undo(y, tone(len(y), ph), **FROZEN)):.3f}", flush=True)
for f in (1194, 1394): r = [like(undo(y, tone(len(y), p / 10, f), pitch=f, **FROZEN)) for p in range(10)]; print(f"   CLOSING with a wrong tone of {f} Hz, ten phases: best {max(r):.3f}; all", " ".join(f"{v:.3f}" for v in r), flush=True)
