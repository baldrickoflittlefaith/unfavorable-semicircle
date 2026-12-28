"""Cut each different sound out once, averaging up to 40 copies. Checks I (slices). Writes BANK.npz, sounds.tsv, wavs in OUTDIR and one mp3.
python3 -I bank.py VIDEO CLIPS.npz SND.npz BANK.npz OUTDIR MP3"""
import sys, subprocess, wave, os, numpy as np
from PIL import Image
R = 44100; L = int(2.36 * R)
z, s = np.load(sys.argv[2]), np.load(sys.argv[3]); lab = s["label"]; S = lab.max() + 1
raw = subprocess.run(["ffmpeg", "-v", "error", "-threads", "1", "-i", sys.argv[1], "-vn", "-ac", "1", "-ar", str(R), "-f", "s16le", "-"], capture_output=True).stdout
a = np.r_[np.frombuffer(raw, np.int16), np.zeros(R * 3, np.int16)]; st = (z["start"] * R / 30).astype(int)
t = np.asarray(Image.open('sources/web-finds/tomasf.se/20180926145529_DEPTH_composite.png').convert('RGBA')).reshape(-1,4,4); num = np.flatnonzero(t[..., 3].min(1) > 0)
A, T, M = int(.3*R), int(1.7*R), int(.16*R); nf = 1 << 18; bank = np.zeros((S, L), np.float32); rows = []; spread = []
k = np.bincount(lab[lab >= 0], minlength=S); order = np.arange(S)
os.makedirs(sys.argv[5], exist_ok=True)
for j in range(S):
    m = np.flatnonzero(lab == j); base = a[st[m[0]]:st[m[0]] + L + R].astype(np.float32); F = np.conj(np.fft.rfft(base[A:A+T], nf)); acc = np.zeros(L); c = 0; stack = []
    for i in m[:40]:
        y = a[max(0, st[i]):st[i] + L + R].astype(np.float32); x = np.fft.irfft(np.fft.rfft(y[A-M:A+T+M], nf) * F, nf)[:2*M]; lag = x.argmax() - M
        # start 0.07 s after the picture, moved by the lag
        p = st[i] + lag + int(.05*R)
        if p >= 0 and p + L < len(a): stack.append(a[p:p+L].astype(np.float32))
    stack = np.array(stack); av = np.median(stack, 0) if len(stack) > 2 else stack.mean(0)      # the median drops the neighbours at both ends
    # where the copies agree (printed only)
    if len(stack) > 5:
        d = np.sqrt(np.convolve((np.abs(stack - av).mean(0))**2, np.ones(441)/441, "same")); g = np.sqrt(np.convolve(av**2, np.ones(441)/441, "same"))
        good = d < .25 * np.maximum(g, 60); mid = L // 2; lo = mid - (~good[:mid][::-1]).argmax(); hi = mid + (~good[mid:]).argmax()
        spread.append(((hi - lo) / R))
    bank[j] = av; rows.append((j + 1, k[j], num[m[0]], round(float(np.sqrt((av**2).mean())))))
    w = wave.open(f"{sys.argv[5]}/{j+1:03d}.wav", "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes(np.clip(av, -32768, 32767).astype(np.int16).tobytes()); w.close()
print("sounds", S, "| stretch over which copies agree, s: median %.2f, range %.2f to %.2f" % (np.median(spread), min(spread), max(spread)))
np.savez_compressed(sys.argv[4], bank=bank, uses=k)
# I: overlap between the end of one and the start of another, 11 kHz
B = bank[:, ::4] if False else np.stack([b[:L//4*4].reshape(-1, 4).mean(1) for b in bank]); r = R // 4; B = B[:, int(.1*r):int(2.2*r)]; W = B.shape[1]
fr = np.fft.rfftfreq(1 << 16, 1 / r)
def overlap(name, P, Q, control=False):
    E, G = np.cumsum(np.c_[np.zeros(S), P.astype(float)**2], 1), np.cumsum(np.c_[np.zeros(S), Q.astype(float)**2], 1); FP, FQ = np.fft.rfft(P, 1 << 16), np.conj(np.fft.rfft(Q, 1 << 16)); top = []
    lags = np.arange(int(.15*r), W - int(.15*r)); ov = W - lags
    for i in range(S):
        c = np.fft.irfft(FP[i] * FQ, 1 << 16)[:, lags] / np.sqrt((E[i, W] - E[i, lags]) * G[:, ov] + 1)
        if not control: c[i] = 0
        q = c.argmax(1); top += [(round(float(c[j, q[j]]), 2), i + 1, j + 1, round(float(lags[q[j]] / r), 2)) for j in range(S)]
    top.sort(reverse=True); print("(I)", name, "| ordered pairs at 0.9 or more:", sum(q[0] >= .9 for q in top), "| best (correlation, sound, sound, second starts this many s later):", top[:5])
overlap("all of the sound", B, B); overlap("all, second one backwards", B, B[:, ::-1], True)
H = np.fft.irfft(np.fft.rfft(B, 1 << 16) * ((fr > 250) & (fr < 1700)), 1 << 16)[:, :W]
overlap("250 to 1,700 Hz", H, H); overlap("250 to 1,700 Hz, second one backwards", H, H[:, ::-1], True)
C = s["alike"]; p = [(round(float(C[i, j]), 2), i+1, j+1) for i in range(S) for j in range(i+1, S) if max(C[i, j], C[j, i]) > .35]; print("(E) pairs alike in place, over 0.35:", sorted(p, reverse=True))
open('analysis/depth/sounds.tsv', 'w').write("sound\tuses_in_long_file\tfirst_in_DEPTH\tloudness_rms\n" + "\n".join("\t".join(map(str, q)) for q in rows) + "\n")
f = int(.02 * R); ramp = np.linspace(0, 1, f); out = []
for j in np.argsort([q[2] for q in rows])[:]:
    v = bank[j][int(.12*R):int(.12*R) + int(1.15*R)].copy(); v[:f] *= ramp; v[-f:] *= ramp[::-1]; out += [v, np.zeros(int(.08*R), np.float32)]
v = np.concatenate(out); subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "s16le", "-ar", str(R), "-ac", "1", "-i", "-", "-b:a", "56k", sys.argv[6]], input=np.clip(v, -32768, 32767).astype(np.int16).tobytes()); print("mp3", len(v)/R, "s", os.path.getsize(sys.argv[6]), "bytes")
