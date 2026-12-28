"""Sharp remake of small picture videos: exact black, stronger drawing, VP8 at fixed quantizers. python3 analysis/under-black/sharp.py SCRATCHFOLDER VIDEO..."""
import os, subprocess, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from under import frames, scan
from remake import rate
import measure as M
S = sys.argv[1]
def tell(z, Y, U, V):
    a = M.inside(z, "lo_", 200); dark = Y.reshape(len(Y), -1); q = np.bincount(dark[dark < 24])
    return f"under 16 {100 * z['lo_count'].mean():5.1f}%, over 235 {100 * z['hi_count'].mean():4.1f}%, commonest dark level {q.argmax()}, commonest U {np.bincount(U.ravel()).argmax()} V {np.bincount(V.ravel()).argmax()}, average depth {z['lo_depth'].mean():.2f}, lowest {z['ext'][:, 0].min()}" + (f", explained by surroundings {a['share']:.2f}, halves {a['halves']:.2f}, left over {a['span']:.1f}" if a else "")
for p in sys.argv[2:]:
    Y, U, V = map(np.concatenate, zip(*frames(p))); h, w = Y.shape[1:]; z0 = scan(p); print(os.path.basename(p), "\n  video:                 ", tell(z0, Y, U, V), flush=True)
    A = np.where(Y < 24, 16, np.clip(16 + 1.5 * (Y - 16.), 16, 235)).astype(np.uint8); g = lambda x: np.where(np.abs(x.astype(int) - 128) <= 8, 128, x).astype(np.uint8); B, C = g(U), g(V); n = len(A)
    raw = np.concatenate([x.reshape(n, -1) for x in (A, B, C)], 1).tobytes(); fps = rate(p)[0]
    for q in (4, 12, 20, 30, 40, 50):
        o = S + "/sharp.webm"; subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "yuv420p", "-s", f"{w}x{h}", "-r", str(fps), "-i", "-", "-c:v", "libvpx", "-qmin", str(q), "-qmax", str(q), "-b:v", "1M", "-g", "128", "-threads", "1", "-deadline", "good", "-cpu-used", "2", o], input=raw, check=True)
        z = scan(o); y, u, v = map(np.concatenate, zip(*frames(o))); a, b = M.maps(z0, "lo_"), M.maps(z, "lo_") if "lo_m" in z else None; kb = os.path.getsize(o) / 1024
        print(f"  sharp remake, step {q:2d}:", tell(z, y, u, v), (f", maps alike {M.corr(a[0].ravel(), b[0].ravel()):.2f}, not explained alike {M.corr(a[2].ravel(), b[2].ravel()):.2f}" if b else "") + f", {kb:.0f} kB", flush=True)
