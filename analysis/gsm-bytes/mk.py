"""makes the test sounds. PY -I -B mk.py WORK : WORK/{program,unreal,jpeg}.bin -> .npz (y: coded copy, s: truth)"""
import sys,io,os,subprocess,numpy as np,soundfile as sf
W=sys.argv[1]
def code(x,br="94k"):
    p=W+"/t.m4a"; sf.write(W+"/t.wav",x.astype(np.float32),44100,subtype="FLOAT")
    subprocess.run(["ffmpeg","-nostdin","-v","error","-y","-i",W+"/t.wav","-c:a","aac","-b:a",br,"-cutoff","16000","-ac","1",p],check=True)
    r=subprocess.run(["ffprobe","-v","error","-show_entries","stream=bit_rate","-of","csv=p=0",p],stdout=subprocess.PIPE,text=True).stdout.strip()
    y=np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-i",p,"-f","f32le","-"],stdout=subprocess.PIPE).stdout,"<f4").astype(float)
    n=min(len(x),len(y)); m=1<<20; m=max(m,2*n); c=np.fft.irfft(np.fft.rfft(y[:n],m)*np.conj(np.fft.rfft(x[:n],m)),m); k=int(c.argmax()); k=k-m if k>m//2 else k
    y=np.roll(np.pad(y,(0,4096)),-k)[:len(x)]; return y,k,r
if __name__=="__main__":
    for nm in ("program","unreal","jpeg"):
        b=open(f"{W}/{nm}.bin","rb").read()[:170000]; b=b[:len(b)//33*33]; a=np.frombuffer(b,"u1").reshape(-1,33); A=np.flatnonzero(a[:,0]>>4==13)
        s=sf.read(io.BytesIO(b),format="RAW",subtype="GSM610",samplerate=8000,channels=1,dtype="int16")[0]; x=s/32768; y,k,r=code(x); g=(x@y)/(x@x); e=y-x
        print(nm,"blocks",len(a),"good",len(A),"delay",k,"bitrate",r,"gain %.4f"%g); np.savez(f"{W}/{nm}.npz",y=y,s=s,A=A,bytes=a)
