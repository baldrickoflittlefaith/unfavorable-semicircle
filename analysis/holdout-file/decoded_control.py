"""decoded_control.py OURS_BYTES.npz KEY.npy WORK : reads our own row of bytes (control.py) and saves the bytes and the sound they came from, hidden in 60 s of louder music-like noise-free silence and once as MP3 64k."""
import sys, subprocess; av = sys.argv; sys.argv = av[:3]+["sinc", "40"]
import numpy as np, edge as E
K = E.K; A, key, pad, n, m0, fs, S, H = K.A, K.key, K.pad, K.n, K.m0, K.fs, K.S, K.H; k = E.curve(.475); b = np.zeros((34, 5000)); N = np.load(av[1])["n"]
for g in sorted(key):
    if g >= len(N) or N[g] < 5: b[g] = np.random.default_rng(g).uniform(0, 255, 5000); continue
    y = A[g][pad+m0:pad+n-m0]; p = 2*int(np.argmin([E.fit(y, K.matrix(k, p*fs/5000/24), np.zeros(5000+4*H+10), np.arange(0), 15)[1] for p in range(0, 24, 2)])); v = E.fit(y, K.matrix(k, p*fs/5000/24), np.zeros(5000+4*H+10), np.arange(0), 80)[0]; b[g] = v[H:H+5000]/S*128+128
np.savez(av[3]+"/ours_b.npz", b=b); s = open(__file__.replace("decoded_control", "control")).read(); g = np.random.default_rng(11); n = 1250*36; t = np.arange(n)/44100; i = s.index("x = np.stack"); exec(s[i:s.index("; B = np.frombuffer")]); z = np.zeros((44100*4, 1)); q = np.r_[z[:, 0], x[:, 0]/400, z[:, 0]]
raw = (q*32767).astype("<i2").tobytes(); m = subprocess.run(["ffmpeg", "-v", "error", "-f", "s16le", "-ar", "44100", "-ac", "1", "-i", "-", "-b:a", "64k", "-f", "mp3", "-"], input=raw, capture_output=True).stdout; y = subprocess.run(["ffmpeg", "-v", "error", "-f", "mp3", "-i", "-", "-f", "f32le", "-ac", "1", "-ar", "44100", "-"], input=m, capture_output=True).stdout; open(av[3]+"/ours_sound.f32", "wb").write(y)
