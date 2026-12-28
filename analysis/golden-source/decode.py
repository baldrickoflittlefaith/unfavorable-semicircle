"""decode.py OUTDIR : GOLDEN's sound at 4,410 a second (bytes x 100), and the strength of what lies over 400 Hz. Reads in pieces. -> low.npy, high.npy"""
import subprocess, sys, glob, os, numpy as np
from scipy.signal import firwin, oaconvolve
P = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); D = 10; B = 4410000; H = 400
f = glob.glob(P+"/one-offs/second-channel/*GOLDEN-*.webm")[0]
p = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-i", f, "-map", "0:a:0", "-f", "f32le", "-"], stdout=subprocess.PIPE)
lo = firwin(2*H+1, 1500, fs=44100).astype("f4"); hi = -firwin(2*H+1, 400, fs=44100).astype("f4"); hi[H] += 1; box = np.ones(D, "f4")/D
old = np.zeros(H, "f4"); L = []; U = []; n = 0; end = False; buf = old
while not end:
    b = p.stdout.read(B*4); x = np.frombuffer(b, "<f4"); n += len(x); end = len(b) < B*4; buf = np.r_[buf, x, np.zeros(H, "f4")] if end else np.r_[buf, x]
    # buf holds H samples before the first output sample and H after the last
    m = (len(buf)-2*H)//D*D; y = oaconvolve(buf, lo, "valid")[:m][::D]; z = oaconvolve(buf, hi, "valid")[:m]; L.append(np.clip((y*128+128)*100, -32000, 32000).astype("i2")); U.append(np.sqrt((z.reshape(-1, D)**2).mean(1)).astype("f2")*1); buf = buf[m:].copy()
L = np.concatenate(L); U = np.concatenate(U); np.save(sys.argv[1]+"/low.npy", L); np.save(sys.argv[1]+"/high.npy", U); print("samples at 44,100:", n, "| at 4,410:", len(L), "| seconds %.4f" % (n/44100), "| mean byte %.2f" % (L.mean()/100))
