"""Parts C and D of CHECKS.txt: is a file that is known to be there found? Our own controls: stretches of known programs are opened as GSM, slowed, filtered, laid under LOCK's length, coded with Opus and decoded, then read as LOCK is.
  python -I -B known.py EMPTYFOLDER DOOM3.exe Hearthstone.exe ... > known.txt"""
import sys, os, subprocess, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from screen2 import *
from gsm import decode, slow, P
W = sys.argv[1]; hit = [0, 0]; g = np.random.default_rng(1)
def sound(d, path):                                            # d: 8-bit file sound at the old rate -> 48,000 a second through Opus, as f32 stereo
    n = int(len(d) * P); e = np.arange(n) / P; y = np.interp(e, np.arange(len(d)), d).astype("f4"); y = np.r_[np.zeros(int(15 * P), "f4"), y]; y *= .25 / max(1e-9, np.sqrt((y * y).mean())); y = y.clip(-1, 1)
    np.stack([y * 0, y], 1).astype("<f4").tofile(path + ".in"); os.system(f"ffmpeg -v error -y -f f32le -ar 48000 -ac 2 -i {path}.in -c:a libopus -b:a 128k {path}.webm && ffmpeg -v error -y -i {path}.webm -f f32le {path}.f32")
for p in sys.argv[2:]:
    b = open(p, "rb").read(); s = len(b)
    for k in range(5):
        at = int(s * (k + .5) / 5) if s > 33 * 6700 * 5 else int(g.integers(0, max(1, s - 33 * 6700))); at = min(at, max(0, s - 33 * 6700)); back = k % 2 == 0; d = decode(b[at:at + 33 * 6700]); d = slow(d[::-1] if back else d); t = W + "/ctl"; sound(d, t); r = pattern(t + ".f32")[FIRST:6681]
        good = np.frombuffer(b[at:at + 33 * 6700], "u1")[::33] >> 4 == 13; z = screen2(r, np.frombuffer(b, "u1"))
        # forwards block k of the sound is frame k; backwards block k is frame n-1-k
        n = (len(b[at:at + 33 * 6700]) // 33); place = z[3] * 33 + z[1] if len(z) > 3 else -1; true = at + 33 * (n - FIRST - len(r) if back else FIRST); ok = len(z) > 3 and abs(place - true) <= 66 and z[2] == ("backwards" if back else "forwards"); hit[0] += ok and z[0] >= .5; hit[1] += 1
        print(f"{os.path.basename(p)} from byte {at}, {'backwards' if back else 'forwards'}: good frames {good.mean():.1%}, marks {int(r.sum())}; best phi {z[0]:.3f} form {z[-1]} {z[2] if len(z) > 3 else ''} at byte {place} (true {true}): {'FOUND' if ok and z[0] >= .5 else 'right place, under 0.5' if ok else 'missed'}", flush=True)
print("found at the true place with 0.5 or more:", *hit)
