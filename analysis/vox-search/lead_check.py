"""Lead's check of the VOX tone without the agent's programs. The largest 16-bit number, opened as VOX, repeats every four half bytes with one peak in four: a line at a quarter of the clock, with its double.
For the clocks claimed, the share of the sound's power (outside the lowest 5 Hz) that lies within 0.02% of clock/4, against the same at eight wrong clocks (x0.97 to x1.03), in blocks of 20 s: how many blocks have the line at 10 times the wrong ones or more."""
import subprocess, numpy as np, glob
F = {"SLIM 0 R": ("*SLIM 0-*", 1, 285.0), "SLIM 1 R": ("*SLIM 1-*", 1, 285.0), "SLIM 0 L": ("*SLIM 0-*", 0, 285.0), "HARVEST": ("*HARVEST-Zi0*", 0, 5000.0), "JALVINSACH": ("*JALVINSACH-*", 0, 5000.0), "HOLDOUT": ("*HOLDOUT*", 0, 5000.0), "CLEAN 1 R": ("*CLEAN 1-*", 1, 300.0), "GOLDEN": ("*GOLDEN-*", 0, 5000.0)}
for n, (g, ch, clk) in F.items():
    f = [x for x in glob.glob("archive-org/unfavorablesemicircle_201912/youtube2/" + g) + glob.glob("one-offs/second-channel/" + g) if x.endswith(("webm", "mp4", "mkv"))]
    if not f: print(n, "not found"); continue
    R = 12000; x = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-t", "7200", "-i", f[0], "-map", "0:a:0", "-af", f"pan=mono|c0=c{ch},aresample={R}", "-f", "f32le", "-"], capture_output=True).stdout, "<f4").astype(float)
    B = 20 * R; hit = tot = 0; best = 0
    for i in range(0, len(x) - B, B):
        P = np.abs(np.fft.rfft(x[i:i + B] * np.hanning(B))) ** 2; q = np.fft.rfftfreq(B, 1 / R)
        if P.sum() < 1e-3: continue
        s = lambda c: P[np.abs(q - c / 4) <= max(.1, c * 5e-5)].max(); w = max(s(clk * k) for k in (.97, .98, .985, .99, 1.01, 1.015, 1.02, 1.03)); r = s(clk) / w; tot += 1; hit += r >= 10; best = max(best, r)
    print(f"{n:11s} clock {clk:.0f}: line at {clk / 4:g} Hz in {hit} of {tot} blocks; highest ratio {best:.0f}", flush=True)
