"""second.py FILE CHANNEL [CLOCK] : second route, written apart from scan.py; no spectrum, no decoder, no table of codes.
The number 32,767 opened as VOX is: floor, floor, up by 2,910 of 4,096, floor, for ever. So single peaks must leave the floor and come back, all to ONE height, at places a whole number of turns apart.
Finds peaks between two rests at the lowest height; prints the commonest distance between neighbouring peaks (turn), the clock (4 / turn), the heap of heights in % of the span, and how many of the distances are whole turns. CHANNEL 0, 1 or m."""
import sys, subprocess, numpy as np
f, ch = sys.argv[1], sys.argv[2]; pan = "pan=mono|c0=.5*c0+.5*c1" if ch == "m" else f"pan=mono|c0=c{ch}"; fl = -1 if "flip" in sys.argv else 1
p = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-i", f, "-map", "0:a:0", "-af", "aformat=channel_layouts=stereo,"+pan, "-ar", "44100", "-f", "s16le", "-"], stdout=subprocess.PIPE); T, H, k0 = [], [], 0
while True:
    q = p.stdout.read(2*44100*60)
    if len(q) < 8820: break
    x = fl*np.frombuffer(q[:len(q)//2*2], "<i2").astype(float); lo, hi = np.percentile(x[::7], [.05, 99.95]); 
    if hi-lo > 20:
        h = (x-lo)/(hi-lo)*100; low = h < 12; e = np.flatnonzero(np.diff(low.astype(int))); a = e[:-1][low[e[:-1]]]+1; b = e[1:][low[e[:-1]]]+1    # a..b: away from the floor
        if len(a):
            c = np.r_[0, np.cumsum(h)]; g = np.r_[0, np.cumsum(h*np.arange(len(h)))]; m = (g[b]-g[a])/(c[b]-c[a]); pk = np.array([h[i:j].max() for i, j in zip(a[:400000], b)]); T.append(np.r_[m[:len(pk)]+k0, np.nan]); H.append(np.r_[pk, np.nan])
    k0 += len(x)
if not T: print(f.split("/")[-1][:30], ch, "no peaks from the floor"); sys.exit()
t, h = np.concatenate(T), np.concatenate(H); d = np.diff(t); ok = np.isfinite(d) & (np.abs(np.diff(h)) < 4); d1 = d[ok]; hh = h[:-1][ok]
if len(d1) < 30: print(f.split("/")[-1][:30], ch, "fewer than 30 neighbouring peaks of one height"); sys.exit()
L = np.log(d1); q, e = np.histogram(L, np.arange(1, 10, .02)); i = q.argmax(); u = np.median(d1[np.abs(L-e[i]-.01) < .02])
if len(sys.argv) > 3 and sys.argv[3] not in ("flip",): u = 4*44100/float(sys.argv[3])
one = np.abs(d1/u-1) < .03; k = np.histogram(hh[one], np.arange(0, 104, 2))[0]; r = d1/u; near = r < 6.5
print(f.split("/")[-1][:30], ch, "peaks", int(np.isfinite(t).sum()), "neighbours of one height", len(d1), "| turn %.3f samples = clock %.2f a second, %.1f%% of them one turn apart, %.1f%% of those under 6.5 turns within 0.05 of a whole number (luck 10%%)" % (u, 4*44100/u, 100*one.mean(), 100*(np.abs(r[near]-np.round(r[near])) < .05).mean()), "| height of these peaks: middle %.1f%% of the span, heap at %d%% with %.0f%% of them within 3 points" % (np.median(hh[one]), 2*k.argmax()+1, 100*(np.abs(hh[one]-np.median(hh[one])) < 3).mean()))
