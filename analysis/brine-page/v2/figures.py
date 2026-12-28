"""Pictures and sounds of the page BRINE, all from the files held. Run from the project folder:   PYTHON -B analysis/brine-page/v2/figures.py [NAME ...]     PYTHON has numpy, scipy, matplotlib; ffmpeg is needed.
bytes    bytes-to-wave.png: a word of Google's licence as bytes, the wave of BRINE 0 where it is played, and the pitches heard
library  library.png: BRINE 0 against Qt5WebKit.dll 5.5.1, from analysis/brine-program/brine0_qtwebkit.txt
table    table.png: the function table in BRINE 0, read here from the WAV
edge     edge.png: the upper edge of the hiss in eleven other BRINE videos beside the curves calculated in analysis/resampler/rules.py
copies   copies.png: BRINE 2 without its hiss, from the WebM and from the MP4 copy
sounds   hiss-licence.mp3 and posted-then-freed.mp3; the hiss is lowered to -36 dB (rms of full scale)"""
import sys, glob; sys.path[:0] = ["analysis/diagrams-sound", "analysis/resampler", "analysis/brine-program"]
from look import *; from scipy.signal import resample_poly, stft, welch
O = "analysis/brine-page/v2/"; WAV = "sources/web-finds/tomasf.se/20250820222836_BRINE0.wav"; M = "archive-org/unfavorable-semicircle-archive/extracted-brine-mp4/♐BRINE %d.mp4"; W = lambda n: glob.glob(f"brine/BRINE {n}-*.webm")[0]
def fig_bytes():
    T = open("analysis/brine-program/lead_check.py").read().split('T = """')[1].split('"""')[0].replace("\n", "\r\n"); b = np.frombuffer(T.encode(), "u1").astype(float); first = 384776; w = "Redistribution"; i = T.index(w); n = len(w)   # first: byte of BRINE 0 where the text begins, found by lead_check.py
    L, Q = sound(WAV, 0, 80, 40000); x = L - .594 * Q; c = max(((np.corrcoef(x[first * 8 + p:][:len(b) * 8:8], b)[0, 1], p) for p in range(-12, 13)), key=lambda q: abs(q[0])); p = first * 8 + c[1]; v = x[p:][:len(b) * 8:8]; g, h = np.polyfit(v[i:i + n], b[i:i + n], 1); s = (g * v + h)[i:i + n]
    print(f"the 1,415 characters start at {p / 40000:.4f} s; likeness of all heights with the bytes {c[0]:.3f} (slow changes left in); for the {n} letters shown {np.corrcoef(v[i:i + n], b[i:i + n])[0, 1]:.3f}, mean miss {np.abs(s - b[i:i + n]).mean():.0f} of 256; they play at {(p + 8 * i) / 40000:.4f} s")
    fig = plt.figure(figsize=(10, 13.4)); t = np.arange(n)
    fig.text(.02, .972, "1. The text, and its bytes in the file"); a = bare(fig.add_axes([.02, .872, .96, .085])); a.set_xlim(-.5, n - .5); a.set_ylim(0, 2)
    for k in t: a.text(k, 1.45, w[k], ha="center", va="center", fontsize=30); a.text(k, .45, "%d" % b[i + k], ha="center", va="center", color=ORANGE, fontsize=23)
    fig.text(.02, .815, "2. Orange: each byte as a height.\n    Blue: the wave of BRINE 0 at 1:17", va="center", linespacing=1.05); a = bare(fig.add_axes([.02, .48, .96, .285])); a.set_xlim(-.5, n - .5); a.set_ylim(55, 132)
    e = np.arange(-4, 8 * n - 3); a.plot(e / 8, g * x[p + 8 * i + e] + h, color=BLUE, lw=5); a.vlines(t, 55, b[i:i + n], color=ORANGE, lw=2, alpha=.5); a.plot(t, b[i:i + n], "o", color=ORANGE, ms=15)
    fig.text(.02, .46, "14 letters last 0.0028 seconds", color=DIM, va="center"); fig.text(.02, .372, "3. Pitches over 6 seconds: hiss,\n    with nothing above 2,500 Hz", va="center", linespacing=1.05)
    L, Q = sound(WAV, 74, 6); f, u, z = stft(L, 44100, nperseg=1024, noverlap=768); k = f < 5000; a = fig.add_axes([.14, .06, .84, .235]); a.imshow(20 * np.log10(np.abs(z[k]) + 1e-9), origin="lower", aspect="auto", extent=[0, 6, 0, f[k][-1]], cmap="Blues_r", vmin=-95, vmax=-35); a.set_ylim(0, 4990); a.set_yticks([0, 2500]); a.set_yticklabels(["0", "2,500"]); a.set_xticks([0, 2, 4, 6]); a.set_xticklabels(["1:14", "1:16", "1:18", "1:20"]); a.get_xticklabels()[-1].set_ha("right"); fig.text(.02, .27, "Hz", color=DIM)
    fig.savefig(O + "bytes-to-wave.png", dpi=100)
