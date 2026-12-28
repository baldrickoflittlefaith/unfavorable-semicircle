"""Short excerpts, separated by this project; a quarter of full level.  python -B excerpts.py WORK"""
import sys,os,subprocess,numpy as np
W=sys.argv[1]+"/"; H=os.path.dirname(os.path.abspath(__file__))+"/"; F=933.5705401; A=np.load(W+"A.npy").astype(float); B=np.load(W+"B.npy").astype(float); X=np.memmap(W+"j.s16","i2","r")
def save(nm,x,sr,br="64k"): x=np.clip(x*.25,-1,1); n=int(.02*sr); w=np.ones(len(x)); w[:n]=np.linspace(0,1,n); w[-n:]=w[:n][::-1]; subprocess.run(["ffmpeg","-nostdin","-v","error","-y","-f","f32le","-ar",str(sr),"-ac","1","-i","-","-ac","1","-b:a",br,"-map_metadata","-1",H+nm],input=(x*w).astype("f4").tobytes(),check=True)
def slow(x):
    n=len(x); m=int(n*44100/F); S=np.fft.rfft(x); Y=np.zeros(m//2+1,complex); Y[:len(S)]=S; return np.fft.irfft(Y,m)*m/n
k=int(600*F); n=int(10*F)
save("as-in-the-video-10m00.mp3",X[600*44100:610*44100]/32768,44100,"48k"); save("sound-A-separated-10m00.mp3",slow(A[k:k+n])*.48,44100,"48k"); save("sound-B-separated-10m00.mp3",slow(B[k:k+n])*.48,44100,"48k")
a=84270+20*48000; save("sound-A-separated-unslowed.mp3",A[a:a+15*48000]*.48,48000); b=60*48000; save("sound-B-separated-unslowed.mp3",B[b:b+15*48000]*.48,48000)
