"""Figures for ten pages of the wiki: PER, QUOT, OR, RETIO, LOVE, LIMIT, the handshake, season 15's files, LOCK's left channel.
Each is measured again from the saved files, with code that shares nothing with the earlier scripts. From the project folder:
  OMP_NUM_THREADS=1 nice python3 -B analysis/sound-pages/facts.py > analysis/sound-pages/facts.txt
Files are read only. About two minutes. frames() and sound() are also used by draw.py."""
import glob, json, pickle, subprocess, numpy as np
A = "archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/"; O1, O2 = "one-offs/first-channel/", "one-offs/second-channel/"
def one(p):
    g = sorted(glob.glob(p)); assert g, p; return g[0]
def run(*a): return subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", *a], stdout=subprocess.PIPE).stdout
def frames(p, w, h, n=None): return np.frombuffer(run("-i", p, "-map", "0:v:0", "-fps_mode", "passthrough", *(["-frames:v", str(n)] if n else []), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"), np.uint8).reshape(-1, h, w, 3)
def sound(p, t=0, d=None, rate=44100, ch=1):
    return np.frombuffer(run("-ss", str(t), *(["-t", str(d)] if d else []), "-i", p, "-map", "0:a:0", "-ac", str(ch), "-ar", str(rate), "-f", "f32le", "-"), "<f4").reshape(-1, ch).astype(float)
def repeat(a, rate, lo, hi):   # best likeness of a sound with itself, lo to hi seconds later
    a = a - a.mean(); n = len(a); f = np.fft.rfft(a, 2 * n); c = np.fft.irfft(abs(f) ** 2)[:n]; e = np.r_[0, np.cumsum(a * a)]
    k = np.arange(int(lo * rate), int(hi * rate)); v = c[k] / np.sqrt((e[n - k]) * (e[n] - e[k])); i = v.argmax(); return round(k[i] / rate, 4), round(v[i], 3)
def slide(x, p):               # likeness of p with every place in x
    n = 1 << int(np.ceil(np.log2(len(x) + len(p)))); q = np.fft.irfft(np.fft.rfft(x, n) * np.conj(np.fft.rfft(p, n)), n)[:len(x) - len(p) + 1]; e = np.r_[0, np.cumsum(x * x)]; e = e[len(p):] - e[:-len(p)]
    return q / np.sqrt((e + e.max() * 1e-3) * (p @ p))
def shares(a, rate, edges):
    s = abs(np.fft.rfft((a - a.mean()) * np.hanning(len(a)))) ** 2; f = np.fft.rfftfreq(len(a), 1 / rate); return {f"{lo}-{hi} Hz": round(100 * s[(f >= lo) & (f < hi)].sum() / s.sum(), 2) for lo, hi in zip(edges, edges[1:])}
def band(x, lo, hi, R):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / R); X[(f < lo) | (f > hi)] = 0; return np.fft.irfft(X, len(x))
if __name__ == "__main__":
    print("== PER"); f = one(O1 + "*PER*"); p = frames(f, 16, 16); q = p.astype(float); print("frames", len(p), "at 30 a second")
    r = {k: np.abs(q[:-k] - q[k:]).mean() for k in range(3, 230)}; print("average difference of a pixel (0 to 255) from the frame k later: lowest", sorted(((round(v, 2), k) for k, v in r.items()))[:5], "middle", round(float(np.median(list(r.values()))), 1))
    j = np.abs(np.diff(q, axis=0)).mean((1, 2, 3)); print("jumps back to white, frame numbers counted from 0", (np.flatnonzero(j > 40) + 1).tolist(), "| other steps, highest", round(j[j <= 40].max(), 1))
    c = q[:46]; print("pixels under 250 in each frame of the first pass, of 256:", (c.mean(3) < 250).sum((1, 2)).tolist()); print("colours: darkest", c.reshape(-1, 3).min(0), "average", c.reshape(-1, 3).mean(0).round())
    g = q.mean(3); M = sorted(((round(float(np.corrcoef(g[:-1].ravel(), np.roll(g[1:], (-y, -x), (1, 2)).ravel())[0, 1]), 3), (y, x)) for y in range(-4, 5) for x in range(-8, 9)), reverse=True); print("next frame moved down, right: likeness, best three", M[:3])
    a = sound(f)[:, 0]; print("sound s", round(len(a) / 44100, 2), "| repeats best at", repeat(a, 44100, .2, 1.6), repeat(a, 44100, 1.6, 3), "at the picture's 46 frames", repeat(a, 44100, 1.52, 1.55), "|", shares(a, 44100, (0, 100, 300, 1000, 2000, 22050)))
    print("== QUOT"); f = one(O1 + "*QUOT*"); q = frames(f, 50, 50).astype(float); m = q.mean((1, 2, 3)); g = m[:121].reshape(11, 11); print("frames", len(q), "at 12 a second | brightness", round(m.min(), 1), "to", round(m.max(), 1), "| average colour", q.mean((0, 1, 2)).round())
    edge = np.ones((11, 11), bool); edge[2:9, 2:9] = 0; mid = np.zeros((11, 11), bool); mid[4:7, 4:7] = 1; print("mean brightness: outer two rings", round(g[edge].mean(), 1), "| middle 3 x 3", round(g[mid].mean(), 1))
    def rows(v, w): n = len(v) // w * w; t = v[:n].reshape(-1, w); return np.corrcoef(t[:-1].ravel(), t[1:].ravel())[0, 1]
    w = sorted(((round(rows(m, k), 3), k) for k in range(4, 41)), reverse=True); rng = np.random.default_rng(1); print("likeness of a row with the next, best widths 4 to 40", w[:5], "| highest at 11 in 2,000 shuffles", round(max(rows(rng.permutation(m), 11) for _ in range(2000)), 3))
    white = ((q.min(3) > 120).sum((1, 2))); print("near-white pixels in a frame: middle", np.median(white), "highest", white.max())
    a = sound(f, rate=48000)[:, 0]; print("sound s", round(len(a) / 48000, 2), "mean %.5f" % a.mean(), "|", shares(a, 48000, (0, 20, 40, 45, 48, 50, 52, 60, 100, 24000)), "| repeats best at", repeat(a, 48000, .1, 1), repeat(a, 48000, 1, 5))
    print("== OR"); first = None
    for n in ("101", "1601", "10001"):
        f = one(A + f"First Youtube/OR series/OR_{n}-*"); v = frames(f, 16, 16, 1500).astype(int); first = v if first is None else first
        print("OR_" + n, "| first 60 s: greatest change of a value from frame 40", np.abs(v[1:] - v[40]).max(), "| greatest difference from OR_101 at the same moment", np.abs(v - first).max(), "| highest sound value in the first 60 s", np.abs(sound(f, 0, 60, ch=2)).max())
    print("== RETIO"); f = one(O2 + "RETIO*"); q = frames(f, 16, 16).astype(float); j = np.abs(np.diff(q, axis=0)).mean((1, 2, 3)); print("frames", len(q), "| steps over 25 levels", (j > 25).sum(), "smallest of them", round(j[j > 25].min(), 1), "highest of the others", round(j[j <= 25].max(), 1)); print("frames darkest, s", round(float(q.mean((1, 2, 3)).argmin()) / 30, 1), round(q.mean((1, 2, 3)).min(), 2))
    k = np.flatnonzero(j > 25); print("time between changes, s: shortest", round(np.diff(k).min() / 30, 2), "middle", round(np.median(np.diff(k)) / 30, 2), "longest", round(np.diff(k).max() / 30, 2))
    print("== LOVE"); f = one(O2 + "LOVE*"); q = frames(f, 32, 32).astype(float); j = np.abs(np.diff(q, axis=0)).mean((1, 2, 3)); flat = np.flatnonzero(q.std((1, 2, 3)) < 3); print("frames", len(q), "=", round(len(q) / 30, 2), "s | one plain grey", flat.tolist(), "| steps over 25 levels", (j > 25).sum(), "| share of pixels over 200:", round((q > 200).mean(), 2), "under 55:", round((q < 55).mean(), 2), "| largest difference of red, green and blue", (q.max(3) - q.min(3)).max())
    a = sound(f)[:, 0]; print("sound s", round(len(a) / 44100, 2)); n = 441; lv = np.array([np.ptp(a[i:i + n]) for i in range(0, len(a) - n, n)]); z = lv < .01; s = np.flatnonzero(np.diff(np.r_[0, z, 0])); print("silent stretches of 10 ms or more: start s, length ms", [(round(b * .01, 2), int((e - b) * 10)) for b, e in zip(s[::2], s[1::2])])
    h, e = np.histogram(a, 200, (-1.2, 1.2)); t = (e[1:] + e[:-1]) / 2; print("most common values", t[t > 0][h[t > 0].argmax()].round(2), t[t < 0][h[t < 0].argmax()].round(2), "|", shares(a, 44100, (0, 1000, 5000, 10000, 15000, 16000, 17000, 22050)))
    print("== LIMIT"); f = one(O2 + "LIMIT*.webm"); q = frames(f, 32, 32).astype(float); print("frames", len(q), "| greatest change between two", np.abs(np.diff(q, axis=0)).max(), "| pixels over 40 in the first", int((q[0].max(2) > 40).sum()), "their rows and columns", [int(x) for x in np.r_[np.ptp(np.argwhere(q[0].max(2) > 40), axis=0) + 1]], "| average of them, red green blue", q[0][q[0].max(2) > 40].mean(0).round().tolist())
    a = np.abs(sound(f, rate=8000, ch=2)); n = 400; lv = 20 * np.log10(np.sqrt((a[:len(a) // n * n].reshape(-1, n, 2) ** 2).mean(1)) + 1e-9); on = lv.max(1) > -70; b = np.flatnonzero(np.diff(np.r_[0, on, 0])); b = b.reshape(-1, 2); J = [list(b[0])]
    for x, y in b[1:]:
        if x - J[-1][1] < 40: J[-1][1] = y
        else: J.append([x, y])
    print("sounds more than 2 s apart:", len(J), "| start s, length s, side"); print([(round(x / 20, 2), round((y - x) / 20, 2), "left" if lv[x:y, 0].mean() > lv[x:y, 1].mean() + 10 else "right" if lv[x:y, 1].mean() > lv[x:y, 0].mean() + 10 else "both") for x, y in J]); print("last six less first six, s", [round((J[-6 + i][0] - J[i][0]) / 20, 2) for i in range(6)], "| total s with sound", round(sum(y - x for x, y in J) / 20, 1), "| sound ends", round(len(a) / 8000, 1))
    print("== handshake"); R = 44100; Z = sound(one(O2 + "ZUFCHO*"), 2.71, 1.2, ch=2)[:, 1]; Z = band(Z, 60, 3500, R)[int(.1 * R):int(1.08 * R)]
    s = abs(np.fft.rfft(sound(one(O2 + "ZUFCHO*"), 3.2, .55, ch=2)[:, 1] * np.hanning(int(.55 * R)), 8 * R)) ** 2
    for t in (70, 114, 186, 302, 492): i = np.arange(int(t * 8 * .96), int(t * 8 * 1.04)); print("  tone near", t, "Hz: strongest at", round(i[s[i].argmax()] / 8, 1), end=";")
    print()
    for n, p, t, d, x, y in (("CAB 267", A + "Twitter/CAB series/*CAB 267 -*", 2.2, 1.6, 0, .97), ("MUL 32", A + "Twitter/MUL series/*MUL 32 -*", 2.2, 1.6, 0, .97), ("LONE start", O2 + "LONE*", 0, 1.6, 0, .98), ("574016", A + "Twitter/♐574016*", 0, 1.5, .28, .53), ("HARVEST start", O2 + "*HARVEST*", 0, 1.5, .41, .98), ("HARVEST 6:44:32", O2 + "*HARVEST*", 24272, 1.6, 0, .41), ("RAPID 0:51", O2 + "*RAPID*", 50.8, 1.6, .42, .98), ("DUAL 0 end", "archive-org/unfavorablesemicircle_201912/youtube2/*DUAL 0*", 3959.8, 1.6, .51, .98), ("RUN", A + "Third YouTube/*RUN*", 0, 1.6, 0, .98), ("DDR DONE", A + "Twitter/*DDR*", 0, 1.6, 0, .98), ("not a copy: BRINE 0", "brine/*BRINE 0*", 60, 20, 0, .98), ("not a copy: LOVE", O2 + "LOVE*", 40, 20, 0, .98)):
        c = slide(band(sound(one(p), t, d)[:, 0], 60, 3500, R), Z[int(x * R):int(y * R)]); print(f"  {n:22s} part {x} to {y} s: likeness {np.abs(c).max():.3f} at {t + np.abs(c).argmax() / R:.2f} s")
    print("== season 15"); N = {k[:8]: v for k, v in pickle.load(open("analysis/season15/inputs/noise.pkl", "rb")).items()}
    x = N["0ab8597b"]["a"].astype(float); b = np.fromfile("analysis/season15/ue4/genuine/Blueprint_Effect_Fire.uasset", "u1").astype(float); t = np.arange(1606, 38130, 8.82); y = np.stack([np.interp(t, np.arange(len(x)), band(x[:, c], 0, 2500, R)) for c in (0, 1)], 1).reshape(-1)
    n = min(len(y), len(b) - 48); L = {o: np.corrcoef(y[:n - 300], b[48 + o:48 + o + n - 300])[0, 1] for o in range(-48, 301)}; o = max(L, key=L.get); print("fire effect: file of", len(b), "bytes; likeness", round(L[0], 4), "from byte 48; best place", o, "; best at the wrong places", round(max(v for k, v in L.items() if k), 3))
    print("   the sound above 2,500 Hz holds", round(100 * (1 - (band(x[:42000, 0], 0, 2500, R)[:42000] ** 2).sum() / (x[:42000, 0] ** 2).sum()), 2), "% of its energy")
    G = json.load(open("analysis/season15/files/gsm_frames.json"))["f47ccf3f"]; hit = np.array(G["accepted_frames"]); C = "archive-org/first-channel-clips/original/*%d-*"; a = sound(one(C % 621998))[:, 0]; v = sound(one(C % 318834))[:, 0]; k = a[1152:]; k = k[:len(k) // 160 * 160].reshape(-1, 160); l = np.array([np.corrcoef(k[i], k[i + 1])[0, 1] if k[i].std() > .01 and k[i + 1].std() > .01 else np.nan for i in range(len(k) - 1)]); print("621998: blocks of 160", len(k), "| likeness of a block with the next: over 0.9 in", round(100 * np.nanmean(l > .9), 1), "% ; under 0.5 in", round(100 * np.nanmean(l < .5), 1), "%")
    y = v[1152:]; i = hit * 33; i = i[(i >= 448) & (i < len(y))]; rest = np.setdiff1d(np.arange(G["frames"]), hit) * 33; rest = rest[(rest >= 448) & (rest < len(y))]; print("318834 at the places where 621998 moves on:", len(i), "average", round(y[i].mean(), 3), "| elsewhere", len(rest), "average", round(y[rest].mean(), 3)); d = np.array([y[(i + o)[(i + o >= 0) & (i + o < len(y))]].mean() for o in range(-400, 401)]); print("   moved by up to 400 bytes: average", round(np.delete(d, 400).mean(), 3), "highest", round(np.delete(d, 400).max(), 3), "spread", round(np.delete(d, 400).std(), 3))
