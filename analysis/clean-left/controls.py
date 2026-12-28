"""controls.py TABLE OUTDIR : our own sounds, NOT originals. (i) the 767 values pasted 42 times, (ii) the same characters in random order, (iii) a rising pulse train that is no file. 781 a second, cut off, slowed to 100 by joining, volume 1.006, Vorbis at quality 4 (nominal 128, as the originals). Read by the same programs. Run: PYTHON -B controls.py bestfit1252.txt OUTDIR"""
import sys, subprocess; from lib import *; import solve as S, read2 as R2
from odd import bytes_, free, ODD
N = 767; rng = np.random.default_rng(24)
def join(v, r, fs=FS):
    """v (heights in steps, silence outside) played at r a second, joined at 95.45% of full width, sampled at fs."""
    M = int(len(v)*fs/r); u = np.arange(M)*r/fs; o = np.zeros(M); k = np.round(u).astype(int); w = np.concatenate([np.zeros(80), v, np.zeros(80)])
    for d in range(-60, 61): t = u-(k+d); o += np.sinc(.9545*t)*.9545*np.cos(np.pi*t/124)**2*w[np.clip(k+d+80, 0, len(w)-1)]
    return np.clip(o, -128, 127)
def vorbis(x, f):
    y = np.concatenate([np.zeros(FS), x*1.0058, np.zeros(FS)])/128; z = np.stack([y, np.zeros(len(y))], 1).astype("<f4").tobytes()
    subprocess.run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-f", "f32le", "-ar", str(FS), "-ac", "2", "-i", "-", "-c:a", "libvorbis", "-q:a", "4", f], input=z, check=True)
if __name__ == "__main__":
    b = np.loadtxt("bytes.txt"); T = sys.argv[1]; D = sys.argv[2]; pr = R2.predict("cp437", T); pos = R2.pairs(); C = list(pos); q = b.copy(); idx = [(pos[c]-701) % N for c in C]; q[idx] = b[rng.permutation(idx)]
    t = np.arange(3*N); h = 40+.77*((t/3.07) % (N/3.07)); pulse = np.where((t % 3.07) < 1, h, 0)[:N]
    for nm, v in (("OURS list", b), ("OURS shuffled", q), ("OURS pulse train", pulse)):
        seq = np.r_[v[:701], np.tile(v, 42), v[701:]]-128.; m = join(seq, 781); f = D+"/"+nm.replace(" ", "-")+".ogg"
        i = np.arange(int(len(m)*7.81)); y = np.interp(i/7.81, np.arange(len(m)), m); vorbis(y, f)
        u, y, R = S.loop(1, "webm", 0, 1, 0, 1) if False else (None,)*3
        x = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", f, "-af", "pan=mono|c0=c0", "-f", "f32le", "-"], capture_output=True).stdout, "<f4").astype("f8")*128; r = 767*441*(781*7.81/(781*7.81)); per = 8; M = N*per; j = np.arange(len(x)); s = FS; y = np.median([np.interp(s+(701+N*(k)+(np.arange(M)+.5)/per)*441., j, x) for k in range(0, 41)], 0)+128; u = (np.arange(M)+.5)/per; y = np.roll(y, 701*per)
        e, p, K = min((S.fit(u, y, p, K, it=2)[2].std(), p, K) for p in np.arange(-.1, .11, .05) for K in (366, 381)); z, _, ms, _ = S.fit(u, y, p, K, it=6)
        g = np.array([z[pos[c]] for c in C]); true = np.array([v[(pos[c]-701) % N] for c in C]); tab = np.array([pr[c] for c in C]); d = z-np.round(z)
        print("%s: closed loop misfit %.2f step; free reading off whole numbers %.3f (chance 0.289); characters within 2 of what was put in: %.1f%%, of the table: %.1f%%" % (nm, np.sqrt((ms**2).mean()), np.sqrt((d**2).mean()), 100*(np.abs(g-true) < 2).mean(), 100*(np.abs(g-tab) < 2).mean()))
        try:
            o = min((R2.held(u, y, pp, KK, (13, 10), pos) for pp in np.arange(-.05, .051, .01) for KK in (366, 369)), key=lambda t: t[1]); w = o[0]; g = np.array([w[pos[c]] for c in C])/1.0058; print("   line ends held: misfit %.2f; within 0.5 of what was put in %.1f%%, 1: %.1f%%, 2: %.1f%%; within 2 of the table: %.1f%%" % (o[1], *[100*(np.abs(g-true) < k).mean() for k in (.5, 1, 2)], 100*(np.abs(g-tab) < 2).mean()))
            bv = bytes_(pr); bv[ODD] = np.roll(b, 701)[ODD]; print("   wave of the list's bytes against it: miss %.2f, likeness %.5f" % min(free(u, y, bv, [], pp)[3:5] for pp in np.arange(-.1, .11, .02)), flush=True)
        except np.linalg.LinAlgError: print("   not solvable")
