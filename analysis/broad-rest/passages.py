"""passages.py WIDE_DIR REST.npz BROAD.npy : step 4. Share of the known file, upper edge of the layer (B solved up to 760 Hz), and 20 s of the layer as mp3."""
import sys, subprocess, numpy as np
fs = 11025; W = sys.argv[1]; R = np.load(sys.argv[2]); x = np.load(sys.argv[3], mmap_mode="r"); T, F, M = R["t"], R["f"], R["M"]
def edge(u, lo, hi):
    n = fs; p = np.mean([np.abs(np.fft.rfft((u[i:i+n]-u[i:i+n].mean())*np.hanning(n)))**2 for i in range(0, len(u)-n+1, n//4)], 0); p = np.convolve(p, np.ones(7)/7, "same"); h = p[lo:hi].mean(); k = hi+int(np.argmax(p[hi:760] < h/4)); return k if p[hi:760].min() < h/4 else 0, 10*np.log10(p[520:700].mean()/h)
for k, name, a, b in (("a", "7:29", 445, 465), ("b", "10:17", 610.5, 630.5), ("c", "49:22", 2957, 2977), ("d", "25:00", 1500, 1560), ("e", "31:20", 1880, 1940), ("f", "12:40", 760, 820)):
    z = np.load(f"{W}/wide-{k}.npz"); e, d = edge(z["B"][fs//2:int((b-a-.5)*fs)], 380, 460); m = (T >= a) & (T < b-.4); on = F[m] != "-"; sh = []; tot = []
    for t in T[m][on]: i = int(t*fs); u, v = R["A"][i:i+fs//2], R["B"][i:i+fs//2]; sh.append(u.var()/(u.var()+v.var()))
    y = np.asarray(x[int(a*44100):int(b*44100)]).astype(float)
    print("%-6s %7.1f to %7.1f s | file: %s in %d of %d windows | share of the energy: median %.2f, quarter %.2f, three quarters %.2f | wave cut off %.0f%% of the time | model and wave %.3f | edge of the layer %d Hz (520-700 Hz %.0f dB under 380-460)" % (name, a, b, "+".join(sorted(set(F[m][on]))), on.sum(), m.sum(), *np.quantile(sh, [.5, .25, .75]), 100*(1-M[m][:, 5].mean()), np.median(M[m][on, 1]), e, d))
    if k in "abc":
        u = R["B"][int(a*fs):int(b*fs)]; j = np.repeat(np.arange(0, len(u), fs//4), fs//4)[:len(u)]; u = u-np.convolve(np.pad(u, fs//20, mode="edge"), np.ones(fs//10)/(fs//10), "same")[fs//20:fs//20+len(u)]; g = (y-y.mean()).std()/u.std(); o = np.clip(u*g, -32767, 32767).astype("<i2"); f = "rest-%s.mp3" % name.replace(":", "m")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "s16le", "-ar", str(fs), "-ac", "1", "-i", "-", "-ar", "44100", "-b:a", "96k", f], input=o.tobytes(), check=True); print("   saved", f, "level x%.2f, clipped %.2f%%" % (g, 100*(abs(u*g) > 32767).mean()))
