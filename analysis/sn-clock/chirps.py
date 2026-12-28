"""chirps.py : ordinary sounds with sharp pitches, slowed or not, compressed as ⊕BELT; how many are taken for a clock?"""
import sys, pickle, subprocess
from records import *
rng = np.random.default_rng(11); x = []; job = []; p = 0
for i in range(800):
    d = float(rng.choice([.06, .1, .2, .4, .8])); n = int(d*SR); t = np.arange(n)/SR; f = float(np.exp(rng.uniform(np.log(150), np.log(4000)))); k = i % 8; ph = f*t
    if k == 0: y = 2*(ph % 1)-1
    elif k == 1: y = np.sign(np.sin(2*np.pi*ph))
    elif k == 2: y = np.maximum(np.sin(2*np.pi*ph), 0)
    elif k == 3: y = np.sin(2*np.pi*ph+3*np.sin(2*np.pi*ph*rng.uniform(.2, 3)))
    elif k == 4: y = 2*((f*(t+t*t*rng.uniform(-.5, .5)/d)) % 1)-1
    elif k == 5: q = np.exp(rng.uniform(np.log(150), np.log(4000), 6)); y = 2*((q[(t*20).astype(int) % 6]*t) % 1)-1
    elif k == 6: y = np.maximum(np.sin(2*np.pi*ph)*np.sin(2*np.pi*ph*rng.uniform(.05, .9)), 0)
    else: y = rng.normal(size=n)*(ph % 1 < .3)
    y = y+rng.normal(size=n)*y.std()*float(rng.choice([0, .03, .1, .3])); y = (y-y.mean()); y *= .5/np.abs(y).max(); job.append((k, f, d, p, n)); x += [y, np.zeros(2205)]; p += n+2205
x = np.concatenate(x); os.makedirs(W+"/own", exist_ok=True); subprocess.run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-c:a", "aac", "-b:a", "96k", W+"/own/chirps.m4a"], input=np.c_[x, x].astype("<f4").tobytes(), check=True)
y = decode(W+"/own/chirps.m4a", SR)[:, 0].astype(float); lag = int(np.argmax(irfft(rfft(y[:2**19], 2**20)*np.conj(rfft(x[:2**19], 2**20)))[:4096])); R = []
for k, f, d, a, n in job:
    s = y[a+lag+176:a+lag+n-176]; r, sw, q, u, v, ok = judge2(s); R.append((k, f, d, r, sw, q, u, v, eighths(values(s, r, 15000)[1])[0][2] if ok else 0, ok))
P1 = [q for q in R if q[9]]; print("chirps", len(R), "| taken for a clock:", len(P1), "| also with records of 8:", sum(q[8] < -6 for q in P1)); [print("  kind %d pitch %.0f length %.2f rate %.0f swing %.3f ratio %.1f | rest %.3f %.1f | eighths %.1f" % q[:9]) for q in P1]
