"""Test 15 of CHECKS.txt: would speech in RAPID's first 52 seconds be found? HF_HUB_OFFLINE=1 PY -B analysis/mnat-round13/rapid_speech.py RAPID.mp4 FOLDER SILERO.jit > analysis/mnat-round13/rapid_speech.txt
   (from the project folder; PY with torch and transformers; SILERO.jit: the model file of the package silero-vad 6.3; FOLDER: fdr.npy, joy.npy, saints.npy, greensleeves.npy of analysis/unstretched)"""
import sys, subprocess, difflib, numpy as np, torch; from scipy.signal import resample_poly
from transformers import Wav2Vec2ForCTC, Wav2Vec2Processor
torch.set_num_threads(1); R, W = sys.argv[1:3]; SR = 44100; rng = np.random.default_rng(15); L = 10 * SR
x = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-t", "60", "-i", R, "-map", "0:a:0", "-ac", "2", "-ar", "44100", "-f", "f32le", "-"], capture_output=True, stdin=subprocess.DEVNULL).stdout, "<f4").reshape(-1, 2).astype(float).mean(1); last = np.flatnonzero(np.abs(x) > .01)[-1] / SR
print(f"(a) RAPID sounds until {last:.1f} s of 8333.4 s: silent share {100*(1-last/8333.4):.2f}%, whatever those seconds hold")
r = x[1 * SR:49 * SR]; lim = (np.abs(r) > .9 * np.quantile(np.abs(r), .999)).mean(); print(f"share of samples near the limit {lim:.3f}")
def spec(y): n = 4096; return np.sqrt(np.mean([np.abs(np.fft.rfft(y[a:a + n] * np.hanning(n))) ** 2 for a in range(0, len(y) - n, n)], 0))
SP = spec(r); f0 = np.fft.rfftfreq(4096, 1 / SR)
def aac(y): b = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-f", "f32le", "-ar", "44100", "-ac", "1", "-i", "pipe:0", "-c:a", "aac", "-b:a", "96k", "-f", "adts", "pipe:1"], input=y.astype("<f4").tobytes(), capture_output=True).stdout; return np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-f", "aac", "-i", "pipe:0", "-f", "f32le", "pipe:1"], input=b, capture_output=True).stdout, "<f4").astype(float)[1024:1024 + len(y)]
def treat(y):
    y = y / np.std(y); F = np.fft.rfft(y); y = np.fft.irfft(F * np.interp(np.fft.rfftfreq(len(y), 1 / SR), f0, SP / np.maximum(spec(y), spec(y).max() * 1e-3)), len(y)); q = max(np.quantile(np.abs(y), 1 - lim), 1e-9); return np.clip(y / q, -1, 1)
name = "facebook/wav2vec2-large-960h-lv60-self"; pr = Wav2Vec2Processor.from_pretrained(name); m = Wav2Vec2ForCTC.from_pretrained(name, torch_dtype=torch.float16).cuda().eval(); vad = torch.jit.load(sys.argv[3]).eval()
@torch.inference_mode()
def hear(y): z = resample_poly(y, 160, 441); z = (z - z.mean()) / z.std(); t = pr.batch_decode(m(torch.tensor(z[None], dtype=torch.float16).cuda()).logits.argmax(-1))[0].split(); vad.reset_states(); v = torch.tensor(z / np.abs(z).max() * .9, dtype=torch.float32); p = [float(vad(v[i:i + 512], 16000)) for i in range(0, len(v) - 511, 512)]; return t, float(np.mean(np.array(p) > .5))
mono = lambda n: np.load(f"{W}/{n}.npy").astype(float).ravel()
T = ("The committee met again on Tuesday to discuss the new bridge across the river and the cost of the work. Several members asked for more time, while others said that the plan had already been delayed for two years. A report about the old railway station will follow next month, and the garden behind the library will open in spring. "
     "Farmers in the valley expect a good harvest, because the summer was warm and the rain came at the right moment. The museum has bought three paintings of ships, and the school choir will sing at the opening. Visitors are asked to leave their cars near the market and to walk the last part of the way along the canal.")
S = [mono("fdr")[i * L:(i + 1) * L] for i in range(4)]
for v in ("en-us+m3", "en-gb+m1", "en-us+f3", "en-gb+f2"):
    w = np.frombuffer(subprocess.run(["espeak-ng", "-v", v, "-s", "125", "--stdout", T], capture_output=True).stdout[44:], "<i2").astype(float); w = resample_poly(w, 2, 1); S += [w[i * L:(i + 1) * L] for i in range(5) if len(w) >= (i + 1) * L]
S = S[:24]; N = [mono(n)[i * L:(i + 1) * L] for n in ("joy", "saints", "greensleeves") for i in range(4)] + [np.cumsum(rng.normal(size=L)) * 0 + rng.normal(size=L) * (1 + np.sin(np.arange(L) / SR * 2 * np.pi * u)) for u in np.linspace(.5, 6, 12)]
print("pieces of speech", len(S), "of other sound", len(N)); own = lambda: (lambda a: r[a:a + L])(rng.integers(0, len(r) - L)); unit = lambda y: y / np.std(y)
def words(a, b): return sum(k.size for k in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks()) / max(1, len(a))
clean = [hear(s)[0] for s in S]; print("words heard in the clean pieces:", [len(c) for c in clean]); print("example:", " ".join(clean[-1])[:120])
G = {"A": lambda s: aac(treat(s) * .9), "B": lambda s: aac(np.clip(unit(treat(s)) + unit(own()), -1.5, 1.5) * .5), "C": lambda s: aac(np.clip(.5 * unit(treat(s)) + unit(own()), -1.5, 1.5) * .5)}
hard = lambda s: np.clip(s / max(np.quantile(np.abs(s), .2), 1e-3 * np.std(s)), -1, 1)
G["D"] = lambda s: aac(treat(hard(s)) * .9); G["E"] = lambda s: aac(treat(hard(np.interp(np.arange(L) / 2, np.arange(L), s))) * .9)
for g, fn in G.items():
    a = [hear(fn(s)) for s in S]; w = np.array([words(c, t) for c, (t, _) in zip(clean, a)]); v = np.array([q[1] for q in a]); n = [hear(fn(s)) for s in N]; nw = np.array([max(words(c, t) for c in clean) for t, _ in n]); nv = np.array([q[1] for q in n])
    print(f"grade {g}: found {((w >= .3) | (v >= .3)).sum()} of {len(S)} (by words {(w >= .3).sum()}, by the detector {(v >= .3).sum()}); words right, middle {np.median(w):.2f}, detector, middle {np.median(v):.2f}; other sounds counted as found {((nw >= .3) | (nv >= .3)).sum()} of {len(N)} (highest {nw.max():.2f}, {nv.max():.2f})", flush=True)
for a in range(0, 40, 8): t, v = hear(r[a * SR:a * SR + L]); print(f"RAPID from {a+1} s: detector {v:.2f}; letters heard: {' '.join(t)[:90]!r}")
c = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-t", "60", "-i", "one-offs/second-channel/CREM-XCDr5WjuMbw.webm", "-map", "0:a:0", "-ac", "2", "-ar", "44100", "-f", "f32le", "-"], capture_output=True, stdin=subprocess.DEVNULL).stdout, "<f4").reshape(-1, 2).astype(float).mean(1)
for a in range(0, min(len(c) // SR - 10, 40), 6): t, v = hear(c[a * SR:a * SR + L]); print(f"CREM from {a} s: detector {v:.2f}; letters heard: {' '.join(t)[:90]!r}")
