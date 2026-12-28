"""Part 2b of CHECKS.txt: can a speaker-recognition model (TitaNet-L, held on disk) find a speaker again after a treatment like that of ZUFCHO? Only sounds of this project and computer voices are compared.
python -B speaker.py FOLDER TITANET.nemo > speaker.txt"""
import sys, glob, logging, contextlib, io; import numpy as np, scipy.signal as ss, subprocess
import clear as C; P, SR = C.P, 44100; rng = np.random.default_rng(6); x = C.zufcho(); C.W = C.Path(sys.argv[1])
def chain(q):                                   # any 2.2 s of speech through ZUFCHO's spectrum, noise, limit and Vorbis
    f = C.W / "q.wav"; run = subprocess.run
    class R: pass
    def fake(a, **k):
        if a[0] == "espeak-ng": r = R(); r.stdout = wav(q); return r
        return run(a, **k)
    C.subprocess.run = fake; o = C.simulate("", "", x)[1]; C.subprocess.run = run; return o[int(.42 * SR):int(2.62 * SR)]
def wav(q): return subprocess_run(["ffmpeg", "-nostdin", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-f", "wav", "-"], input=q.astype("<f4").tobytes(), capture_output=True).stdout
subprocess_run = subprocess.run
def loud(y, d=2.2):                             # pieces of d seconds from the voiced parts
    e = np.sqrt(np.convolve(y ** 2, np.ones(2205) / 2205, "same")); y = y[e > .1 * np.quantile(e, .98)]; n = int(d * SR); return [y[i:i + n] for i in range(0, len(y) - n + 1, n)]
V = {"usual voice": loud(C.ff(["-i", glob.glob(str(P / "archive-org/first-channel-clips/original/*100453-*"))[0], "-ar", str(SR)])[0].astype("f8")), "CREM": loud(C.ff(["-i", glob.glob(str(P / "one-offs/second-channel/CREM*"))[0], "-t", "42", "-ar", str(SR)], 2)[0].astype("f8"))}
T = "The committee will visit seven gardens on Thursday morning. Nobody remembered where the keys had been hidden. A large ship was waiting near the northern harbour, and the captain drank his coffee slowly. Please bring four apples, some bread and a jar of honey."
for v in ("en-us", "en-gb+m3", "en-us+m7", "en-gb+f2", "en-us+f4", "en-us+croak"):
    w = subprocess.run(["espeak-ng", "-v", v, "-s", "150", "--stdout", T], capture_output=True).stdout; V["computer " + v] = loud(C.ff(["-i", "-", "-ar", str(SR)], 1, w)[0].astype("f8"))
import torch
logging.disable(logging.CRITICAL)
with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
    from nemo.collections.asr.models import EncDecSpeakerLabelModel; M = EncDecSpeakerLabelModel.restore_from(sys.argv[2], map_location="cpu").eval()
def emb(y): z = torch.tensor(ss.resample_poly(y / (np.abs(y).max() + 1e-9), 160, 441).astype("f4"))[None]; e = M(input_signal=z, input_signal_length=torch.tensor([z.shape[1]]))[1][0]; return (e / e.norm()).detach().numpy()
A = {k: [emb(p) for p in v[:8]] for k, v in V.items()}; B = {k: [emb(chain(p)) for p in v[:8]] for k, v in V.items()}; print("pieces of 2.2 s:", {k: len(v) for k, v in A.items()})
def eer(t, n): t, n = np.array(t), np.array(n); c = np.sort(np.r_[t, n]); r = [(max((t < q).mean(), (n >= q).mean())) for q in c]; return min(r)
for nme, X in (("untreated against untreated", A), ("treated like ZUFCHO against untreated", B)):
    ta, no, tu, nu = [], [], [], []
    for k in X:
        for i, e in enumerate(X[k]):
            for m in A:
                for j, g in enumerate(A[m]):
                    if k == m and i == j: continue
                    s = float(e @ g); (ta if k == m else no).append(s)
                    if k == "usual voice": (tu if k == m else nu).append(s)
    print("%-40s all: error %.0f%% (%d same, %d different pairs); usual voice alone: error %.0f%% (%d, %d)" % (nme, 100 * eer(ta, no), len(ta), len(no), 100 * eer(tu, nu), len(tu), len(nu)))
I = {l.split("\t")[0]: l.rstrip("\n").split("\t") for l in open(P / "analysis/side-difference/list.tsv")}
def cut(i, t, d): l = I[i]; return C.ff(["-ss", str(t), "-t", str(d), "-i", str(P / l[4]), "-ar", str(SR)], int(l[2]))[0].astype("f8")       # left side
Z = {"LONE": loud(cut("2f5b8e9a", 8.3, 4), 1.5), "RAPID": loud(cut("672181b2", 28, 16)), "574016": loud(cut("eef381a0", 2, 18))}
W2 = {**V, **Z}; SPD = (.75, .87, 1, 1.15, 1.33); print("pieces of the suspected voices:", {k: len(v) for k, v in Z.items()})
E2 = {k: [[emb(ss.resample(p, int(len(p) / s))) for p in v[:8]] for s in SPD] for k, v in W2.items() if v}
val = lambda e, k, skip=None: max(np.mean([e @ g for j, g in enumerate(q) if j != skip or len(q) == 1]) for q in E2[k])
wrong = [float(val(e, m)) for k in B for e in B[k] for m in V if m != k and not (k.startswith("comp") and m.startswith("comp"))]; right = {k: [float(val(e, k, i)) for i, e in enumerate(B[k])] for k in B}; lim = float(np.quantile(wrong, .95))
print("bound (5%% of %d wrong pairs, computer voices among themselves left out): %.3f; right pairs above it: %s" % (len(wrong), lim, ", ".join("%s %d of %d" % (k, sum(a > lim for a in v), len(v)) for k, v in right.items())))
print("right pairs, middle value: " + ", ".join("%s %.3f" % (k, np.median(v)) for k, v in right.items()))
i, j = int(.42 * SR), int(2.62 * SR); y = np.load(C.W / "restored.npy").astype("f8")
for n, z in (("as uploaded", x[i:j]), ("restored", y[i:j])): e = emb(z); print("ZUFCHO %s: %s" % (n, ", ".join("%s %.3f%s" % (k, val(e, k), " ABOVE" if val(e, k) > lim else "") for k in E2)))
