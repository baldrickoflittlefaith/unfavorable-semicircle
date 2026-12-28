"""Left, right and the remainder as spectrograms, one above the other.  python -I -B picture.py OUT.png FILE START SECONDS [TOPHZ [WAV]]
The mix is fitted once over the stretch shown (or 30 s around it if shorter), see scan.py. Each panel is scaled to its own levels. WAV: also write the remainder, 44.1 kHz."""
import sys, subprocess, pathlib, numpy as np; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from scan import mixes, N, HOP, w, R, P
from PIL import Image, ImageDraw
def load(f, t, d): return np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-threads","1","-ss",str(t),"-i",str(P/f),"-t",str(d),"-map","0:a:0","-ac","2","-ar",str(R),"-f","f32le","-"],capture_output=True).stdout, np.float32).reshape(-1,2).T
def spec(x): return np.fft.rfft(np.lib.stride_tricks.sliding_window_view(np.pad(x, ((0,0),(N,N))), N, axis=-1)[:, ::HOP]*w, axis=-1).astype(np.complex64)
def back(S, n):
    o = np.zeros(len(S)*HOP + N); q = np.fft.irfft(S, N, axis=1)*w
    for i, a in enumerate(q): o[i*HOP:i*HOP+N] += a
    return (o/1.5)[N:N+n]
def remainder(f, t, d):
    a = max(0, t - max(0, 30-d)/2); x = load(f, a, max(d, 30)); X = spec(x); S, C, _ = mixes(X); i = int((t-a)*R); n = int(d*R); return x[:, i:i+n], back(S, x.shape[1])[i:i+n]
def panel(y, top, W=1500, Hh=300):
    n = 2048; h = max(1, len(y)//W); fr = np.lib.stride_tricks.sliding_window_view(np.pad(y, n//2), n)[::h][:W]; p = np.concatenate([np.abs(np.fft.rfft(q*np.hanning(n), axis=1)[:, :int(top*n/R)+1])**2 for q in np.array_split(fr, 8)])
    q = 10*np.log10(p + 1e-9).T[::-1]; lo, hi = np.quantile(q, .25), np.quantile(q, .9985); hi = max(hi, lo+12); return Image.fromarray((np.clip((q-lo)/(hi-lo), 0, 1)*255).astype(np.uint8)).resize((W, Hh))
if __name__ == "__main__":
    out, f, t, d = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4]); top = float(sys.argv[5]) if len(sys.argv) > 5 else 3000
    x, s = remainder(f, t, d); im = Image.new("L", (1500, 960), 255); dr = ImageDraw.Draw(im)
    for i, (n, y) in enumerate((("left", x[0]), ("right", x[1]), ("remainder", s))): dr.text((5, i*320+3), f"{n}  {20*np.log10(np.sqrt((y.astype(float)**2).mean())+1e-9):.0f} dBFS   0 to {top:.0f} Hz, {t:.1f} to {t+d:.1f} s   {pathlib.Path(f).name}", fill=0); im.paste(panel(y, top), (0, i*320+18))
    im.save(out)
    if len(sys.argv) > 6:
        import wave; y = s/np.abs(s).max()*.9; o = wave.open(sys.argv[6], "wb"); o.setnchannels(1); o.setsampwidth(2); o.setframerate(R); o.writeframes((y*32767).astype("<i2").tobytes()); o.close()
