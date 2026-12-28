"""controls.py TEMPFOLDER : OUR OWN test sounds (labelled ours): 12,000 values at 2,588 a second for each kind, held or joined smoothly, clipped or not, through Vorbis; same measures as values.py."""
import sys, subprocess, pathlib, zlib, numpy as np
from values import fold, read, nature
T = pathlib.Path(sys.argv[1]); R, sr = 2588., 44100; g = np.random.default_rng(1); n = 150000; prog = np.frombuffer(open(sys.executable, "rb").read(), np.uint8)[400000:400000+n].astype(float)-128
walk = np.convolve(g.normal(size=n+200), np.hanning(12), "valid")[:n]; walk *= 60/walk.std(); K = {"random bytes": g.integers(-128, 128, n).astype(float), "program": prog, "recording (smooth noise)": walk}
for k, v in K.items():
    for how in ("held", "joined"):
        m = int(n/R*sr); t = np.arange(m)*R/sr; i = t.astype(int)
        if how == "held": y = v[np.minimum(i, n-1)]
        else:
            y = np.zeros(m)
            for d in range(-15, 17): j = np.clip(i+d, 0, n-1); u = t-(i+d); y += v[j]*np.sinc(.9545*u)*.9545*np.cos(np.pi*np.clip(u/34, -.5, .5))**2
        for gain in (.5, 3.):
            z = np.clip(y*gain/128, -1, 1); (T/"ours.f32").write_bytes(z.astype("<f4").tobytes()); subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", str(sr), "-ac", "1", "-i", str(T/"ours.f32"), "-c:a", "libvorbis", "-b:a", "96k", str(T/"ours.ogg")], check=True)
            x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(T/"ours.ogg"), "-f", "f32le", "-"], capture_output=True).stdout, "<f4").astype(float); H, w, ph, B, up = fold(x, sr, R); A, S, C = nature(read(w, sr, R, ph, B, up)); print(f"OURS {k}, {how}, gain {gain}: H {H.max():.1f}, width {np.sum(H > H.max()/2)}/40 | A", " ".join("%.2f" % q for q in A), "| B", " ".join("%d:%.2f" % q for q in S.items()), "| floor %.2f ceiling %.2f" % C, flush=True)
