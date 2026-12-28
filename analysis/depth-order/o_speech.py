"""S1 of CHECKS.txt.  PYTHON (scipy, silero_vad) -B o_speech.py BUCKEYEFOLDER > o_speech.txt"""
from o_lib import *; import zipfile, io, wave, torch; from silero_vad import load_silero_vad; torch.set_num_threads(1)
rng = np.random.default_rng(6); vad = load_silero_vad(); SR = 16000; Y = np.load(W/"best.npy").astype(float); K = np.load(W/"best_mark.npy"); C = pieces()
part = {"files 0 to 9": Y[int(.35*R):int(24.9*R)], "files 12 to 100": Y[12*STEP+700:]}; wrong = np.concatenate([C[k][700:-700] for k in rng.permutation([k for k in SEQ[12:]])])
cen, GT, PQ = np.load(W/"o_gt.npy"); n = 1 << 21; ff = np.fft.rfftfreq(n, 1/R); crv = lambda g: np.sqrt(np.exp(np.interp(np.log(ff+1), np.log(cen), np.log(np.maximum(g, 1e-14))))); talk = {}
for sp in ("s03", "s06", "s10", "s11", "s13", "s15"):
    z = zipfile.ZipFile(f"{sys.argv[1]}/{sp}.zip"); q = sorted(a for a in z.namelist() if a.endswith(".zip"))[0]; y = zipfile.ZipFile(io.BytesIO(z.read(q))); wv = wave.open(io.BytesIO(y.read([a for a in y.namelist() if a.endswith(".wav")][0]))); x = np.frombuffer(wv.readframes(wv.getnframes()), np.int16)/32768; x = resample_poly(x[60*wv.getframerate():105*wv.getframerate()], 441, wv.getframerate()//100); talk[sp] = np.fft.irfft(np.fft.rfft(x, n)*crv(GT), n)[:len(x)]+np.fft.irfft(np.fft.rfft(rng.standard_normal(n))*crv(PQ), n)[:len(x)]
def measures(x, s):
    """x at 44,100, played s times as fast"""
    from fractions import Fraction as Fr
    fr = Fr(SR/R/s).limit_denominator(400); a = resample_poly(x, fr.numerator, fr.denominator); a = a/np.quantile(np.abs(a), .999)*.6; a = a.clip(-1, 1).astype("f4"); vad.reset_states(); p = np.array([vad(torch.from_numpy(a[i:i+512]), SR).item() for i in range(0, len(a)-512, 512)])
    e = db(np.convolve(bp2(a)**2, np.ones(400)/400, "same")[::160]+1e-7); e = np.maximum(e, e.max()-35); m = np.abs(np.fft.rfft((e-e.mean())*np.hanning(len(e))))**2; g = np.fft.rfftfreq(len(e), .01); mod = m[(g >= 3) & (g < 8)].sum()/m[(g >= .4) & (g < 20)].sum()
    F = np.lib.stride_tricks.sliding_window_view(a, 960)[::320]; l = (F**2).mean(1); F = F[l > np.quantile(l, .75)]; A = np.fft.irfft(np.abs(np.fft.rfft((F-F.mean(1, keepdims=True))*np.hanning(960), 4096))**2)[:, :400]; w = np.correlate(np.hanning(960), np.hanning(960), "full")[959:1359]; A = A/A[:, :1]/(w/w[0]); v = (A[:, 40:230].max(1) > .6).mean(); return p.mean(), (p > .5).mean(), v, mod
def bp2(a): F = np.fft.rfft(a); f = np.arange(len(F))*SR/len(a); return np.fft.irfft(F*((f > 250) & (f < 3500)), len(a))
print("speed | sound: detector mean, share over 0.5, voiced share of loud frames, share of loudness changes at 3 to 8 a second")
for s in (.5, .67, .8, 1, 1.25, 1.5, 2):
    for nme, x in (*part.items(), ("wrong order", wrong)):
        a, b = measures(x, s), measures(x[::-1], s); print(f"{s} | {nme}: forwards", np.round(a, 2).tolist(), "backwards", np.round(b, 2).tolist())
    T = np.array([[measures(x, s), measures(x[::-1], s)] for x in talk.values()]) if s in (.67, 1, 1.5) else None
    if T is not None: print(f"{s} | talk of six men through the same filter: forwards", np.round(T[:, 0].mean(0), 2).tolist(), "backwards", np.round(T[:, 1].mean(0), 2).tolist(), "| detector forwards less backwards, each man", np.round(T[:, 0, 0]-T[:, 1, 0], 2).tolist())
