"""Why several sounds of LIMIT pass chance in pairs.txt: a low rate, or their own overtones? Later addition 4 of CHECKS.txt. After measure.py, from the project folder:
  OMP_NUM_THREADS=1 nice PYTHON -B analysis/limit-page/pairs2.py WORK > analysis/limit-page/pairs2.txt"""
from pairs import *
def top(x, n=7):
    s = scores(pattern(x)); o = []
    for k in np.argsort(-s):
        if all(abs(k - j) * BIN > 120 for j in o): o.append(k)
        if len(o) == n: break
    return ", ".join(f"{RATES[k] * BIN:.0f} ({s[k]:.3f})" for k in o)
w = np.frombuffer(raw(glob.glob("one-offs/second-channel/WINGSET-*")[0], "-ss", "49.4", "-t", "3.4", "-map", "0:a:0", "-ac", "1", "-ar", str(R), "-f", "f32le"), np.float32).astype(float)
print("The seven best rates of each sound, more than 120 Hz apart\n  WINGSET:", top(w), flush=True)
for i, c in LIST: print(f"  {'16 left' if i == 16.5 else i}: {top(get(i, c))}", flush=True)
print("The same with copies of a low rate added by this project, as in pairs.py")
for i, c in ((1, 0), (7, 0), (16, 1), (17, 1)):
    for r in (2400, 5000): x = get(i, c); print(f"  {i}, {r} added: {top(squeeze(x + low(x, r)))}", flush=True)
