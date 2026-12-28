"""The drawings and short sounds on the wiki page "Files played as sound". Everything is drawn from the videos' own sound and from the genuine fire file.
Run from the project folder: nice python3 -B analysis/season-15-page/draw.py   (after fire_check.py, which writes unrelated.txt)"""
import sys, pickle, json, glob, subprocess, numpy as np
sys.path.insert(0, "analysis/diagrams-sound"); from look import *
O = "analysis/season-15-page/"; N = pickle.load(open("analysis/season15/inputs/noise.pkl", "rb")); get = lambda k: next(v for m, v in N.items() if m.startswith(k))["a"].astype(float)
F = np.fromfile("analysis/season15/ue4/genuine/Blueprint_Effect_Fire.uasset", "u1")
raw = get("0ab8597b"); x = raw[:42000] * 128; X = np.fft.rfft(x, axis=0); X[np.fft.rfftfreq(len(x), 1 / 44100) >= 2500] = 0; x = np.fft.irfft(X, len(x), axis=0); K = 24
t = np.arange(1606, 38130, 8.82); i = np.floor(t).astype(int); y = 0
for j in range(-K, K + 1): u = t - (i + j); y = y + (np.sinc(u) * np.cos(np.pi * u / (2 * K + 2)) ** 2)[:, None] * x[i + j]
y = y.reshape(-1); n = min(len(y), len(F) - 48); y, z = y[:n], F[48:48 + n].astype(float); g = np.polyfit(y, z, 1); H = (y * g[0] + g[1]).clip(0, 255)      # the noise as numbers 0 to 255; H[0] is byte 48 of the file

