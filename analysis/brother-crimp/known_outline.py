"""Test 2 on copies already known. PY -B known_outline.py > known_outline.txt"""
from outline import *; import glob
def f(p, a=0, n=None): return np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", str(a), "-i", p, *(["-t", str(n)] if n else []), "-map", "0:a:0", "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout, np.float32).reshape(-1, 2).copy()
def go(name, B, A, lo=.125, hi=64, sec=8.): ts, R = search(B, A, 0, 0, lo, hi, sec); report(name, ts, R, sec); [print("     piece at %6.1f s: %.3f at %.2f times slower, %+d semitones, %.2f s%s" % (t, *r[0][:4], " backwards" if r[0][4] else "")) for t, r in list(zip(ts, R))[::max(1, len(ts)//6)]]
d, r = read("DELOCK"), read("REDLOC"); go("DELOCK in REDLOC, 180 s, true 1.52 times, about +6 semitones", r[60*SR:240*SR, 0], d[30*SR:, 0], hi=16); go("the same, 40 s of REDLOC only", r[140*SR:180*SR, 0], d[30*SR:, 0], hi=16)
go("wrong pair: HOLDOUT in REDLOC, same settings", r[140*SR:180*SR, 0], read("HOLDOUT", 200, 120)[:, 0], hi=16)
c = read("CLEAN 0")[:, 0]; go("CLEAN 0, 2.65 s stretch in the 42 s one, true 16 times, +48 semitones", c[int(42.2*SR):int(84.5*SR)], c[int(2.4*SR):int(5.6*SR)])
neo = sys.argv[1]; nb = f(neo, 60, 60)[:, 0]; na = f(P+"/analysis/unstretched/neo-restored-whole.mp3")[:, 0]; print("NEO", len(nb)/SR, "restored", len(na)/SR); go("restored NEO in NEO, 60 s, true 14.89 times, pitch kept (0 semitones); the short one is this project's own work", nb, na)
