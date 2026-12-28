"""The clips.  PY -B analysis/rapid-voice/clips.py WORK    (after gains.py and round2.py make)
Each: 48 or 24 s, one channel, set to the same loudness, MP3 of 96 kbit/s."""
import sys,subprocess,numpy as np; from scipy.signal import butter,sosfiltfilt; sys.path.insert(0,"analysis/rapid-voice"); import undo as U,gains as G
W=sys.argv[1]; SR=44100; K=np.load(W+"/gains.npz")["K"]; O="analysis/rapid-voice/"
def out(n,x):
    x=sosfiltfilt(butter(4,5500,"low",fs=SR,output="sos"),x); x=x*.09/x.std(); x=np.tanh(x/.8)*.8; f=np.minimum(1,np.minimum(np.arange(len(x)),np.arange(len(x))[::-1])/2205); subprocess.run(["ffmpeg","-nostdin","-v","error","-y","-f","f32le","-ar","44100","-ac","1","-i","pipe:0","-map_metadata","-1","-c:a","libmp3lame","-b:a","96k",O+n],input=(x*f).astype("<f4").tobytes(),check=True); print(n,round(len(x)/SR,1),"s, highest",np.abs(x).max().round(2))
r=np.fromfile(W+"/rapid-webm.f32","<f4").astype(float)[:52*SR]
out("rapid-1-low-part-cut.mp3",U.a_cut(r)[SR:49*SR]); g=G.apply(r[SR:49*SR],K); out("rapid-2-gains.mp3",g)
n="read-wandered_lonely_wordsworth_kz"; x=np.load(f"{W}/e/{n}.npy").astype(float); y=G.apply(x,K); gap=np.zeros(SR//2); un=np.load(f"{W}/k/{n}.npy").astype(float); un=un*.1/un.std(); q=slice(0,16*SR); lv=lambda z:z*.1/z.std()
out("known-speech-1-damaged-2-undone-3-original.mp3",np.r_[lv(U.a_cut(x))[q],gap,lv(y)[q],gap,un[q]])
