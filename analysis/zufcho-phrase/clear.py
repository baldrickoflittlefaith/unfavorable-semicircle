"""Part 3 of CHECKS.txt: the clearest version of the phrase, each step judged on a sentence whose undistorted sound is known.   python -B clear.py FOLDER > clear.txt   (writes the MP3s to clips/)
Uses the processor only. Steps: a = tops of the waves restored (the parts beyond the limit are filled so that the sound is as simple as possible in pitch and never below the limit); b = hiss taken away; c = pitches evened out."""
import sys, subprocess, numpy as np, scipy.signal as ss, scipy.fft as sf
from pathlib import Path
P = Path(__file__).resolve().parents[2]; D = Path(__file__).resolve().parent; W = Path(sys.argv[1]); SR = 44100; R = 44100
def ff(args, ch=1, inp=None): return np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", *args, "-f", "f32le", "-"], capture_output=True, **({"input": inp} if inp is not None else {"stdin": subprocess.DEVNULL})).stdout, "<f4").reshape(-1, ch).T
def zufcho(): return ff(["-i", str(P / "one-offs/second-channel/ZUFCHO-VVUJIxHRHUU.webm"), "-ar", str(SR)], 2)[0][:int(2.80 * SR)].astype("f8")
kw = lambda w: dict(window="hann", nperseg=w, noverlap=w * 3 // 4); st = lambda x, w=2048: ss.stft(x, SR, **kw(w))[2]; ist = lambda X, n, w=2048: ss.istft(X, SR, **kw(w))[1][:n]
def declip(x, lim=.93, it=300, win=2048, end=70, cap=99):                # consistent: samples under the limit are kept, the others may only go beyond it; the number of strong pitches grows step by step
    hi = np.median(x[x > .97]); lo = np.median(x[x < -.97]); up = x > lim * hi; dn = x < lim * lo; ok = ~(up | dn); y = x.copy(); n = len(x)
    for i in range(it):                         # soft limit falling from strong to weak
        Y = st(y, win); th = np.abs(Y).max() * 10 ** (-(10 + (end - 10) * i / it) / 20); Z = Y * (np.abs(Y) > th); z = ist(Z, n, win); z = np.pad(z, (0, n - len(z))); y = np.where(ok, x, np.where(up, np.clip(z, hi, cap * hi), np.clip(z, cap * lo, lo)))
    return y
def hiss(x, quiet, over=1.5, floor=.08):        # Wiener rule with the spectrum of the quiet part (start, end in s)
    X = st(x); p = np.abs(X) ** 2; a, b = (int(q * SR / 512) for q in quiet); N = p[:, a + 2:b - 2].mean(1, keepdims=True); q = ss.convolve2d(p, np.ones((1, 3)) / 3, "same"); g = np.maximum(1 - over * N / np.maximum(q, 1e-20), floor ** 2) ** .5; y = ist(X * g, len(x)); return np.pad(y, (0, len(x) - len(y)))
def even(x, ref=None, lo=90, hi=7000, most=30):  # the average strength of each third of an octave brought to that of ordinary speech, by at most `most` dB
    X = sf.rfft(x); f = sf.rfftfreq(len(x), 1 / SR); c = np.geomspace(lo, hi, 20); r = x if ref is None else ref; Q = np.abs(sf.rfft(r)) ** 2; l = np.array([Q[(f > a / 1.13) & (f < a * 1.13)].mean() for a in c]); g = -10 * np.log10(l) - 3 * np.log2(np.maximum(c, 300) / 300) * 1.5; g -= g.max(); g = np.maximum(g, -99); g = np.minimum(g, g.min() + most)
    G = 10 ** (np.interp(np.log(np.maximum(f, 1)), np.log(c), g) / 20); G[f < lo] *= (f[f < lo] / lo) ** 4; G[f > hi] = 0; return sf.irfft(X * G, len(x))
def simulate(seed_text, voice, x):              # a sentence of the same length, sent through what is seen in ZUFCHO: spectrum, rumble and hiss, limit, Vorbis. returns (before the limit and without noise, after all)
    w = subprocess.run(["espeak-ng", "-v", voice, "-s", "150", "-p", "20", "--stdout", seed_text], capture_output=True).stdout; q = ff(["-i", "-", "-ar", str(SR)], 1, w)[0].astype("f8"); i = np.flatnonzero(np.abs(q) > .02 * np.abs(q).max()); q = q[i[0]:i[-1]]; n = int(2.2 * SR); q = ss.resample(q, n)
    f, a = ss.welch(x[int(.44 * SR):int(2.62 * SR)], SR, nperseg=2048); _, b = ss.welch(q, SR, nperseg=2048); s = lambda p: np.exp(np.convolve(np.log(np.pad(p, 4, mode="edge") + 1e-16), np.ones(9) / 9, "valid")); G = np.sqrt(s(a) / s(b)); v = sf.irfft(sf.rfft(q) * np.interp(sf.rfftfreq(n, 1 / SR), f, G), n)
    out = np.zeros(len(x)); out[int(.42 * SR):int(.42 * SR) + n] = v; quiet = x[:int(.38 * SR)]; rng = np.random.default_rng(3); z = st(rng.normal(size=len(x))); _, p = ss.welch(quiet, SR, nperseg=2048); nz = ist(z * np.sqrt(p)[:, None] * np.sqrt(SR / 2), len(x)); nz = np.pad(nz, (0, len(x) - len(nz)))
    lo, hi = .5, 20.
    for _ in range(30):                         # loudness so that as many samples reach the limit as in ZUFCHO
        g = (lo * hi) ** .5; s_ = (np.abs(out * g + nz) > .97)[int(.44 * SR):int(2.62 * SR)].mean(); lo, hi = (g, hi) if s_ < .305 else (lo, g)
    y = np.clip(out * g + nz, -1, 1); fn = W / "sim.ogg"; subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-c:a", "libvorbis", "-b:a", "96k", str(fn)], input=y.astype("<f4").tobytes()); d = ff(["-i", str(fn), "-ar", str(SR)])[0].astype("f8"); return out * g, np.pad(d, (0, max(0, len(x) - len(d))))[:len(x)]
def quality(y, true):                           # dB, sound against everything else, 150 to 8,000 Hz, each third of an octave with its own best strength and all counted alike, only where the voice is
    a, b = int(.42 * SR), int(2.62 * SR); Y, T = sf.rfft(y[a:b]), sf.rfft(true[a:b]); f = sf.rfftfreq(b - a, 1 / SR); o = []
    for c in np.geomspace(170, 7100, 17): m = (f > c / 1.122) & (f < c * 1.122); r = (Y[m] * T[m].conj()).sum(); k = abs(r) ** 2 / (abs(Y[m]) ** 2).sum() / (abs(T[m]) ** 2).sum(); o.append(k)
    o = np.clip(o, 1e-3, .9999); return 10 * np.log10(np.mean(o) / (1 - np.mean(o))), 10 * np.log10(o / (1 - o))
TRY = [dict(lim=l, win=w, end=e) for l in (.88, .93, .97) for w in (1024, 2048, 4096) for e in (50, 70)]
CHOOSE = [("The seventh garden wall was painted blue before noon", "en-us"), ("Nobody carried the long ladder across the frozen river", "en-gb"), ("Our little train will never stop at that empty station", "en-us+m3"), ("Several bright lamps were hanging under the wooden bridge", "en-us+m7")]
JUDGE = [("Fourteen green bottles rolled along the narrow table", "en-us"), ("A quiet farmer planted onions behind the old mill", "en-gb+m4"), ("Yesterday the postman lost another heavy parcel", "en-us+m1"), ("The orange boat drifted slowly towards the harbour", "en-gb+m5")]
if __name__ == "__main__":
    x = zufcho(); C = [simulate(t, v, x) for t, v in CHOOSE]; r = []
    for k in TRY: r.append((np.mean([quality(declip(y, **k), t)[0] for t, y in C]), k))
    r.sort(key=lambda a: -a[0]); print("chosen on four known sentences (average dB, setting):"); [print("   %.2f" % a, k) for a, k in r]; best = r[0][1]; q0 = (0., .36)
    r = [(np.mean([quality(declip(y, **best, cap=k), t)[0] for t, y in C]), k) for k in (99, 4, 3, 2.5, 2)]; print("highest wave allowed, in limits (added after the first run, in which one thump at 1.1 s was restored to 6 times the limit): ", ", ".join("%g: %.2f" % (k, a) for a, k in r)); best["cap"] = max([z for z in r if z[1] < 99])[1]
    J = [simulate(t, v, x) for t, v in JUDGE]; S = {"as heard": lambda y: y, "tops restored": lambda y: declip(y, **best), "hiss taken away": lambda y: hiss(y, q0), "both": lambda y: hiss(declip(y, **best), q0)}
    print("judged on four other sentences, dB (sound against everything else, 150 to 8,000 Hz):")
    for n, g in S.items(): v = [quality(g(y), t)[0] for t, y in J]; print("   %-16s average %.2f; each %s" % (n, np.mean(v), " ".join("%.1f" % a for a in v)))
    y = declip(x, **best); a, b = int(.44 * SR), int(2.62 * SR); f, p = ss.welch(x[a:b], SR, nperseg=4096); _, q = ss.welch(y[a:b], SR, nperseg=4096)
    print("ZUFCHO, change of strength by restoring the tops, dB:", ", ".join("%d-%d Hz %.1f" % (l, h, 10 * np.log10(q[(f >= l) & (f < h)].sum() / p[(f >= l) & (f < h)].sum())) for l, h in ((60, 150), (150, 300), (300, 500), (500, 800), (800, 1600), (1600, 2500), (2500, 4000), (4000, 8000))), "; highest wave now %.2f of the limit" % np.abs(y).max())
    B = ((60, 150), (150, 300), (300, 500), (500, 800), (800, 1600), (1600, 2500), (2500, 4000)); st_ = lambda z: np.array([[10 * np.log10(ss.welch(z[int(t * SR):int((t + .1) * SR)], SR, nperseg=4410)[1][int(l / 10):int(h / 10)].sum() + 1e-16) for l, h in B] for t in np.arange(.45, 2.6, .1)])
    print("   added later: middle of the changes in 22 steps of 0.1 s, so that the thump does not count:", ", ".join("%d-%d Hz %.1f" % (*b_, v) for b_, v in zip(B, np.median(st_(y) - st_(x), 0)))); print("   the same in the four sentences:", " | ".join(" ".join("%.1f" % v for v in np.median(st_(declip(z, **best)) - st_(z), 0)) for t, z in J))
    print("   the same in the four sentences, 800-1600 Hz:", " ".join("%.1f" % (10 * np.log10((lambda u, v: v[(f >= 800) & (f < 1600)].sum() / u[(f >= 800) & (f < 1600)].sum())(ss.welch(z[a:b], SR, nperseg=4096)[1], ss.welch(declip(z, **best)[a:b], SR, nperseg=4096)[1]))) for t, z in J))
    o = D / "clips"; o.mkdir(exist_ok=True); fin = S["both"](x); np.save(W / "restored.npy", fin.astype("f4"))
    def mp3(z, name, title, slow=False):
        z = even(z)[int(.36 * SR):int(2.72 * SR)]; n = int(.02 * SR); z[:n] *= np.linspace(0, 1, n); z[-n:] *= np.linspace(1, 0, n); z = np.concatenate([np.zeros(SR // 4), z, np.zeros(SR // 2)] * 3); fl = ("rubberband=tempo=0.5:pitchq=quality:window=long," if slow == "tempo" else "asetrate=22050,aresample=44100," if slow else "") + "loudnorm=I=-18:TP=-2:LRA=11,aresample=44100"
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af", fl, "-metadata", "title=" + title, "-metadata", "comment=Made by this project from the left channel of ZUFCHO; played three times", "-c:a", "libmp3lame", "-b:a", "192k", str(o / name)], input=(z / np.abs(z).max() * .5).astype("<f4").tobytes())
    mp3(x, "1-as-uploaded-evened.mp3", "ZUFCHO left, as uploaded, pitches evened out"); mp3(fin, "2-restored.mp3", "ZUFCHO left, restored by this project"); mp3(fin, "3-restored-half-speed.mp3", "ZUFCHO left, restored, half speed, pitch an octave lower", True); mp3(fin, "4-restored-half-tempo.mp3", "ZUFCHO left, restored, half tempo, same pitch", "tempo")
