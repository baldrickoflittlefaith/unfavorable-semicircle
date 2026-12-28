"""pieces.py FILE OUT.npy SECONDS OFFSET [FORMAT-OPTIONS...]: decode FILE from the start as 44.1 kHz mono and keep 40 pieces, evenly spread over the first SECONDS, each moved OFFSET samples later."""
import subprocess, sys, numpy as np
FS = 44100; N = 1 << 18; G = 44100
f, out, sec, off = sys.argv[1], sys.argv[2], float(sys.argv[3]), int(sys.argv[4]); pre = sys.argv[5:]
at = [int(x) for x in np.linspace(60*FS, (sec-70)*FS, 40)]
p = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", *pre, "-i", f, "-map", "0:a:0", "-ac", "1", "-ar", str(FS), "-f", "f32le", "-"], stdout=subprocess.PIPE)
pos = 0; A = []
def skip(n):
    while n: b = len(p.stdout.read(min(4*n, 1 << 22))); n -= b//4; assert b
for a in at: s = a+off-G; skip(s-pos); A.append(np.frombuffer(p.stdout.read(4*(N+2*G)), "<f4")); pos = s+N+2*G
np.save(out, np.array(A)); p.kill()
