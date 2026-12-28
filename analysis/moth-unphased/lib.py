"""Shared by the programs in this folder. Needs numpy, scipy, ffmpeg and gcc. The environment variable MU names a work folder outside the project."""
import resource; resource.setrlimit(resource.RLIMIT_AS, (3 << 30, 3 << 30))
import ctypes, os, subprocess, sys, numpy as np
SR = 44100; W = os.environ.get("MU", "/tmp/mu"); HERE = os.path.dirname(os.path.abspath(__file__)); os.makedirs(W, exist_ok=True); so = f"{W}/ph.so"
if not os.path.exists(so) or os.path.getmtime(so) < os.path.getmtime(f"{HERE}/ph.c"): subprocess.run(["gcc", "-O3", "-march=native", "-shared", "-fPIC", "-o", so, f"{HERE}/ph.c", "-lm"], check=True)
C = ctypes.CDLL(so); D, L, I = ctypes.c_double, ctypes.c_long, ctypes.c_int; P = ctypes.c_void_p
C.fwd.argtypes = [P, P, L, D, D, D, D, I]; C.unloop.argtypes = [P, P, L, D, D, D, I]; C.unstage.argtypes = [P, L, D, D, I]; C.gain.argtypes = [D]; C.gain.restype = D
def fwd(x, fb, wet=1., t0=0., g=0., N=24): x = np.ascontiguousarray(x, np.float32); y = np.empty(len(x)); C.fwd(x.ctypes.data, y.ctypes.data, len(x), fb, wet, t0, g, N); return y
def inv(y, fb, t0=0., g=0., N=24, stages=True):                          # exact inverse for wet = 1
    y = np.ascontiguousarray(y, np.float32); v = np.empty(len(y)); C.unloop(y.ctypes.data, v.ctypes.data, len(y), fb, t0, g, N)
    if stages: C.unstage(v.ctypes.data, len(v), t0, g, N)
    return v
def cgain(t): g = np.vectorize(C.gain)(t); return (1 - g) / (1 + g)       # the number c of a moment
def moth():                                                               # the stretch from its first sample, 1:55:00.4928
    f = f"{W}/a.f32"
    if not os.path.exists(f): subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", "6900", "-t", "679", "-i", os.path.join(HERE, "../../archive-org/unfavorablesemicircle_201912/youtube2/♐MOTH 0-ajEWrLnaQfQ.webm"), "-vn", "-f", "f32le", f], stdin=subprocess.DEVNULL, check=True)
    x = np.fromfile(f, "<f4").reshape(-1, 2); i = int(.4928 * SR); return x[i:i + int(678.08 * SR)]
CODEC = {"vorbis": (["-c:a", "libvorbis", "-b:a", "128k"], "ogg"), "aac": (["-c:a", "aac", "-b:a", "128k"], "m4a"), "opus": (["-c:a", "libopus", "-b:a", "128k"], "opus")}
def codec(x, kind):                                                       # x: samples x 2, float; through the codec and back, lined up
    if kind == "none": return x.astype(np.float32)
    a, e = CODEC[kind]; f = f"{W}/tmp.{e}"; q = ["ffmpeg", "-nostdin", "-v", "error", "-y"]
    subprocess.run(q + ["-f", "f32le", "-ar", "44100", "-ac", "2", "-i", "-"] + a + [f], input=x.astype("<f4").tobytes(), check=True)
    r = subprocess.run(q + ["-i", f, "-ar", "44100", "-f", "f32le", "-"], stdin=subprocess.DEVNULL, capture_output=True, check=True).stdout; os.remove(f); y = np.frombuffer(r, "<f4").reshape(-1, 2)
    n = min(len(x), len(y)); a0 = x[:min(n, 1 << 19), 0]; b0 = y[:len(a0), 0]; m = 2 * len(a0); c = np.fft.irfft(np.fft.rfft(b0, m) * np.conj(np.fft.rfft(a0, m)), m); d = int(c[:4000].argmax()); y = y[d:]
    return np.pad(y, ((0, max(0, len(x) - len(y))), (0, 0)))[:len(x)]
