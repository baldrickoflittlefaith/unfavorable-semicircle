"""second.py: second route for the HITs in LOCUS, without texts.py. Own G.711 table (from ffmpeg's decoder), values read by windowed-sinc at 360.000 a second, place by the largest kurtosis of the stretch, no scale and no text used:
the lost slow drift is found from the low bytes alone (their heights are known: bytes 254 to 5), taken off, and every high byte is given its nearest heights. Prints the readings and, only then, the miss of the text at the place found by texts.py.
   python -B analysis/file-chains/second.py FILE SECOND TEXT|- [forwards|backwards]"""
import sys, subprocess, numpy as np
from scipy.signal import savgol_filter
f, t0, txt = sys.argv[1], max(float(sys.argv[2]), 3.), sys.argv[3]; back = "backwards" in sys.argv; SR = 6000
T = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-f", "alaw", "-ar", "8000", "-ac", "1", "-i", "-", "-f", "s16le", "-"], input=bytes(range(256)), capture_output=True).stdout, "<i2")/256.      # heights in units of 1/128
x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t0-3), "-t", "7", "-i", f, "-map", "0:a:0", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout, "<f4").astype(float)*128
def val(d):
    q = (np.arange(int(6.8*360))+d)*SR/360+40; i = q.astype(int); k = np.arange(-24, 25); a = q[:, None]-i[:, None]-k[None]; w = np.sinc(a)*np.cos(np.pi*np.clip(a/25, -.5, .5))**2; return (x[(i[:, None]+k[None]).clip(0, len(x)-1)]*w).sum(1)
V = [val(d/16) for d in range(16)]; K = [((v-v.mean())**4).mean()/v.var()**2 for v in V]; d = int(np.argmax(K)); v = V[d]; print("place", d, "/16, kurtosis %.1f to %.1f" % (min(K), max(K)))
LOW = T[[254, 255, 0, 1, 2, 3, 4, 5]]; best = None
for p in (0, 1):                                   # which half holds the low bytes: the one whose heights lie nearer the eight, after a slow drift
    lo = v[p::2]; dr = np.zeros(len(lo))
    for it in range(12): u = LOW[np.abs((lo-dr)[:, None]-LOW[None]).argmin(1)]; dr = savgol_filter(np.clip(lo-u, -60, 60), 21 if it < 6 else 11, 2)
    e = float(np.median(np.abs(lo-dr-u)))
    if best is None or e < best[0]: best = (e, p, dr)
e, p, dr = best; hi = v[1-p::2]; n = min(len(hi), len(dr)); full = np.empty(2*n); full[p::2] = dr[:n]; j = np.arange(2*n)
# the drift is an alternating one in time as well as a slow one: both halves have their own; the high half's is taken so that the commonest high bytes fall on heights
hd = np.zeros(n)
for it in range(12): u = T[np.abs((hi[:n]-hd)[:, None]-T[None]).argmin(1)]; hd = savgol_filter(np.clip(hi[:n]-u, -12, 12), 31, 1)
g = hi[:n]-hd; b = np.abs(g[:, None]-T[None]).argmin(1); ch = [chr(c ^ 128) if 32 <= c ^ 128 < 127 else "." for c in b]; ch = ch[::-1] if back else ch
print("low bytes in half", p, "typical error %.2f units" % e); s = "".join(ch); print("nearest letters (blurred in A-law):"); [print("  ", s[i:i+100]) for i in range(0, len(s), 100)]
if txt != "-":
    c = np.frombuffer(bytes.fromhex(txt[4:]) if txt.startswith("hex:") else txt.encode(), "u1"); c = c[::-1] if back else c; h, h1 = T[c ^ 128], T[(c ^ 128)-1]; r = []
    W = [(D, q) for D in range(16) for q in (0, 1)]      # every place in the step and both halves; the rivals have the same freedom
    M2 = np.full((n-len(c), 32), 99.)
    for a, (D, q) in enumerate(W):
        z = V[D][q::2]
        for i in range(min(len(z), n)-len(c)): w = z[i:i+len(c)]; o = np.median(w-h); m = np.minimum(np.abs(w-o-h), np.abs(w-o-h1)); M2[i, a] = np.sqrt((np.minimum(m, 60)**2).mean())
    r = list(M2.min(1)); D, q = W[int(M2[int(np.argmin(r))].argmin())]; g = V[D][q::2]; p = 1-q
    o = np.argsort(r); print("text", repr(txt[:60]), len(c), "bytes,", "smallest miss %.2f units at %.2f s; next more than 3 away %.2f; middle %.2f" % (r[o[0]], t0-3+(40/SR)+(2*o[0]+1-p)/360, min(r[k] for k in o if abs(k-o[0]) > 3), np.median(r)))
    i = int(o[0]); print("heights read :", np.round(g[i:i+len(c)]).astype(int).tolist()); print("heights ought:", np.round(h).astype(int).tolist())
