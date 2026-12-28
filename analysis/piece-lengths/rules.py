"""rules.py : distance between joins, overlap and search window that each program's source gives. s = times slower (tempo = 1/s); raised p times without change of length: tempo 1/p, then divided by p.
As a program: the table (table.txt) and the predictions for each soundtrack."""
import math
def st(rate, t, seq=(125., 50.), seek=(25., 15.), ov=8, whole=False):
    """SoundTouch 1.4 and later: calcSeqParameters, calculateOverlapLength (TDStretch.cpp)"""
    k = lambda lo, hi: min(lo, max(hi, lo+(hi-lo)/1.5*(t-.5))); q = int(k(*seq)+.5); e = int(k(*seek)+.5)
    o = 2**int(math.log2(rate*ov/1000)+.5) if whole else max(16, rate*ov//1000)//8*8
    w = max(rate*q//1000, 2*o); return w-o, o, rate*e//1000
def stold(rate, t): o = (rate*12//1000)//8*8; return rate*82//1000-o, o, rate*14//1000        # fixed 82, 14, 12 ms
def sox(rate, t, prof="default", q=False):
    ms, pw, od, sd = dict(default=(82, 0, 6.833, 5.587), m=(82, 1, 7, 6), s=(35, .33, 2.5, 2.14), l=(20, 1, 2, 2))[prof]; g = max(10, ms/max(t**pw, 1)); o = min(g/od, g/2)
    G = int(rate*g/1000+.5); O = int(max(rate*o/1000+4.5, 16))&~7; O -= 8 if 2*O > G else 0; return G-O, O, int(rate*(0 if prof == "l" else g/sd)/1000+.5)
def atempo(rate, t): w = rate//24; n = 1 << int(math.log2(w)); w = n if n == w else 2*n; return w//2, w//2, w
def scaletempo(ms): return lambda rate, t: (int(rate*ms/1000), int(int(rate*ms/1000)*.2), int(rate*14/1000))
def fixed(n): return lambda rate, t: (n, n, 0)
def paulms(ms): return lambda rate, t: (2**int(math.log2(rate*ms/1000)+.5), 0, 0)
def scpitch(ws): return lambda rate, t: (((int(ws*rate)+2)&~3)//4, 0, 0)
RULES = {}
def add(n, f): RULES[n] = f
add("SoundTouch 1.4 to 1.9.2; Audacity 2.0.6 to 3.2.0", st); add("  the same, whole-number build", lambda r, t: st(r, t, whole=True))
add("SoundTouch 2.0 to 2.4.1", lambda r, t: st(r, t, (90., 40.), (20., 15.))); add("  2.x, whole-number build", lambda r, t: st(r, t, (90., 40.), (20., 15.), whole=True))
add("SoundTouch 1.3.1; Audacity 2.0.0 to 2.0.5", stold); add("SoX tempo, pitch", sox)
for p in "msl": add("SoX tempo -"+p, lambda r, t, p=p: sox(r, t, p))
add("ffmpeg atempo", atempo); add("scaletempo, mpv and MPlayer (60 ms)", scaletempo(60)); add("scaletempo, VLC (30 ms)", scaletempo(30)); add("scaletempo2, mpv (12 ms, half)", lambda r, t: (round(r*.012)//2, 0, 0))
add("Paulstretch, Audacity (0.25 s)", paulms(250)); add("Paulstretch, Python (0.25 s, 11,250 / 2)", fixed(5625)); add("SuperCollider PitchShift (0.2 s)", scpitch(.2)); add("SuperCollider PitchShift (0.1 s)", scpitch(.1))
if __name__ == "__main__":
    F = [1/14.8907, 1/4.2303, .5, .75, 1.25, 1.5, 2, 4]
    for r in (44100, 48000):
        print("Distance between joins in samples, at %d a second, by speed (tempo; 0.5 is half speed). In brackets overlap and search window at the first speed.\n%-52s" % (r, "")+" ".join("%6.3f" % f for f in F))
        for n, f in RULES.items(): print("%-52s" % n+" ".join("%6d" % f(r, t)[0] for t in F)+"   (%d, %d)" % f(r, F[0])[1:])
        print()
    print("PREDICTIONS at the measured factors. 48,000 is given in samples at 44,100, as if converted afterwards.\n%-52s %-9s %-9s %-18s %s" % ("measured", "NEO 5160", "FORM 5160", "GOLDEN 1615.85", "length^2/advance 5156 to 5161"))
    p = 3.19337; n = 0
    for r in (44100, 48000):
        for k, f in RULES.items():
            a, b, c = f(r, 1/14.8907)[0], f(r, 1/4.2303)[0], f(r, 1/p)[0]; q = 44100/r; h = [abs(a*q-5160) <= 1, abs(b*q-5160) <= 1, abs(c*q/p-1615.85) <= 1]; n += 1
            print("%-45s %5d  %9.2f %9.2f %9.2f %17.1f  %s" % (k, r, a*q, b*q, c*q/p, c*q, "AGREES with "+", ".join(w for w, g in zip(("NEO", "FORM", "GOLDEN"), h) if g) if any(h) else ""))
    print("%d cases (17 rules, 2 rates). Luck that some case agrees with one given length within 1 sample, if lengths were spread evenly over 500 to 6,000: %.3f" % (n, 1-(1-2/5500)**n))
    print("\nFACTORS that would give the lengths of unknown factor. tempo = speed of the sound against its source at the same pitch; raised/lowered = pitch, same length.")
    for nm, P, tol in (("RETIO, WINGSET", 1853.0, .2), ("SQEN, RESQEN", 3839.46, .3), ("BERING (tribute)", 2690.345, .05)):
        print(nm, P)
        for r in (44100, 48000):
            q = 44100/r
            for k, f in RULES.items():
                T = [i/2000 for i in range(100, 20001)]; ok = [t for t in T if abs(f(r, t)[0]*q-P) <= tol]
                if ok: print("   %-50s %d tempo %.3f to %.3f; or pitch lowered to %.3f to %.3f" % (k, r, min(ok), max(ok), 1/max(ok), 1/min(ok)))
                z = [i/20000 for i in range(20020, 160001)]; ok = [x for x in z if abs(f(r, 1/x)[0]*q/x-P) <= tol]; g = []
                for x in ok:
                    if g and x-g[-1][1] < .001: g[-1][1] = x
                    else: g.append([x, x])
                if g: print("   %-50s %d pitch raised %s" % (k, r, "; ".join("%.4f to %.4f" % tuple(x) for x in g)))
                if k.startswith(("SoX", "ffmpeg")):                       # these stretch first and change the rate afterwards also when LOWERING, so pieces grow
                    y = [i/20000 for i in range(2000, 19990)]; y = [x for x in y if abs(f(r, 1/x)[0]*q/x-P) <= tol]
                    if y: print("   %-50s %d pitch lowered, rate changed last: to %.4f to %.4f" % (k, r, min(y), max(y)))
