"""example.py HOLDOUT.webm : the worked example of the page and the count of what tests the reading. > example.txt
Runs read_holdout.py unchanged and uses its pieces, groups and key. Needs numpy, matplotlib, ffmpeg.
A. The noise of the letter e in the first 30 pieces: likeness between its places, and to the other noises there.
B. The word "bureaucracy", which is not in the poem as known from FEND, FOND and MAX TEND. Each of its 11 pieces is compared with the first
   example of all 34 noises. The letters are those of the key from pieces 1 to 100.
C. How many places of the text test the key. Each of the 708 places of one turn is counted once, however many turns repeat it, because the turns
   are copies. Groups: first uses of a noise (they set the key), and later uses (they can contradict it).
   Luck, fixed before the run: the known poem after its first 100 characters, words in 200 random orders (seed 1), against the same key."""
import contextlib, io, os, re, runpy, subprocess, sys, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
V = sys.argv[1]; O = "analysis/holdout-page/"; sys.argv = ["read", V]
with contextlib.redirect_stdout(io.StringIO()): g = runpy.run_path(O + "read_holdout.py")
kinds, first, key, T, PIECE, sound, start = (g[k] for k in ("kinds", "first", "key", "text", "PIECE", "sound", "start")); N, M = g["SIZE"], g["MIDDLE"]
def spec(k):
    a = start + round(k * PIECE + .05 * g["RATE"]); p = sound[a:a + M].astype(float); p -= p.mean(); return np.fft.rfft(p / np.sqrt((p ** 2).sum()), N)
def like(a, b): c = np.fft.irfft(np.conj(spec(a)) * spec(b), N); return max(c[:21].max(), c[-20:].max())
print("A. e in pieces 1 to 30:", [i + 1 for i in range(30) if T[i] == "e"]); e = [i for i in range(30) if T[i] == "e"]
print("   between them: " + ", ".join("%d and %d: %.3f" % (a + 1, b + 1, like(a, b)) for i, a in enumerate(e) for b in e[i + 1:]), "; highest to any other piece of the 30: %.3f" % max(like(e[0], k) for k in range(30) if T[k] != "e"))
w = T.index("bureaucracy"); print(f"\nB. 'bureaucracy' is pieces {w + 1} to {w + 11}, {w * 1.000139:.1f} to {(w + 11) * 1.000139:.1f} s. piece, best noise: first piece of it, letter there, likeness; next noise, likeness")
for i in range(11):
    l = np.array([like(f, w + i) for f in first]); o = np.argsort(-l); print("   %d  %3d %s %.3f   %3d %s %.3f" % (w + i + 1, first[o[0]] + 1, key[o[0]], l[o[0]], first[o[1]] + 1, key[o[1]], l[o[1]]))
# C. one turn, put together from all turns: marked.py's text (with [x] put back) gives every piece its place in the 708
src = open("analysis/holdout-file/text.py").read(); L = re.search(r'LINES = """(.*?)"""', src, re.S)[1].split("\n"); L[-1:] = ["The future has penmanship ", "Ink of its work has already been split"]; C = "".join(L); n = len(C); assert n == 708
new = [i for w2 in (" bureaucracy belated", " at a cost and") for i in range(C.index(w2), C.index(w2) + len(w2))]; sp = C.index("penmanship ") + 10
KEY24 = {kinds[i]: T[i] for i in range(100)}; at = [[] for _ in range(n)]; p = i = 0; CC = C * 2
while i < len(T):
    if T[i] == C[p]: at[p].append(kinds[i]); i += 1; p = (p + 1) % n
    elif CC[p + 1:p + 9] == T[i:i + 8]: p = (p + 1) % n
    else: q = [j for j in range(n) if CC[j:j + 14] == T[i:i + 14]]; assert len(q) == 1; p = q[0]
