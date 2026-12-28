"""Where the sound is in the disputed channels' long videos, and the tones in PORT. Reads each soundtrack in one-minute pieces.
Run from the project folder:  nice python3 -B analysis/disputed-pages/sounds.py > analysis/disputed-pages/sounds.txt      Needs numpy and ffmpeg."""
import numpy as np, subprocess
A = "archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/Third YouTube/"; R = 44100; H = R // 10
def pieces(f):
    p = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", f, "-map", "0:a:0", "-ac", "1", "-ar", str(R), "-f", "s16le", "-"], stdout=subprocess.PIPE)
    while b := p.stdout.read(R * 120): yield np.frombuffer(b, np.int16).astype(np.float32) / 32768
clock = lambda s: f"{int(s) // 3600}:{int(s) // 60 % 60:02d}:{s % 60:04.1f}"
print("Level in steps of 0.1 s, in decibels, where 0 is a full-scale steady level. 'Sound' is above -60 dB; gaps shorter than 5 s are not listed.")
for n in ("RUN", "NODE", "NEO", "GEN", "COEF", "PORT"):
    f = f"{A}♐{n}.mp4"; L = []; tone = []
    for k, x in enumerate(pieces(f)):
        x = x[:len(x) // H * H].reshape(-1, H); L.append(np.sqrt((x ** 2).mean(1)))
        if n == "PORT":
            s = np.abs(np.fft.rfft(x * np.hanning(H), axis=1)) ** 2; fr = np.fft.rfftfreq(H, 1 / R); near = lambda c, w: s[:, np.abs(fr - c) <= w].sum(1)
            tone.append(near(2815, 25) / (near(2815, 250) - near(2815, 25) + 1e-9))
            if k == 0: spec = s.sum(0)
            else: spec += s.sum(0)
    v = 20 * np.log10(np.concatenate(L) + 1e-9); on = np.flatnonzero(v > -60); cut = np.flatnonzero(np.diff(on) > 50); a = np.r_[on[0], on[cut + 1]]; b = np.r_[on[cut], on[-1]] + 1
    print(f"\n{n}: {len(v) / 10:.1f} s, {len(a)} stretches of sound; share of exact silence {np.mean(v < -170):.3f}")
    for p, q in list(zip(a, b))[:12]: print(f"   {clock(p / 10)} to {clock(q / 10)}, {(q - p) / 10:.1f} s, level {20 * np.log10(np.sqrt(np.mean(10 ** (v[p:q] / 10)))):.1f} dB")
    if n == "GEN": print(f"   level in the last 96 s: {np.median(v[-960:]):.1f} dB; before: {np.median(v[:-960]):.1f} dB")
    if n == "PORT":
        t = np.concatenate(tone); o = np.convolve(t > 3, np.ones(5), "same") >= 3; e = np.flatnonzero(np.diff(np.r_[0, o.astype(int), 0])); st, en = e[::2], e[1::2]; j = np.flatnonzero(st[1:] - en[:-1] > 100); st = np.r_[st[0], st[j + 1]]; en = np.r_[en[j], en[-1]]; k = en - st >= 50; st, en = st[k], en[k]
        print(f"   tone at 2,815 Hz (over 3 times its surroundings; gaps under 10 s joined, bursts under 5 s left out) is there {len(st)} times:", ", ".join(f"{clock(p / 10)} ({(q - p) / 10:.0f} s)" for p, q in zip(st, en)))
        d = 10 * np.log10(spec / spec.max()); print("   strongest frequency near", ", ".join(f"{c}: {fr[(np.abs(fr - c) < 200)][d[np.abs(fr - c) < 200].argmax()]:.0f} Hz ({d[np.abs(fr - c) < 200].max():.0f} dB)" for c in (2815, 5600, 8490, 11300, 14200)))
        x = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", "325", "-i", f, "-t", "40", "-map", "0:a:0", "-ac", "1", "-ar", str(R), "-f", "s16le", "-"], capture_output=True).stdout, np.int16).astype(float); S = np.abs(np.fft.rfft(x * np.hanning(len(x)))); q = np.fft.rfftfreq(len(x), 1 / R)
        print("   one burst, 5:25 to 6:05, strongest frequency near", ", ".join(f"{c}: {q[np.abs(q - c) < 150][S[np.abs(q - c) < 150].argmax()]:.1f} Hz" for c in (2835, 5670, 8505, 11340, 14175)))
        print("   average level by band:", ", ".join(f"{c}-{c + 1000} Hz {d[(fr >= c) & (fr < c + 1000)].mean():.0f} dB" for c in range(9000, 18000, 1000)))
