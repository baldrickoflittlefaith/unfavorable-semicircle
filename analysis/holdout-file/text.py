"""text.py KINDS.npz KEY.npy LETTERS.npz EDGES.npz RESET.f32 : the text HOLDOUT spells, its dropped characters and its cuts; then a second reading from RESET STRANGE YD alone (each second named by the average it is most like)."""
import sys, numpy as np
from scipy.signal import resample_poly
lab = np.load(sys.argv[1])["lab"]; key = np.load(sys.argv[2], allow_pickle=True).item(); T = "".join(key[g] for g in lab)
LINES = """By the swing of the square man
the tide of the seawater
seeps beneath the hidden rock
In the murkiness a generation will soon arrive
Violet orange often
gives rise to the the blue moon of yesteryear
A day in a drop is an ocean in a monsoon
To generate clouds a storm becomes frightened
A synchronized system is well distilled
While truth is carefully allocated
Such is a message of a simple thing
A source of lost ancient wishes
The time of tommorow is the bed of tracks
Hidden best of all is the distortion in flesh
The aggregate is abrasive the bureaucracy belated
A time for new ages comes at a cost and wind of silence
For the lost past is a answer to hope
The future has penmanship Ink of its work has already been split""".split("\n")   # put together from the eight turns; line ends taken from the poem of FEND, FOND and MAX TEND, they have no sound
C = "".join(LINES); n = len(C); CC = C*3; p = 0; i = 0; ok = 0; drops = []; jumps = []
while i < len(T):
    if T[i] == C[p % n]: ok += 1; i += 1; p += 1; continue
    k = min(8, len(T)-i); s = next((d for d in (1, 2) if CC[p % n+d:p % n+d+k] == T[i:i+k]), None)
    if s: drops += [(i, C[(p+e) % n], (p+e) % n) for e in range(s)]; p += s; continue
    k = min(14, len(T)-i); q = [j for j in range(n) if CC[j:j+k] == T[i:i+k]]; jumps.append((i, p % n, q)); 
    if not q: print("no place for piece", i, repr(T[i-10:i+20])); i += 1; continue
    p = q[0]
print("the text: %d characters with spaces, no line ends. Pieces that follow it: %d of %d; dropped characters: %d; cuts: %d" % (n, ok, len(T), len(drops), len(jumps)))
print("dropped (piece, time, character):", "; ".join("%d %d:%02d %r in '%s'" % (a, a*1.000139//60, a*1.000139 % 60, c, CC[n+q-6:n+q+6]) for a, c, q in drops)); print("dropped in order:", "".join(c for _, c, _ in drops))
for a, b, q in jumps: print("cut at piece %d (%d:%02d): from after '%s' to '%s'" % (a, a*1.000139//60, a*1.000139 % 60, CC[n+b-15:n+b], CC[q[0]:q[0]+15] if q else "?"))
d = np.load(sys.argv[3]); pad = int(d["pad"]); M = np.array([resample_poly(a[pad+2205:pad+2205+39680], 1, 4)[:9900] for a in d["avg"]]); M /= np.sqrt((M**2).sum(1, keepdims=True)); ed = np.load(sys.argv[4])["edge"][:len(lab)]; r = np.memmap(sys.argv[5], "<f4", "r"); N = 1 << 14; F = np.fft.rfft(M, N).conj(); out = []; m2 = []
for e in ed:
    a = int((e+.0726+.045)*48000); y = resample_poly(np.array(r[a:a+44800], float), 147, 640)[:10200]; c = np.abs(np.fft.irfft(np.fft.rfft(y, N)*F, N)[:, :200]).max(1)/np.sqrt((y[:9900]**2).sum()); o = np.argsort(-c); out.append(o[0]); m2.append((c[o[0]], c[o[1]]))
m2 = np.array(m2); print("RESET STRANGE YD read alone: %d of %d seconds get the same character; likeness of the best %.3f at least, of the second best %.3f at most" % ((np.array(out) == lab).sum(), len(lab), m2[:, 0].min(), m2[:, 1].max()))
