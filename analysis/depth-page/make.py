"""make.py: the sounds and pictures for the page on DEPTH. Run from the project folder: nice PYTHON -B analysis/depth-page/make.py > analysis/depth-page/make.txt
The joined runs are those of analysis/depth-order (join.py), depth-elsewhere (join.py) and depth-order2 (join5.py): DEPTH's own cuts, laid every 101,529 samples, with the lost twentieth of a second taken from 574016 or BRINE."""
import sys, csv, glob, subprocess, numpy as np; sys.path[:0] = ["analysis/depth-bytes", "analysis/diagrams-sound"]
from lib import *; from ruler import place, bp; from look import plt, BG, INK, DIM, FAINT, BLUE, ORANGE, bare, wave; from scipy.signal import stft, istft; from scipy.ndimage import uniform_filter
E = P/"analysis"; O = P/"analysis/depth-page"; STEP = 101529; CUT = 99328; GAP = int(.6*R); GREEN, PINK, GOLD = "#4fd39b", "#e58ac8", "#e0c050"
S = lambda k: load(E/f"depth/sounds/{k:03d}.flac", ch=1)[0]
def save(n, x, rate="96k"):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(R), "-ac", "1", "-i", "-", "-b:a", rate, str(O/n)], input=np.clip(x, -1, 1).astype("<f4").tobytes(), check=True); print(n, f"{len(x)/R:.2f} s, highest value {np.abs(x).max():.2f}")
lift = lambda x, q=99.9: x*.7/np.percentile(np.abs(x), q)
# the five runs, each at the level its pieces have in DEPTH
F = [(RUNS[0][1:], "depth-order/DEPTH-ten-in-order.flac"), (RUNS[1], "depth-elsewhere/clips/18-82-30-97-13-68-joined.mp3"), (RUNS[2], "depth-elsewhere/clips/76-54-39-34-joined.mp3"), (RUNS[3], "depth-order2/56-64-38-60-50-joined.mp3"), (RUNS[4], "depth-elsewhere/clips/11-47-joined.mp3")]
runs = []; at = {}
for ks, f in F:
    x = load(E/f, ch=1)[0]; g = []
    for i, k in enumerate(ks):
        c = cut(k)[8820:-4410]; p, l = place(c, x); y = x[int(round(p)):int(round(p))+len(c)]; g.append((c@y)/(y@y)); at[k] = (len(runs), p/R, l)
    d = [at[b][1]-at[a][1] for a, b in zip(ks, ks[1:])]; print(ks, f"{len(x)/R:.2f} s | likeness of each piece to DEPTH's:", [round(at[k][2], 3) for k in ks], "| level", np.round(g, 3)); runs.append([ks, x*np.median(g)])
hs = int(.0928*R)                                                   # cut 36 starts here in 574016 (check.txt), so its run starts here
x = runs[0][1][hs:].copy(); q = int((.268+.01)*R); r = np.ones(len(x)); r[:q] = .33; r[q:q+441] = np.linspace(.33, 1, 441); full = [x] + [y for _, y in runs[1:]]; quiet = [x*r] + full[1:]
t0 = 0; J = []; print("start of each run in the joined clip:")
for (ks, _), y in zip(runs, quiet): print(f"  {t0/R:6.2f} s: {ks}"); J += [y, np.zeros(GAP)]; t0 += len(y)+GAP
J = np.concatenate(J[:-1]); save("27-pieces-joined.mp3", lift(J, 99.99))
def clean(v, lo=70):
    """each pitch less 1.8 times the level it has in the quietest third of the clip; everything under 70 Hz removed"""
    f, _, Z = stft(v, R, nperseg=2048, noverlap=1536); M = np.abs(Z); on = M.sum(0) > M.sum(0).max()*1e-4; n = np.percentile(M[:, on], 35, axis=1); G = np.clip(1-1.8*n[:, None]/(uniform_filter(M, (3, 5))+1e-9), .05, 1); G[f < lo] = 0; return istft(Z*G, R, nperseg=2048, noverlap=1536)[1][:len(v)]
