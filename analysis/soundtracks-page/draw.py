"""Pictures and sounds for the wiki page "The soundtracks": one real example of each kind. Run from the project folder:
  OMP_NUM_THREADS=1 nice python3 -B analysis/soundtracks-page/draw.py [NAME ...]
Each example gives NAME.png and NAME.mp3 beside this file, made from the same seconds of the same file. The sounds are cut out and turned up or down by one factor, printed here; nothing else is done to them.
In the spectrograms brightness covers the 60 dB below the loudest 0.2% of the picture."""
import glob, subprocess, sys; sys.path.insert(0, "analysis/diagrams-sound")
from look import *
from matplotlib.colors import LinearSegmentedColormap
R = 44100; OUT = "analysis/soundtracks-page/"; CM = LinearSegmentedColormap.from_list("b", [BG, "#1757ac", "#338ced", "#9dc8f7", "#ffffff"]); plt.rcParams.update({"font.size": 25, "font.family": ["Noto Sans", "Noto Sans Symbols", "DejaVu Sans"], "axes.labelcolor": INK})
A = "archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/"; O = "one-offs/second-channel/"; Y = "archive-org/unfavorablesemicircle_201912/youtube2/"; C1 = "archive-org/first-channel-clips/original/"
g = lambda p: sorted(glob.glob(p))[0]
clock = lambda t: f"{int(t // 3600)}:{int(t % 3600 // 60):02}:{t % 60:02.0f}" if t >= 3600 else f"{int(t // 60)}:{t % 60:02.0f}"
# name: file, first second, seconds, channel (0 left, 1 right), highest pitch drawn, title, level of the loudest moment in the MP3
E = {"voice": (C1 + "*535348-*", 0, 4, 0, 8000, "One spoken character: \u2650535348, \u201c7\u201d", .5),
     "static": (A + "Twitter/CAB series/\u2650CAB 0 - *", 0, 4.8, 0, 12000, "Bursts of static: CAB 0", .25),
     "music": (O + "RETIO*", 60, 10, 0, 5000, "Music: RETIO", .5),
     "text": (Y + "*FEND 12-*", 280, 10, 0, 0, "Text: FEND 12", 1),
     "file": (C1 + "*917263-*", 0, .84, 0, 10000, "A computer file: \u2650917263, left channel", .25),
     "handshake": (O + "ZUFCHO*", 2.76, 1.06, 1, 2500, "The handshake: ZUFCHO, right channel", .35),
     "speech": (O + "CREM*", 24, 10, 0, 5000, "Other speech: CREM", .5),
     "samples": ("stabilitory-newing-BELT/*BELT 2[-. ]*", 322, 10, 0, 8000, "Replayed samples: \u2295BELT 2, left channel", .3),
     "recording": (A + "Twitter/\u2650574016*", 0, 10, 0, 5000, "The DEPTH recording: 574016", .4),
     "noise": (Y + "*LOCUS 12-*", 14000, 10, 0, 1000, "Unidentified noise: LOCUS 12", .5),
     "knocks": (C1 + "*66735-*", 0, 4, 0, 8000, "Knocks: \u265066735", .5),
     "end": (O + "*RAPID*", 42, 20, 0, 5000, "Where the sound of RAPID ends", .3)}
def snd(f, t0, d):
    "the channels as they are saved. look.sound() would lower a one-channel file by 3 dB"
    n = int(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries", "stream=channels", "-of", "csv=p=0", f], capture_output=True, text=True).stdout); r = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", str(t0), "-i", f, "-t", str(d), "-map", "0:a:0", "-ar", str(R), "-f", "f32le", "-"], stdout=subprocess.PIPE).stdout
    return np.frombuffer(r, np.float32).reshape(-1, n).T.astype(float)
def ticks(top): return list(range(0, top + 1, 200 if top <= 1000 else 500 if top <= 2500 else 1000 if top <= 5000 else 2000 if top <= 8000 else 4000))
for n in sys.argv[1:] or E:
    f, t0, d, c, top, title, peak = E[n]; f = g(f); x = snd(f, t0, d)[c]; T = np.arange(len(x)) / R; print(n, f.split("/")[-1], f"from {clock(t0)}, {d} s", f"highest value {abs(x).max():.3f}", end=" ")
    if n == "text":
        fig, a = plt.subplots(figsize=(10, 5), layout="constrained"); a.plot(T, x * 128 + 128, color=INK, lw=1.2)
        for v, col in ((128, ORANGE), (32, BLUE)): a.axhline(v, color=col, lw=1.5, ls=(0, (5, 4)))
        a.set_ylim(0, 262); a.set_yticks([0, 32, 128, 192, 255], ["0", "32, a space", "128, middle", "192", "255"]); a.get_yticklabels()[1].set_color(BLUE); a.get_yticklabels()[2].set_color(ORANGE)
    else:
        w = 1024 if d < 1.5 else 2048; h = max(32, int(len(x) / 1400)); q = np.pad(x, w // 2); G = np.array([np.abs(np.fft.rfft(q[i:i + w] * np.hanning(w), 8192 if d < 1.5 else 4096)) for i in range(0, len(x), h)]).T; F = np.arange(G.shape[0]) * R / (2 * G.shape[0] - 2); k = F <= top * 1.01; D = 20 * np.log10(G[k] + 1e-7); hi = np.percentile(D, 99.8)
        fig, a = plt.subplots(figsize=(10, 5), layout="constrained"); a.pcolormesh(np.arange(G.shape[1]) * h / R, F[k], D, cmap=CM, vmin=hi - 60, vmax=hi, shading="nearest", rasterized=True); a.set_ylim(0, top); a.set_yticks(ticks(top), [f"{v:,} Hz" for v in ticks(top)])
        if n == "voice": [a.axhline(v, color=ORANGE, lw=1.5, ls=(0, (5, 4))) for v in (1700, 4800)]
        if n == "handshake": a.set_yticks([492, 1000, 1500, 2000, 2500], ["492 Hz", "1,000 Hz", "1,500 Hz", "2,000 Hz", "2,500 Hz"])
        if n == "file": a.axhline(2500, color=ORANGE, lw=1.5, ls=(0, (5, 4))); a.set_yticks([0, 2500, 5000, 7500, 10000], ["0 Hz", "2,500 Hz", "5,000 Hz", "7,500 Hz", "10,000 Hz"])
    a.set_xlim(0, d); s = .2 if d < 1.5 else 1 if d < 6 else 2 if d < 15 else 5; m = np.arange(0, d + .001, s); a.set_xticks(m, [clock(t0 + v) if t0 and d > 1.5 else f"{v:g} s" for v in m]); a.tick_params(length=0); a.tick_params(axis="x", pad=12); a.set_title(title, loc="left", fontsize=26); [z.set_visible(False) for z in a.spines.values()]
    fig.savefig(OUT + n + ".png", dpi=100); plt.close()
    k = peak / abs(x).max(); print(f"multiplied by {k:.2f} for the MP3")
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "f32le", "-ar", str(R), "-ac", "1", "-i", "-", "-map_metadata", "-1", "-b:a", "112k", OUT + n + ".mp3"], input=(x * k).astype(np.float32).tobytes(), check=True)
