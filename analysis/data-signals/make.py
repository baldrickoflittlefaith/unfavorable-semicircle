"""Our own test signals, made from known text or bytes. python make.py OUTDIR -> 44,100 a second, one channel, float32 .npy at normal speed. Labelled 'ours' everywhere."""
import sys,numpy as np
R=44100;TX="THIS IS A TEST SIGNAL MADE BY THIS PROJECT, NUMBER 0123456789. THE QUICK BROWN FOX JUMPS OVER THE LAZY DOG. ";rng=np.random.default_rng(1)
def tones(seq):                                   # [(hz, seconds)], phase runs on
    e=np.cumsum([s for _,s in seq]);n=int(e[-1]*R);t=np.arange(n)/R;f=np.array([h for h,_ in seq],float)[np.minimum(np.searchsorted(e,t,"right"),len(seq)-1)];return np.sin(2*np.pi*np.cumsum(f)/R)*(f>0)
def uart(bs,mark,space,baud,n=8,stop=1.):
    q=[(mark,.4)]
    for b in bs:q+=[(space,1/baud)]+[((mark if b>>i&1 else space),1/baud) for i in range(n)]+[(mark,stop/baud)]
    return tones(q+[(mark,.3)])
def hdlc(frames,mark,space,baud,nrzi):
    bits=[];fl=[0,1,1,1,1,1,1,0]
    for fr in frames:
        c=0xFFFF;b=[(x>>i)&1 for x in fr for i in range(8)]
        for v in b:c=(c>>1)^0x8408 if (c^v)&1 else c>>1
        c^=0xFFFF;b+=[(c>>i)&1 for i in range(16)];o=[];k=0
        for v in b:
            o.append(v);k=k+1 if v else 0
            if k==5:o.append(0);k=0
        bits+=fl*20+o+fl*3
    if nrzi:
        s=1;o=[]
        for v in bits:s=s if v else 1-s;o.append(s)
        bits=o
    return tones([(mark if v else space,1/baud) for v in bits])
def ita(t):
    L="\0E\nA SIU\rDRJNFCKTZLWHYPQOBG_MXV^";F="\0003\n- '87\r#4\a,!:(5+)2$6019?&_./;^";o=[31];sh=0
    for c in t:
        if c in L:
            if sh and c!=" ":o.append(31);sh=0
            o.append(L.index(c))
        elif c in F:
            if not sh:o.append(27);sh=1
            o.append(F.index(c))
    return o