def fig_library():
    d = np.loadtxt("analysis/brine-program/brine0_qtwebkit.txt", skiprows=1); t = (d[:, 0] + 3000) / 5000; k = (d[:, 0] >= 355638) & (d[:, 0] + 6000 <= 765300); good = d[:, 1] >= .9; print(f"blocks at 0.9 or more: {good.sum()} of {len(d)}, from {d[good, 0].min() / 5000:.1f} to {(d[good, 0].max() + 6000) / 5000:.1f} s, likeness {d[good, 1].min():.3f} to {d[good, 1].max():.3f}, middle {np.median(d[good, 1]):.3f}; same blocks backwards {d[good, 4].min():.3f} to {d[good, 4].max():.3f}; file place less video place: {sorted(set((d[good, 2] - d[good, 0]).astype(int)))}")
    fig = plt.figure(figsize=(10, 7.6)); a = fig.add_axes([.1, .15, .87, .56]); a.plot(t, d[:, 4], "o", color=ORANGE, ms=7); a.plot(t, d[:, 1], "o", color=BLUE, ms=7); a.set_xlim(0, 180); a.set_ylim(0, 1.04); a.set_yticks([0, .5, 1]); a.set_xticks([0, 60, 120, 180]); a.set_xticklabels(["0:00", "1:00", "2:00", "3:00"]); a.get_xticklabels()[-1].set_ha("right"); [a.axvline(v, color=DIM, lw=1.5, ls="--") for v in (21.2, 71.1, 153.1)]; [a.spines[s].set_visible(False) for s in ("top", "right")]
    fig.text(.02, .93, "Likeness with Qt5WebKit.dll 5.5.1", color=BLUE); fig.text(.02, .865, "The same with its bytes reversed (control)", color=ORANGE); [fig.text(.1 + .87 * u / 180, .74, s, ha="center") for u, s in ((11, "table"), (46, "code"), (112, "Web Inspector"), (167, "other"))]; fig.text(.02, .035, "Time in BRINE 0", color=DIM); fig.savefig(O + "library.png", dpi=100)
def values():   # the first 21 s of BRINE 0 as rows of 12 values, one value a byte
    L, Q = sound(WAV, 0, 21.2, 40000); x = L - .594 * Q; ku = lambda v: ((v - v.mean()) ** 4).mean() / v.var() ** 2; p = min(range(8), key=lambda p: ku(x[4000 + p::8])); v = x[p::8]; best = None
    for o in range(12):
        r = v[o:][:8700 * 12].reshape(-1, 12); s = r[:, [3, 7]].std(0).sum()
        if best is None or s < best[0]: best = (s, r)
    return best[1]
def fig_table():
    r = values(); cc = lambda a, b: np.corrcoef(a, b)[0, 1]; n = len(r); c = [cc(r[:n - k, 4], r[k:, 0]) for k in range(13)]; rng = np.random.default_rng(0); q = r[rng.permutation(n)]; m = lambda y: cc(y[:-1, 4], y[1:, 0]); print("spread of the 12 columns, as a share of the whole:", " ".join("%.2f" % (r[:, j].std() / r.std()) for j in range(12))); print(f"low byte of a row's end with low byte of a later row's begin, 0 to 12 rows on:", " ".join("%.2f" % v for v in c), f"| rows shuffled {m(q):.2f}")
    fig = plt.figure(figsize=(10, 9.4)); fig.text(.02, .955, "Bytes 1 to 12 of each entry"); a = fig.add_axes([.12, .1, .36, .78]); a.imshow(r[::40], aspect="auto", cmap="gray", interpolation="nearest", vmin=np.percentile(r, 3), vmax=np.percentile(r, 97), extent=[.5, 12.5, 20.88, 0]); a.set_xticks([4, 8, 12]); a.set_yticks([0, 10, 20]); a.set_yticklabels(["0:00", "0:10", "0:20"]); [a.axvline(v, color=BG, lw=6) for v in (4.5, 8.5)]
    fig.text(.55, .955, "End against a later begin"); a = fig.add_axes([.6, .1, .38, .78]); a.bar(range(1, 9), c[1:9], color=[ORANGE] + [BLUE] * 7, width=.7); a.set_ylim(-.1, 1); a.set_yticks([0, .5, 1]); a.set_xticks([1, 4, 8]); a.axhline(0, color=DIM, lw=1.5); [a.spines[s].set_visible(False) for s in ("top", "right")]; a.text(1.6, c[1] - .03, "next entry\n%.2f" % c[1], va="center"); fig.text(.12, .015, "BRINE 0, start", color=DIM); fig.text(.6, .015, "Entries further on", color=DIM); fig.savefig(O + "table.png", dpi=100)