print("\nC. places of one turn: 708. copies of each place heard: %d to %d; places whose copies are not all the same noise: %d" % (min(map(len, at)), max(map(len, at)), sum(len(set(a)) > 1 for a in at)))
S = [a[0] for a in at]; print("   opening, places 1 to 100: %d noises for the first time (they set the key), %d later uses, contradictions %d" % (len(KEY24), 100 - len(KEY24), sum(KEY24[S[i]] != C[i] for i in range(100))))
rest = [i for i in range(100, n) if i not in new and i != sp]; a = [i for i in rest if S[i] in KEY24]; print("   rest of the known poem: %d places; %d hold one of the 24 noises, right by the key: %d" % (len(rest), len(a), sum(KEY24[S[i]] == C[i] for i in a)))
b = [i for i in rest if S[i] not in KEY24]; cnt = {key[k]: sum(S[i] == k for i in range(n)) for k in key if k not in KEY24}; print("   the other ten noises: %d places; places of each in one turn: %s" % (len(b), cnt), "; first uses 10, later uses %d" % (len(b) - 10))
print("   new passages: %d places, of the 24 noises %d; read %r and %r; the space before Ink: 1" % (len(new), sum(S[i] in KEY24 for i in new), "".join(KEY24.get(S[i], "?") for i in new[:20]), "".join(KEY24.get(S[i], "?") for i in new[20:])))
print("   noises heard at one place of a turn only:", [key[k] for k in key if S.count(k) == 1])
W = re.findall(r"[A-Za-z]+", "".join(l + " " for l in L)); W = " ".join(W).replace(" bureaucracy belated", "").replace(" at a cost and", ""); W = W.split(" "); tail = W[W.index("murkiness") + 1:]
rng = np.random.default_rng(1); R = "".join(C[i] for i in rest); lk = []
for _ in range(200): q = " ".join(rng.permutation(tail)); lk.append(np.mean([KEY24[S[rest[i]]] == q[i] for i in range(min(len(rest), len(q))) if S[rest[i]] in KEY24]))
print("   luck, the same places against the words after 'murkiness' in 200 random orders: highest %.3f, middle %.3f" % (max(lk), np.median(lk)))
# sound and drawing at full rate
R0 = 44100; P = 44106.129; x = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", V, "-ac", "1", "-ar", str(R0), "-t", "900", "-f", "f32le", "-"], capture_output=True, check=True).stdout, "<f4"); cut = lambda k: x[round(k * P):round((k + 1) * P)]
subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", str(R0), "-ac", "1", "-i", "-", "-b:a", "80k", "-map_metadata", "-1", O + "bureaucracy.mp3"], input=(x[round(w * P):round((w + 11) * P)] * .3).astype("<f4").tobytes(), check=True)
BG, FG, OR = "#0c0c0c", "#f3f3f1", "#ff8a3d"; plt.rcParams.update({"figure.facecolor": BG, "axes.facecolor": BG, "savefig.facecolor": BG, "text.color": FG, "font.family": "Noto Sans"})
fig, ax = plt.subplots(4, 3, figsize=(10, 12)); s0, m = 4000, 200; moved = []
def shift(k, f): z = cut(f)[2000:42000]; return max(range(-80, 81), key=lambda d: np.corrcoef(z, x[round(k * P) + 2000 + d:round(k * P) + 42000 + d])[0, 1])      # as step 2 of the reader: the place of best likeness within 20 samples of 11,025
def pane(a, k, f, title, col):
    d = shift(k, f); moved.append(d); y = x[round(k * P) + s0 + d:][:m]; z = cut(f)[s0:s0 + m]; a.plot(z, color=OR, lw=9, alpha=.75, solid_capstyle="round"); a.plot(y, color="#ffffff", lw=2.5); a.set_xlim(0, m - 1); a.set_ylim(-1.5, 1.5); a.set_xticks([]); a.set_yticks([]); [v.set_color("#555555") for v in a.spines.values()]; a.set_title(title, fontsize=40, color=col, pad=6)
for i in range(11): pane(ax.flat[i], w + i, first[kinds[w + i]], T[w + i], OR)
pane(ax.flat[11], w, first[kinds[w + 1]], "b on u", "#a5a5a2"); fig.subplots_adjust(left=.02, right=.98, top=.93, bottom=.02, hspace=.38, wspace=.06); plt.savefig(O + "bureaucracy.png", dpi=100); print("\nDRAWING: %.1f thousandths of a second of each, from %.1f after the start of the piece; moved by (samples of 44,100):" % (m / 44.1, s0 / 44.1), moved)
