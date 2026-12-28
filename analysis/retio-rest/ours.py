"""ours.py RECORD START OUTDIR NAME k=v ... : OUR OWN control sounds, never part of a video. The record on RETIO's clock, layers added, 100 to 700 Hz kept, made too loud and clipped, turned down, saved as MP3 128 kbit/s (LAME) and then Vorbis, as f4 beside it.
 low=Q       pitch of a lowered copy (0 = none); prog=st1853|st|rate1853|smooth : laid in pieces of 1,853 | SoundTouch's own setting for Q | (smooth) by rubberband, no pieces
 lowdb=dB    its level against the record in 100 to 700 Hz;  long=1.0018 how much longer it is
 fall=dB     level of a falling copy of the record (record slid from +12 to -12 semitones from 98 s to the end), none if left out;  falltempo=R how many times as long
 tape=1      the falling copy is a tape slowing down instead (tempo falls with the pitch)
 fallst=1    the falling copy lowered by one more octave in pieces of 1,853
 noise=dB    pink-like noise instead of music, laid in pieces of 1,853 if noisest=1
 over=dB     how far the peaks go over the clipping level;  order=clipmp3|mp3clip """
import sys, subprocess, pathlib, numpy as np; from snd import *; from scipy.signal import butter, sosfiltfilt, resample_poly
from fractions import Fraction; H = pathlib.Path(__file__).resolve().parent; sys.path[:0] = [str(H.parent/"hidden-pieces"), str(H.parent/"stretching")]
def st(x, s, seq=None, seek=None):
    import make; t = 1/s; q = int(np.clip(125-50*(t-.5), 50, 125)+.5); k = int(np.clip(25-10/1.5*(t-.5), 15, 25)+.5); return make.soundtouch(x.astype("f4"), s, seq or q, seek or k).astype(float)
def rs(x, r): f = Fraction(1/r).limit_denominator(2000); return resample_poly(x, f.numerator, f.denominator)
def lowered(b, q, prog, long=1.):
    slow = rs(b, q)                        # 1/q times as long, lowered by q
    if prog == "st1853": y = st(slow, q*long, 50, 15)
    elif prog == "st": y = st(slow, q*long)
    else:
        a, c = "/dev/shm/retio_rb_in.wav", "/dev/shm/retio_rb_out.wav"; from scipy.io import wavfile; wavfile.write(a, SR, slow.astype("f4")); subprocess.run(["rubberband", "-q", "-t", str(q*long), a, c], check=True); y = wavfile.read(c)[1].astype(float); [pathlib.Path(z).unlink() for z in (a, c)]
    return y
def band(x, lo=100, hi=700, o=4): return sosfiltfilt(butter(o, [lo, hi], "band", fs=SR, output="sos"), x)
def code(x, d, nm, mp3=True):
    raw = x.astype("<f4").tobytes(); g = str(d/nm)
    if mp3: subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-c:a", "libmp3lame", "-b:a", "128k", g+".mp3"], input=raw, check=True); subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", g+".mp3", "-c:a", "libvorbis", "-b:a", "104k", g+".webm"], check=True)
    else: subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-c:a", "libvorbis", "-b:a", "104k", g+".webm"], input=raw, check=True)
    return read(g+".webm")
if __name__ == "__main__":
    k = dict(z.split("=") for z in sys.argv[5:]); f = lambda n, d=0.: float(k.get(n, d)); st0 = float(sys.argv[2]); D = pathlib.Path(sys.argv[3]); b0 = read(sys.argv[1]); n = int(203*SR); b = shift(b0, st0, 0, n); rng = np.random.default_rng(3); B = band(b); mix = B.copy(); rms = lambda x: np.sqrt((x**2).mean()); put = lambda y: np.pad(y, (int(st0), n))[:n]
    if f("low"): y = band(put(lowered(b0, f("low"), k.get("prog", "st"), f("long", 1.)))); mix += y*rms(B)/rms(y)*10**(f("lowdb")/20)
    if "fall" in k:
        from scipy.io import wavfile; R = f("falltempo", 1.); i0, i1 = int(98*SR), int(202*SR); m = i1-i0; k0 = int((98-st0/SR)*SR/R) if R > 1 else i0-int(st0); x = b0[k0:k0+int(m/R)]; T = "/dev/shm/retio_fall"; wavfile.write(T+".wav", SR, x.astype("f4")); u = np.linspace(0, 1, 400)   # rubberband with a pitch map
        open(T+".txt", "w").write("".join("%d %.4f\n" % (v*(len(x)-1), 12-24*v) for v in u)); subprocess.run(["rubberband", "-q", "-t", str(R), "--pitchmap", T+".txt", T+".wav", T+"o.wav"], check=True); y = wavfile.read(T+"o.wav")[1].astype(float); y = np.pad(y, (0, m))[:m]; [pathlib.Path(T+e).unlink() for e in (".wav", ".txt", "o.wav")]
        if "tape" in k: v = 2**((12-24*np.linspace(0, 1, m))/12); q = np.cumsum(v)/SR*SR; q = q+(98*SR-st0)*0; j = q.astype(int); y = b0[j % (len(b0)-1)]*(1-(q-j))+b0[(j+1) % (len(b0)-1)]*(q-j)      # a tape slowing down, from the record's beginning
        if "fallst" in k: y = st(rs(y, .5), .5, 50, 15)[:m]; y = np.pad(y, (0, m-len(y)))      # lowered an octave more, in pieces of 1,853
        z = np.zeros(n); z[i0:i1] = y; z = band(z); mix += z*rms(B[i0:i1])/rms(z[i0:i1])*10**(f("fall")/20)
    if "noise" in k: y = np.cumsum(rng.standard_normal(int(n*2.6))); y = sosfiltfilt(butter(2, 60, "high", fs=SR, output="sos"), y); y = st(y/np.abs(y).max(), .4, 50, 15) if f("noisest") else y; y = band(y[:n]); mix += y*rms(B)/rms(y)*10**(f("noise")/20)
    mix /= np.percentile(np.abs(mix), 99.99); g = 10**(f("over", 12.)/20); x = mix*g; x = np.clip(x, -1, 1)*.3 if k.get("order", "clipmp3") == "clipmp3" else x*.3; y = code(x, D, sys.argv[4])
    if k.get("order") == "mp3clip": y = code(np.clip(y, -.3, .3), D, sys.argv[4], False)
    np.save(D/(sys.argv[4]+".npy"), y[:n].astype("f4")); print(sys.argv[4], k, "saved", len(y)/SR)