save("27-pieces-joined-cleaned.mp3", lift(clean(J), 99.99))
z = S(37); h = int(2.0883*R); z[h:] *= .33; save("sound-37.mp3", lift(z, 99.99))
# single pieces, as DEPTH has them
rows = {int(r["sound"]): r for r in csv.DictReader(open(E/"depth/sounds.tsv"), delimiter="\t")}; sil = np.zeros(int(.5*R)); three = (52, 39, 82)
print("single pieces:", [(k, "first in DEPTH", rows[k]["first_in_DEPTH"]) for k in three]); save("three-pieces.mp3", lift(np.concatenate([np.r_[S(k), sil] for k in three]), 99.99))
# the same moment twice
t = load(T5).mean(0); c = cut(52); p, l = place(c, t); T_ = t[int(round(p)):int(round(p))+len(c)]; print(f"sound 52 in 574016 at {p/R:.2f} s, likeness {l:.3f}")
save("52-in-DEPTH-then-574016.mp3", lift(np.r_[c, sil, T_], 99.99))
b = load(video(8), 98, 9); g = np.median([(u[0]@u[1])/(u[0]@u[0]) for u in (load(video(8), s, 5) for s in (20, 40, 60, 80, 120, 140, 160))]); d = b[1]-g*b[0]; c9 = cut(39); p, l = place(c9, d); i = int(round(p)); raw, un = b[1][i:i+len(c9)], d[i:i+len(c9)]
print(f"sound 39 in BRINE 8 at {98+p/R:.2f} s: likeness {l:.3f} with the left side times {g:.4f} subtracted, {place(c9, b[1])[1]:.3f} without"); un2 = bp(un, 40, 1200)
save("39-in-BRINE-hiss-removed-DEPTH.mp3", np.concatenate([lift(raw, 99.99)*.5, sil, lift(un2, 99.99), sil, lift(c9, 99.99)]))
# ---- pictures
plt.rcParams["font.size"] = 25
def spec(ax, x, ref=None):
    f, tt, Z = stft(x, R, nperseg=2048, noverlap=1792); D = 20*np.log10(np.abs(Z)+1e-9); D = D-np.percentile(D[(f > 40) & (f < 1500)], 99.7); ax.imshow(D[f < 1500], origin="lower", aspect="auto", extent=[0, len(x)/R, 0, 1500], cmap="magma", vmin=-52, vmax=0, interpolation="bilinear"); ax.set_yticks([500, 1000]); ax.set_yticklabels(["500", "1,000 Hz"], fontsize=22, color=DIM); ax.set_xticks([]); [s.set_visible(False) for s in ax.spines.values()]
fig = plt.figure(figsize=(10, 10.4)); y = .975
for n, x, col in (("Piece 52 in DEPTH", c, INK), ("The same moment in 574016", T_, BLUE), ("Piece 39 in DEPTH", c9, INK), ("The same moment in BRINE 8, as posted", raw, ORANGE), ("The same, with the hiss removed", un, ORANGE)):
    fig.text(.14, y, n, color=col, va="center"); a = fig.add_axes([.14, y-.152, .84, .128]); spec(a, x); y -= .195 + (.018 if "574016" in n else 0)
fig.savefig(O/"same-moment.png", dpi=100); plt.close(fig)
# the map: six pieces to a row, one row to a run (the first run takes two)
SRC = {"574016": BLUE, "BRINE 2": GREEN, "BRINE 7": GOLD, "BRINE 8, 14": ORANGE, "BRINE 3": GREEN, "BRINE 0": GOLD, "BRINE 9": ORANGE}
# where each source plays, in seconds from the start of the run (places.txt, join.txt, join5.txt of the folders above)
st = STEP/R; ON8, ON9 = 101.540-2*st, 173.748
COV = [[(0.0, 9*st+.274, "574016")], [(1.9378, 7.3179, "BRINE 2"), (7.3245, 12.7169, "BRINE 7")], [(98.7477-ON8, 105.4794-ON8, "BRINE 8, 14")], [(1.4578, 4.6547, "BRINE 3"), (4.6574, 10.2086, "BRINE 0")], [(174.6198-ON9, 177.6487-ON9, "BRINE 9")]]
LINES = [(0, 0, 5), (0, 5, 10), (1, 0, 6), (2, 0, 4), (3, 0, 5), (4, 0, 2)]; W = 6*st; fig = plt.figure(figsize=(10, 11.6)); H0 = 1/6.0; hi = np.percentile(np.abs(np.concatenate(full)), 99.9)
for n, (u, i, j) in enumerate(LINES):
    ks, y = runs[u][0], full[u]; top = 1-n*H0; w = .98*(j-i)*st/W; ax = bare(fig.add_axes([.01, top-.112, w, .072])); a, e = i*st, j*st; ax.set_xlim(a, e); ax.set_ylim(-hi, hi); z = y[int(a*R):int(e*R)]; wave(ax, z, a, a+len(z)/R, INK, 700)
    for m in range(i, j+1):
        if m > i: ax.axvspan(m*st-(STEP-CUT)/R, m*st, color="#e0403a", lw=0)
        if m < j: fig.text(.01+w*(m-i+.5)/(j-i), top-.020, str(ks[m]), ha="center", va="center", fontsize=27)
    bx = bare(fig.add_axes([.01, top-.123, w, .009])); bx.set_xlim(a, e)
    for p, q, s in COV[u]:
        p, q = max(p, a), min(q, e)
        if q <= p: continue
        bx.axvspan(p, q, color=SRC[s], lw=0); fig.text(.01+w*((p+q)/2-a)/(e-a), top-.143, s, ha="center", va="center", color=SRC[s], fontsize=25)
fig.savefig(O/"known-order.png", dpi=100)