def fig_edge():
    from rules import H; N = {"libsoxr best (Audacity export; SoX -v)": (ORANGE, "-", 5), "libsamplerate best": (INK, "--", 3), "swresample default (FFmpeg)": (DIM, "-", 3)}; f = np.arange(2200, 2701.); fig = plt.figure(figsize=(10, 9)); a = fig.add_axes([.12, .15, .85, .57])
    for k, (c, s, lw) in N.items(): a.plot(f, np.maximum(20 * np.log10(np.abs(H(k, f / 2500)) + 1e-9), -60), color=c, ls=s, lw=lw)
    R = []
    for n in (1, 2, 4, 5, 6, 7, 10, 11, 12, 13, 15): F, p = welch(sound(W(n), 0, 180)[0], 44100, nperseg=8192); d = 10 * np.log10(p + 1e-20); k = (F > 1900) & (F < 2250); r = d - np.polyval(np.polyfit(F[k], d[k], 1), F); R.append(r)
    R = np.array(R); k = (F > 2200) & (F < 2700); a.plot(np.tile(F[k], (len(R), 1)).T, R[:, k].T, "o", color=BLUE, ms=6); [print("%.0f Hz: %.1f to %.1f dB" % (F[j], R[:, j].min(), R[:, j].max())) for j in np.flatnonzero((F > 2300) & (F < 2500))]
    a.set_xlim(2200, 2700); a.set_ylim(-40, 4); a.set_yticks([0, -20, -40]); a.set_yticklabels(["0", "−20", "−40"]); a.set_xticks([2200, 2400, 2600]); a.set_xticklabels(["2,200", "2,400", "2,600 Hz"]); a.set_ylabel("Loudness, dB", color=DIM); [a.spines[s].set_visible(False) for s in ("top", "right")]
    for y, c, t in ((.945, BLUE, "Dots: eleven BRINE videos"), (.89, ORANGE, "libsoxr, best quality"), (.835, INK, "Dashed: libsamplerate, best quality"), (.78, DIM, "FFmpeg's own method")): fig.text(.12, y, t, color=c)
    fig.savefig(O + "edge.png", dpi=100)
def fig_copies():
    fig = plt.figure(figsize=(10, 11.4))
    for k, (f, t) in enumerate(((W(2), "WebM copy, hiss subtracted"), (M % 2, "MP4 copy, hiss subtracted"))):
        L, Q = sound(f, 20, 20); g = (L @ Q) / (L @ L); L, Q = sound(f, 101, 12); d = Q - g * L; F, u, z = stft(d, 44100, nperseg=2048, noverlap=1536); s = F < 2000; a = fig.add_axes([.12, .555 - .49 * k, .86, .37]); a.imshow(20 * np.log10(np.abs(z[s]) + 1e-9), origin="lower", aspect="auto", extent=[101, 113, 0, F[s][-1]], cmap="Blues_r", vmin=-100, vmax=-40); fig.text(.12, .945 - .49 * k, t); a.set_yticks([0, 1000, 1950]); a.set_yticklabels(["0", "1,000", "2,000"]); a.set_xticks([102, 105, 108, 111]); a.set_xticklabels(["1:42", "1:45", "1:48", "1:51"]); fig.text(.02, .945 - .49 * k, "Hz", color=DIM)
    fig.savefig(O + "copies.png", dpi=100)
def fig_sounds():
    rms = lambda y: np.sqrt((y ** 2).mean()); fade = lambda y: y * np.clip(np.minimum(np.arange(len(y)), np.arange(len(y))[::-1]) / 2205, 0, 1)
    def out(y, n): subprocess.run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-f", "f32le", "-ar", "44100", "-ac", "1", "-i", "pipe:0", "-map_metadata", "-1", "-b:a", "128k", O + n] if 0 else ["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", "44100", "-ac", "1", "-i", "-", "-map_metadata", "-1", "-b:a", "128k", O + n], input=y.astype("<f4").tobytes(), check=True); print(n, "%.1f s, rms %.1f dB, peak %.1f dB" % (len(y) / 44100, 20 * np.log10(rms(y)), 20 * np.log10(np.abs(y).max())))
    L, Q = sound(WAV, 76, 3); out(fade(L * 10 ** (-36 / 20) / rms(L)), "hiss-licence.mp3")
    L, Q = sound(WAV, 134.4, 3.1); d = Q - L / 1.6817; h = rms(L[:8000] / 1.6817); q = 10 ** (-36 / 20) / h; out(np.r_[fade(Q * q), np.zeros(26460), fade(d * 10 ** (-24 / 20) / rms(d))], "posted-then-freed.mp3"); print("   first part: right side, hiss at -36 dB; second part: freed, raised by %.0f dB against the first" % (20 * np.log10(10 ** (-24 / 20) / rms(d) / q)))
for n in sys.argv[1:] or ["bytes", "library", "table", "edge", "copies", "sounds"]: print("==", n); globals()["fig_" + n]()
