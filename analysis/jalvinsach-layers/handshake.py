"""C and D against the handshake, tick by tick, at 48,000 a second, only where the sign of C or D is certain (sum -2 or 2).  python -B handshake.py WORK > handshake.txt"""
import os,sys,subprocess,numpy as np
W=sys.argv[1]+"/"; P=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))+"/"; r=np.load(W+"r.npy").astype(float); S=48000
def ref(rate): z=np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-i",P+"one-offs/second-channel/ZUFCHO-VVUJIxHRHUU.webm","-af","pan=mono|c0=c1,aresample=%d"%rate,"-f","f32le","-"],capture_output=True).stdout,"f4").astype(float); return z[int(2.71*rate):int(3.89*rate)]
def test(nm,a,b,rate=S,back=False,show=True):
    h=ref(rate); h=h[::-1] if back else h; k=np.abs(r[a:b])==2; s=np.where(k,r[a:b]/2,0); n=b-a; o=[]
    hp=np.pad(h,(n,n)); 
    from scipy.signal import fftconvolve
    c=fftconvolve(hp,s[::-1],"valid"); e=fftconvolve(hp**2,k[::-1].astype(float),"valid"); q=c/np.sqrt(np.maximum(e,.2*e.max())*k.sum()); i=int(q.argmax()); g=np.sign(hp[i:i+n]); u=k&(np.abs(hp[i:i+n])>.3)
    if show: print("%-9s %6d ticks a second%s: likeness on certain ticks %.3f at %.5f s of the handshake; same side of the middle %.1f%% of %d ticks; next peak %.3f"%(nm,rate,", backwards" if back else "",q[i],(i-n)/rate-.1,100*np.mean(g[u]==s[u]) if u.any() else 0,u.sum(),np.r_[q[:max(0,i-200)],q[i+200:]].max()))
    return i,s,k,hp
if __name__=="__main__":
    for nm,a,b in (("C, start",930,23789),("D, end",7748959,7772512)):
        test(nm,a,b); test(nm,a,b,back=True); test(nm,a,b,44100)
        i,s,k,hp=test(nm,a,b,show=False); n=b-a      # by stretches of 1,000 ticks, and the exact edges
        print("   by 2,000 ticks:"," ".join("%.2f"%(np.sum(s[j:j+2000]*hp[i+j:i+j+2000])/np.sqrt(np.sum(k[j:j+2000])*np.sum(hp[i+j:i+j+2000]**2*k[j:j+2000])+1e-9)) for j in range(0,n-1999,2000)))
        print("   the part played: %.4f to %.4f s of the handshake (0 = 2.81 s of ZUFCHO)"%((i-n)/S-.1,(i-n+n)/S-.1))
