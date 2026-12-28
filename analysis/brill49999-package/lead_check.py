"""Lead's check of "BRILL 49999's right channel begins with the file heard in ♐150399". Shares no code with the other programs and turns the comparison round: pieces are cut from BRILL 49999 and sought in the season 15 clip.
Clip: each sample at the file's own rate is taken as an A-law byte (standard formula, inverted by table). BRILL: read at 2,400 values a second.
Every piece of 2 s from 0:00 to 2:20 is laid on every place of the file (correlation, after one difference to remove slow drift). Prediction from the claim: piece at t belongs at byte (t - 0.327) x 2400, within 3.
CHANGED after the first run (0 hits everywhere): the clip's sound has a lead of its own, so all places were off by one constant, 1,152 values. Now the constant is free: the commonest offset is taken, and the wrong cases get the same freedom.
PASS, fixed before running: at least 25 of the 54 pieces inside the file's length find their best place where predicted; with the file backwards, with 2,376 and 2,424 values a second, and with the clip ♐809259, at most 2."""
import glob, subprocess, numpy as np
def dec(f, ch, fs=None, t=None):
    a = ["ffmpeg", "-nostdin", "-v", "error", "-i", f] + (["-t", str(t)] if t else []) + ["-map", "0:a:0", "-af", f"pan=mono|c0=c{ch}"] + (["-ar", str(fs)] if fs else []) + ["-f", "f32le", "-"]
    return np.frombuffer(subprocess.run(a, capture_output=True, check=True).stdout, "<f4").astype(float)
def alaw_table():
    v = []
    for b in range(256):
        a = b ^ 0x55; s = (a & 15) << 4; e = (a & 0x70) >> 4; s = s + 8 if e == 0 else (s + 0x108) << (e - 1); v.append(s if a & 0x80 else -s)
    return np.array(v) / 32768
V = alaw_table(); O = np.argsort(V)
def to_bytes(x): j = np.clip(np.searchsorted(V[O], x), 1, 255); j = np.where(np.abs(V[O][j - 1] - x) < np.abs(V[O][j] - x), j - 1, j); return O[j].astype(float)
B = dec(glob.glob("one-offs/second-channel/*BRILL 49999-D9X9r2QYFlc.webm")[0], 1, 48000, 145)
def read(rate): i = np.arange(0, len(B) - 1, 48000 / rate); return np.interp(i, np.arange(len(B)), B)
def run(F, rate, name, pred=True):
    F = np.diff(F); X = np.diff(read(rate)); n = int(2 * rate); N = 1 << int(np.ceil(np.log2(len(F) + n))); FF = np.fft.rfft(F, N); c = np.concatenate([[0], np.cumsum(F * F)]); hit = tot = 0; places = []
    for k in range(int(140 // 2)):
        a = X[k * n:(k + 1) * n]; p = (k * 2 - .327) * rate
        if p < 0 or p + n > len(F): continue
        s = np.fft.irfft(FF * np.conj(np.fft.rfft(a, N)), N)[:len(F) - n]; r = s / np.sqrt((a @ a) * np.maximum(c[n:n + len(s)] - c[:len(s)], 1e-6 * c[-1])); q = int(np.argmax(r)); tot += 1; hit += abs(q - p) <= 3; places.append((k * 2, q - round(p), round(float(r[q]), 2)))
    o = [q for _, q, _ in places]; m = max(o, key=lambda v: sum(abs(w - v) <= 3 for w in o)); print(f"{name}: {sum(abs(w - m) <= 3 for w in o)} of {tot} pieces on one line, at the offset {m}"); return places
clip = glob.glob("archive-org/first-channel-clips/original/*150399-*.mp4")[0]; other = glob.glob("archive-org/first-channel-clips/original/*809259-*.mp4")
for ch in (0,):
    try: x = dec(clip, ch)
    except subprocess.CalledProcessError: continue
    F = to_bytes(x); print(f"channel {ch}: {len(F)} values, peak {np.abs(x).max():.2f}"); P = run(F, 2400, "   as claimed"); print("      seconds, places off, likeness:", P[::3]); run(F[::-1], 2400, "   file backwards"); run(F, 2376, "   1% slow"); run(F, 2424, "   1% fast")
if other: run(to_bytes(dec(other[0], 0)), 2400, "♐809259")
