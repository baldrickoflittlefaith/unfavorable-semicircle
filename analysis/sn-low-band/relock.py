"""Step 5. The edge of RELOCK by quiet-text/edge.py, unchanged, beside random values at the known rate. python -B relock.py"""
from lib import *; sys.path.insert(0,str(P/"analysis/quiet-text")); import edge; from scipy.signal import resample_poly
RS=pathlib.Path(__file__).resolve().parents[2]/"work/relock-inside/restored.f32"; R=2773.; rng=np.random.default_rng(5); rel=glob.glob(str(P/"**/RELOCK-9pV9mwnaeVA.webm"),recursive=True)[0]
def run(tag,x,every=1):                                                       # x at 44,100
    y=resample_poly(x.astype(float),32,147); E=[]; n=0
    for t in range(0,len(y)-edge.N+1,edge.N*every):
        n+=1; dr,fl=edge.edges(y[t:t+edge.N]); 
        a=np.where(fl<=edge.FLAT,dr,-99); 
        if a.max()>=edge.DROP: E.append(edge.E[a.argmax()])
    print("%-62s stretches %3d with an edge %3d  middle %s Hz  range %s"%(tag,n,len(E),"%.0f"%np.median(E) if E else "-","%.0f-%.0f"%(min(E),max(E)) if E else "-"),flush=True)
def stream(f,a,b,raw=False):
    if raw: return np.fromfile(f,"<f4",count=(b-a)*SR*2,offset=a*SR*8).reshape(-1,2)
    return np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-threads","1","-ss",str(a),"-t",str(b-a),"-i",f,"-map","0:a:0","-ac","2","-ar",str(SR),"-f","f32le","-"],stdin=subprocess.DEVNULL,capture_output=True,check=True).stdout,"<f4").reshape(-1,2)
def cut(x):                                                                    # 61 silences a second put in, a sixth of the period
    p=SR/61; s=p/6; k=int(len(x)/(p-s)); o=np.zeros(int(k*p)+1)
    for i in range(k): a=int(round(i*(p-s))); b=int(round((i+1)*(p-s))); q=int(round(i*p+s)); m=min(b-a,len(o)-q); o[q:q+m]=x[a:a+m]
    return o
if __name__=="__main__":
    run("RELOCK as posted, left, 0-1,640 s",stream(rel,0,1640)[:,0])
    if RS.exists(): run("RELOCK, silences taken out, left, 0-1,240 s",stream(RS,0,1240,True)[:,0])
    else: print("restored.f32 is not there any more")
    n=200*SR; f=np.fft.rfftfreq(n,1/SR); v=rng.integers(0,256,int(200*R)+4)/128.-1; h=v[(np.arange(n)/SR*R).astype(int)]; F=np.fft.rfft(h)
    for c in (.86,.90,.95,1.0):
        x=np.fft.irfft(F*(f<c*R/2),n)*.2; run("MADE BY US random values 2,773/s, low-pass at %.2f of half (%.0f Hz)"%(c,c*R/2),x); run("  the same with the 61 cuts",cut(x))
        run("  the same with the 61 cuts and noise 17 dB lower",(lambda y:y+rng.normal(0,1,len(y))*x.std()*10**(-17/20)*(SR/2/(R/2))**.5)(cut(x)))
