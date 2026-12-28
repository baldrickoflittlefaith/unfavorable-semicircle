"""crimp_word.py WORDLIST OUTDIR : does CRIMP's right side hold the bytes of LIST? WORDLIST: en_US.dic of hunspell. Run: PYTHON -B crimp_word.py en_US.dic OUTDIR"""
import sys, re; from lib import *
SEEN = np.array([75.80, 72.90, 82.66, 83.84]); LOW = 10.87
def ours(by, low, f, noise=True):
    """OURS, no original."""
    b = np.concatenate([np.tile(np.r_[np.full(200, c), np.full(400, low)], 50) for c in by]).astype(float)-128; R = 1e4; M = int(len(b)*FS/R); u = np.arange(M)*R/FS; k = np.round(u).astype(int); w = np.r_[np.full(80, b[-1]), b, np.full(80, 0.)]; o = np.zeros(M)
    for d in range(-60, 61): t = u-(k+d); o += np.sinc(.9545*t)*.9545*np.cos(np.pi*t/124)**2*w[np.clip(k+d+80, 0, len(w)-1)]
    left = read("CRIMP", 0, 15); left = np.resize(left, M); z = np.stack([left, np.clip(o/128, -1, 1)], 1).astype("<f4").tobytes(); subprocess.run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-f", "f32le", "-ar", str(FS), "-ac", "2", "-i", "-", "-c:a", "libvorbis", "-q:a", "4", f], input=z, check=True)
    x = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", f, "-af", "pan=mono|c0=c1", "-f", "f32le", "-"], capture_output=True).stdout, "<f4").astype(float)*128+128; p = 2646; g = lambda i, a, b: np.median(x[int(i*p)+a:int(i*p)+b])
    return np.array([np.median([g(i, 100, 782) for i in range(q*50, q*50+50)]) for q in range(4)]), np.median([g(i, 982, 2500) for i in range(200)])
if __name__ == "__main__":
  for by, low in (((76, 73, 83, 84), 11), ((75, 73, 83, 84), 11), ((76, 73, 82, 84), 11), ((76, 73, 83, 85), 11), ((76, 73, 83, 84), 11.5)):
      h, l = ours(by, low, sys.argv[2]+"/OURS-list.ogg"); print("OURS %s low %.1f: levels %s low %.2f | largest difference from CRIMP %.2f, low %.2f" % (by, low, h.round(2).tolist(), l, np.abs(h-SEEN).max(), abs(l-LOW)))
  W = sorted({w.split("/")[0].upper() for w in open(sys.argv[1], encoding="utf8", errors="ignore").read().split("\n") if re.fullmatch("[A-Za-z]{4}", w.split("/")[0])}); C = np.array([[ord(c) for c in w] for w in W], float); print(len(W), "words of four letters")
  def near(v): return np.min([np.abs(C-np.roll(v, k)).max(1) for k in range(4)], 0)
  m = near(SEEN); o = np.argsort(m)[:8]; print("nearest:", ", ".join("%s %.2f" % (W[i], m[i]) for i in o)); r = np.random.default_rng(3); T = r.uniform(65, 90, (20000, 4)); q = np.array([near(t).min() for t in T[:6000]]); print("four random levels have a word as near (%.2f) in %.1f%% of 6,000 tries" % (m.min(), 100*(q <= m.min()).mean()))