def dtmf(d,on=.09,off=.07):
    K="123A456B789C*0#D";r=[697,770,852,941];c=[1209,1336,1477,1633];o=[]
    for x in d:
        i=K.index(x);t=np.arange(int(on*R))/R;o+=[.5*np.sin(2*np.pi*r[i//4]*t)+.5*np.sin(2*np.pi*c[i%4]*t),np.zeros(int(off*R))]
    return np.concatenate(o)
def morse(t,wpm=16,f=640):
    import det;M={v:k for k,v in det.MORSE.items()};u=1.2/wpm;q=[]
    for c in t:
        if c==" ":q.append((0,4*u));continue
        for s in M.get(c,""):q+=[(f,u if s=="." else 3*u),(0,u)]
        q.append((0,2*u))
    x=tones(q);k=int(.005*R);return np.convolve(x,np.ones(k)/k,"same") if 0 else x
def psk31(t,f=1100,baud=31.25):
    import det;V={v:k for k,v in det.VARI.items()};b="0"*40+"".join(V.get(c,"1")+"00" for c in t)+"1"*20;s=1;o=[]
    for v in b:s=s if v=="1" else -s;o.append(s)
    n=int(R/baud);o=np.array(o,float);e=np.empty(n*len(o));h=.5-.5*np.cos(np.pi*np.arange(n)/n);p=np.concatenate([[o[0]],o[:-1]])
    e=(p[:,None]*(1-h)+o[:,None]*h).ravel();return e*np.sin(2*np.pi*f*np.arange(len(e))/R)
def pulses(p):                                    # half waves, lengths in microseconds
    e=np.cumsum(p)*1e-6;t=np.arange(int(e[-1]*R))/R;return np.where(np.searchsorted(e,t,"right")%2,-1.,1.)
def spectrum():
    T=1/3.5;o=[]
    def blk(bs,lead):
        o.extend([2168*T]*lead+[667*T,735*T]);x=0
        for b in bs:x^=b
        for b in list(bs)+[x]:
            for i in range(7,-1,-1):o.extend([1710*T if b>>i&1 else 855*T]*2)
    blk([0,0]+list(b"test ours ")+[0,2,0,128,0,2],8063);o.extend([1000.]*2);blk([255]+[int(v) for v in rng.integers(0,256,512)],3223);return pulses(o)
def commodore():
    S,M,L=176.,256.,336.;o=[S]*2*3000
    def by(b):
        o.extend([L,L,M,M]);p=1
        for i in range(8):v=b>>i&1;p^=v;o.extend([M,M,S,S] if v else [S,S,M,M])
        o.extend([M,M,S,S] if p else [S,S,M,M])
    for cd in(range(0x89,0x80,-1),range(9,0,-1)):
        d=[3,1,8,0,16]+list(b"TEST SIGNAL OURS")+[32]*171;x=0
        for v in d:x^=v
        for v in list(cd)+d+[x]:by(v)
        o.extend([L,L]+[S]*2*79)
    return pulses(o)
def sstv(mode="martin"):
    q=[(1900,.3),(1200,.01),(1900,.3),(1200,.03)];v=44;p=0
    for i in range(7):q.append((1100 if v>>i&1 else 1300,.03));p^=v>>i&1
    q+=[(1100 if p else 1300,.03),(1200,.03)]
    for y in range(60):
        q+=[(1200,.004862),(1500,.000572)]
        for c in range(3):
            q+=[(1500+800*(.5+.5*np.sin(x/9.+c+y/7.)),.146432/80) for x in range(80)]+[(1500,.000572)]
    return tones(q)
def hffax(lines=50):
    q=[(1500 if i%2 else 2300,1/600) for i in range(3000)];
    for y in range(lines):q+=[(2300,.025)]+[(2300 if (np.sin(x/11.)+np.sin((x+y)/17.)+np.sin(y/5.))>0 else 1500,.475/300) for x in range(300)]
    return tones(q)
def mfsk(n=400,step=15.625,baud=15.625,m=16,f=1000):return tones([(f+step*k,1/baud) for k in rng.integers(0,m,n)])
def qam(carrier,baud,sec=16,kind="qpsk",ro=.25):
    from scipy.signal import fftconvolve
    n=int(sec*baud);pts=np.array([1,1j,-1,-1j]) if kind=="qpsk" else np.array([a+1j*b for a in(-3,-1,1,3) for b in(-3,-1,1,3)])/3;s=pts[rng.integers(0,len(pts),n)];N=int(sec*R);x=np.zeros(N+1,complex);x[np.minimum(N,np.round(np.arange(n)*R/baud).astype(int))]=s
    t=np.arange(-8*int(R/baud),8*int(R/baud)+1)*baud/R+1e-6;h=np.sinc(t)*np.cos(np.pi*ro*t)/(1-(2*ro*t)**2);y=fftconvolve(x,h,"same");return (y*np.exp(2j*np.pi*carrier*np.arange(len(y))/R)).real
def all_():
    b=TX.encode()
    return {"touch tones":dtmf("0123456789*#ABCD5551"),"teletype 45 baud":uart(ita(TX),2125,2295,45.45,5,1.5),"modem 300 baud (Bell 103)":uart(b*3,1270,1070,300),"modem 1200 baud (Bell 202), start/stop":uart(b*6,1200,2200,1200),
     "fax frames 300 baud (V.21)":hdlc([[255,19,128,0,206,248]+list(range(20)),[255,200,1,2,3,4,5,6]]*2,1650,1850,300,0),"packet 1200 baud":hdlc([list(b)]*4,1200,2200,1200,1),"Morse 16 wpm":morse(TX),"PSK31":psk31(("This is a test signal made by this project. The quick brown fox jumps over the lazy dog. ")*1),
     "slow-scan TV (Martin 1)":sstv(),"weather fax":hffax(),"tape, Sinclair":spectrum(),"tape, Commodore":commodore(),"tape, Kansas City 300 baud":uart(b*2,2400,1200,300,8,2),"tape, 1200 baud (MSX)":uart(b*6,2400,1200,1200,8,2),
     "16 tones (MFSK16)":mfsk(),"8 tones, 6.25 a second (FT8-like)":mfsk(79*2,6.25,6.25,8,1200),"modem 1200 bit/s, 600 signs a second (V.22)":qam(1200,600,ro=.75),"modem or fax 9600 bit/s, 2400 signs a second (V.29, V.32)":qam(1800,2400,kind="16")}
def not_data():
    t=np.arange(20*R)/R;n=len(t);w=rng.standard_normal(n);f=np.array([220,247,262,294,330,349,392,440,494,523]);mel=[(float(v),.2) for v in f[rng.integers(0,10,100)]];ch=sum(np.sin(2*np.pi*a*t+b) for a,b in((262,0),(330,1),(392,2)))
    lp=np.tile(w[:R//2],40);am=np.sin(2*np.pi*440*t)*(1+np.sign(np.sin(2*np.pi*4*t)))/2;pink=np.fft.irfft(np.fft.rfft(w)/np.sqrt(np.arange(n//2+1)+1));bits=np.repeat(rng.integers(0,2,20*5512),8)*2.-1;by=np.repeat(rng.integers(0,256,20*5512//1+1),8)[:n]/128.-1
    sweep=np.sin(2*np.pi*(200*t+90*t*t));tri=[(440. if i%2 else 554.,.125) for i in range(160)]
    return {"white noise":w,"pink noise":pink,"melody, one note at a time":tones(mel),"chord":ch,"half second of noise, looped":lp,"tone switched 4 times a second":am,"square wave 187 Hz":np.sign(np.sin(2*np.pi*187*t)),"random bits held 8 samples":bits,"random bytes held 8 samples":by,"sliding tone":sweep,"two notes in turn":tones(tri),"notes on a rhythm":tones([(float(f[rng.integers(0,10)]) if rng.random()<.7 else 0.,.15) for _ in range(130)])}
if __name__=="__main__":
    import os
    os.makedirs(sys.argv[1],exist_ok=True)
    for pre,d in(("ours",all_()),("not",not_data())):
        for k,x in d.items():np.save(f"{sys.argv[1]}/{pre}__{k.replace('/','-').replace(' ','_')}.npy",(x/np.abs(x).max()*.5).astype(np.float32));print(pre,k,round(len(x)/R,1))
