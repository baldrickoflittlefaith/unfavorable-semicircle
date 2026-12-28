"""edge.py NAME SIDE RATE START SECONDS [...] : fall of the spectrum at R/2 (joined values end at 0.477 R), and at wrong rates."""
import sys; from values import *
for k in range(1, len(sys.argv), 5):
    n, s, R, a, d = sys.argv[k:k+5]; R = float(R); x, sr = load(n, s, float(a), float(d)); N = int(min(len(x)//4, max(8192, 60*sr/R)))//2*2; w = np.hanning(N); S = np.mean([np.abs(np.fft.rfft(x[i:i+N]*w))**2 for i in range(0, len(x)-N, N//2)], 0); f = np.fft.rfftfreq(N, 1/sr); m = lambda a, b: 10*np.log10(np.median(S[(f >= a) & (f < b)])+1e-30)
    print(f"{n} {s} {R} from {a} s | fall", " ".join("x%.1f: %.1f dB" % (q, m(.445*R*q, .477*R*q)-m(.517*R*q, .55*R*q)) for q in (.8, .9, 1, 1.1, 1.2)), flush=True)