# 1. from the sound to the file
w = b"Blueprint_Effect_Fire"; at = F.tobytes().index(w, 500); a = at - 48; L = len(w); fig = plt.figure(figsize=(10, 11.6))
ax = bare(fig.add_axes([.02, .8, .96, .13])); s = raw[1000:39500].mean(1); wave(ax, s, 0, len(s), INK); ax.set_xlim(0, len(s)); ax.set_ylim(-1.05, 1.05); c = t[a // 2] - 1000; ax.axvspan(c - 60, c + 160, color=ORANGE, alpha=.9, lw=0)
fig.text(.02, .95, "The whole noise, 0.8 seconds"); fig.text(.02, .755, "The orange part, 2 thousandths of a second", color=ORANGE)
ax = fig.add_axes([.02, .5, .96, .235]); [v.set_visible(False) for v in ax.spines.values()]; ax.set_xticks([]); ax.set_yticks([]); tt = np.arange(int(t[a // 2]) - 14, int(t[(a + L) // 2]) + 16)
for ch, col, nm in ((0, BLUE, "left"), (1, INK, "right")):
    fine = np.linspace(tt[0], tt[-1], 1500); ax.plot((fine - 1606) / 8.82 * 2 - a, np.interp(fine, tt, x[tt, ch]) * g[0] + g[1], color=col, lw=2.5); q = [k for k in range(L) if (a + k) % 2 == ch]; ax.plot([k // 1 - ((a + k) % 2) for k in q], H[[a + k for k in q]], "o", color=col, ms=11)
ax.set_xlim(-1.7, L + .3); ax.set_ylim(-5, 150); fig.text(.02, .468, "Left ear", color=BLUE); fig.text(.2, .468, "Right ear. A dot is one number"); ax = bare(fig.add_axes([.02, .01, .96, .44])); ax.set_xlim(-.6, L - .4); ax.set_ylim(-1.2, 10.3)
ax.text(-.5, 9.5, "The dots in turn, and the file's numbers", va="center")
for k in range(L):
    ax.plot([k, k], [2.6, 2.6 + H[a + k] / 255 * 11], color=BLUE if (a + k) % 2 == 0 else INK, lw=11, solid_capstyle="butt"); ax.plot([k - .46, k + .46], [2.6 + z[a + k] / 255 * 11] * 2, color=ORANGE, lw=5)
    ax.text(k, 1.4, chr(w[k]), ha="center", va="center", fontsize=27, color=ORANGE)
ax.text(-.5, -.3, "Bars: the noise. Orange: the file, and its letters", va="center", color=ORANGE); fig.savefig(O + "fire.png", dpi=100); plt.close()
print("fire: file bytes", at, "to", at + L - 1, "| noise", H[a:a + L].round().astype(int).tolist(), "| file", list(w), "| noise as letters", "".join(chr(int(round(v))) if 32 <= v < 126.5 else "." for v in H[a:a + L]))

# 2. scores
r = np.loadtxt(O + "unrelated.txt"); fig = plt.figure(figsize=(10, 4.9)); ax = fig.add_axes([.03, .2, .94, .62]); [ax.spines[v].set_visible(False) for v in ("top", "left", "right")]; ax.set_yticks([]); ax.set_xlim(-.32, 1.04); rng = np.random.default_rng(1)
ax.scatter(r, rng.uniform(.08, .5, len(r)), s=9, color=DIM, lw=0, alpha=.7); fire = [.230, .226, .216, .2]; ax.set_ylim(0, 1); ax.plot([.99], [.3], "o", ms=24, color=ORANGE); ax.text(1.02, .56, "the fire effect", ha="right", color=ORANGE); ax.text(-.3, .72, f"{len(r):,} other Unreal files".replace(",", ","), color=DIM); ax.set_xticks([0, .5, 1]); ax.set_xticklabels(["0, unrelated", "0.5", "1, identical"]); [l.set_ha(h) for l, h in zip(ax.get_xticklabels(), ("center", "center", "right"))]
fig.text(.03, .91, "How alike each file is to the noise"); fig.savefig(O + "scores.png", dpi=100); plt.close(); print("scores: unrelated", len(r), "highest", r.max())

# 3. tables: rows of 28 and 68
B = np.clip(get("8f9439bb")[1600:].reshape(-1) * 128 + 128, 0, 255); im = {"f28": F[2293:2293 + 28 * 28], "f68": F[3077:3077 + 68 * 21], "n28": B[8217 + 28 * 10:], "n68": B[20000 + 13:]}
def rows(v, w, n): return v[:w * n].reshape(n, w)
fig = plt.figure(figsize=(10, 10.6))
for q, (v, w, n, tx, pos) in enumerate(((im["f28"], 28, 28, "28 to a row", (.02, .52, .3, .37)), (im["f68"], 68, 21, "68 to a row", (.36, .52, .62, .37)), (im["n28"], 28, 28, "28 to a row", (.02, .015, .3, .37)), (im["n68"], 68, 21, "68 to a row", (.36, .015, .62, .37)))):
    ax = bare(fig.add_axes(pos)); ax.imshow(rows(v, w, n), cmap="gray", vmin=0, vmax=255, aspect="auto", interpolation="nearest"); ax.text(0, 1.02, tx, transform=ax.transAxes, color=DIM, va="bottom", fontsize=22)
fig.text(.02, .955, "The genuine fire file"); fig.text(.02, .448, "The noise in 809259", color=ORANGE); fig.savefig(O + "tables.png", dpi=100); plt.close()

# 4. JPEG header, expected and heard
sys.path.insert(0, "analysis/season15/ue4"); av = sys.argv; sys.argv = ["x", "analysis/season15/inputs/noise.pkl"]; import clips as C; sys.argv = av; fb = np.load("analysis/season15/ue4/firbase.npy")
def seg(tc, cid, ss, se, al): return [255, 0xC4, 0, 20, tc, 1] + [0] * 15 + [0] + [255, 0xDA, 0, 8, 1, cid, tc & 15, ss, se, al]
T = []
for q in ((0x10, 1, 1, 5, 2), (0x11, 3, 1, 63, 1), (0x11, 2, 1, 63, 1), (0x10, 1, 6, 63, 2), (0x10, 1, 1, 63, 0x21)): T += seg(*q) + [127, 127]
T += [255, 0xDA, 0, 12, 3, 1, 0, 2, 0, 3, 0, 0, 0, 0x10]; v = get("caf5ccfe")[1600:, 0][:12600]; h = np.convolve(C.TAB["u8"][T] - C.TAB["u8"][0], fb, "same"); h = h - h.mean(); m = len(h); W = np.lib.stride_tricks.sliding_window_view(v, m); W = W - W.mean(1, keepdims=True); c = (W @ h) / np.sqrt((W ** 2).sum(1) * (h @ h) + 1e-9); b = int(c.argmax())
fig = plt.figure(figsize=(10, 9.2)); f2 = np.polyfit(h, v[b:b + m], 1)
for q, (d, col, tx) in enumerate(((h * f2[0] + f2[1], ORANGE, "What the JPEG rules predict"), (v[b:b + m], INK, "The noise in 192733"))):
    ax = bare(fig.add_axes([.02, .72 - q * .265, .96, .19])); ax.plot(d, color=col, lw=2.2); ax.set_xlim(0, m); ax.set_ylim(-1.15, 1.15); fig.text(.02, .93 - q * .265, tx, color=col)
ax = fig.add_axes([.02, .09, .96, .24]); ax.plot(c, color=INK, lw=.8); ax.plot([b], [c[b]], "o", color=ORANGE, ms=14); ax.set_xlim(0, len(c)); ax.set_ylim(-.55, 1); [ax.spines[s].set_visible(False) for s in ("top", "left", "right")]; ax.set_yticks([]); ax.set_xticks([]); fig.text(.02, .375, "How well they fit, at each place in the noise"); ax.text(b + 250, .72, f"{c[b]:.2f}", color=ORANGE); fig.text(.02, .02, "start"); fig.text(.98, .02, "end", ha="right"); fig.savefig(O + "jpeg-header.png", dpi=100); plt.close(); print("jpeg: best fit %.3f at %d, next outside 200 places %.3f" % (c[b], b, np.r_[c[:b - 200], c[b + 200:]].max()))

# 5. phone sound: repeated blocks, and the same file as another noise
G = json.load(open("analysis/season15/files/gsm_frames.json"))["f47ccf3f"]; A = np.array(G["accepted_frames"]); p = get("f47ccf3f")[1152:, 0]; vid = glob.glob("archive-org/first-channel-clips/original/*318834-*")[0]
o = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", vid, "-f", "f32le", "-"], stdout=subprocess.PIPE).stdout, "<f4").astype(float)[1152:]
k0 = next(k for k in A if k > 600 and ((A > k) & (A < k + 9)).sum() == 1 and (A == k + 4).any()) - 2; fig = plt.figure(figsize=(10, 9.4)); ax = bare(fig.add_axes([.02, .7, .96, .2])); st = p[k0 * 160:(k0 + 9) * 160]; col = DIM
for q in range(9): new = (A == k0 + q).any(); col = BLUE if new and col != BLUE else (INK if new else col); ax.plot(np.arange(161) + q * 160, p[(k0 + q) * 160:(k0 + q) * 160 + 161], color=col, lw=2.2); ax.axvline(q * 160, color=FAINT, lw=2) if q else 0
ax.set_xlim(0, 1440); fig.text(.02, .935, "621998: nine blocks. A new color is a new sound"); ax = fig.add_axes([.02, .1, .96, .46]); fr = np.arange(14, G["frames"]); lv = o[fr * 33]; on = np.isin(fr, A); ax.scatter(fr[~on], lv[~on], s=9, color=DIM, lw=0); ax.scatter(fr[on], lv[on], s=60, color=ORANGE, lw=0); ax.axhline(lv[~on].mean(), color=DIM, lw=2); ax.axhline(lv[on].mean(), color=ORANGE, lw=3); ax.set_xticks([]); ax.set_yticks([]); [s.set_visible(False) for s in ax.spines.values()]; ax.set_xlim(0, G["frames"]); ax.set_ylim(-.95, .95)
fig.text(.02, .625, "318834: its level at the start of each block"); fig.text(.02, .585, "Orange: where 621998 makes a new sound", color=ORANGE, va="center"); fig.text(.02, .035, "first block"); fig.text(.98, .035, "last block", ha="right"); fig.savefig(O + "phone.png", dpi=100); plt.close(); print("phone: blocks from", k0, "| levels", lv[on].mean().round(3), lv[~on].mean().round(3))

# sounds, all at the same reduced loudness
def save(name, a): a = np.atleast_2d(a.T).T; a = np.repeat(a, 2, 1) if a.shape[1] == 1 else a; subprocess.run(["ffmpeg", "-y", "-nostdin", "-v", "error", "-f", "f32le", "-ar", "44100", "-ac", "2", "-i", "-", "-map_metadata", "-1", "-b:a", "192k", O + name + ".mp3"], input=(a * .4).astype("<f4").tobytes(), check=True); print(name, round(len(a) / 44100, 1), "s")
b8 = (F[48:].astype(float) - 128) / 128; b8 = b8[:len(b8) // 2 * 2].reshape(-1, 2); up = int(len(b8) * 8.82); mine = np.zeros((up, 2)); fr = np.fft.rfft(b8, axis=0); full = np.zeros((up // 2 + 1, 2), complex); full[:len(fr)] = fr; mine = np.fft.irfft(full, up, axis=0) * 8.82; gap = np.zeros((26460, 2))
save("fire-noise-then-file", np.concatenate([gap[:8820], raw[1600:38200], gap, mine, gap])); save("phone-621998", get("f47ccf3f")[1600:1600 + 44100 * 8]); save("jpeg-970558", np.concatenate([gap[:8820], get("b99377a0")[1500:14200].repeat(2, 1), gap])); save("unreal-809259", get("8f9439bb")[1600:1600 + 44100 * 6])
