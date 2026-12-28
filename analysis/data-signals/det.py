"""Detectors for standard data signals, free of speed within half an octave. analyse(y, R): y = one channel, as if sampled R times a second at normal speed (R = 11025, 5512.5 or 2756.25).
Returns a list of (kind, 'HIT' or 'lead', score, details). A HIT is a decoded message that passes a check of its own (see CHECKS.txt)."""
import numpy as np
import scipy.fft as sf
DBG=[]
LO,HI=0.68,1.47                                   # speeds that one pass must cover
def runs(b):
    d=np.flatnonzero(np.diff(np.concatenate([[0],np.asarray(b).astype(int),[0]]))); return d[::2],d[1::2]
def crc_ok(bits):                                 # X.25 frame check over the whole frame, least significant bit first
    c=0xFFFF
    for b in bits: c=(c>>1)^0x8408 if (c^b)&1 else c>>1
    return c==0xF0B8
MORSE={v:k for k,v in dict(A='.-',B='-...',C='-.-.',D='-..',E='.',F='..-.',G='--.',H='....',I='..',J='.---',K='-.-',L='.-..',M='--',N='-.',O='---',P='.--.',Q='--.-',R='.-.',S='...',T='-',U='..-',V='...-',W='.--',X='-..-',Y='-.--',Z='--..').items()}
MORSE.update({'-----':'0','.----':'1','..---':'2','...--':'3','....-':'4','.....':'5','-....':'6','--...':'7','---..':'8','----.':'9','.-.-.-':'.','--..--':',','..--..':'?','-..-.':'/','---...':':','-....-':'-','-...-':'=','.-.-.':'+','.----.':"'",'-.--.':'(','-.--.-':')','.--.-.':'@'})
VARI={'1':' ','11101':'\n','11111':'\r','1011':'a','1011111':'b','101111':'c','101101':'d','11':'e','111101':'f','1011011':'g','101011':'h','1101':'i','111101011':'j','10111111':'k','11011':'l','111011':'m','1111':'n','111':'o','111111':'p','110111111':'q','10101':'r','10111':'s','101':'t','110111':'u','1111011':'v','1101011':'w','11011111':'x','1011101':'y','111010101':'z','1010111':'.','1110101':',','110101':'-',
 '1111101':'A','11101011':'B','10101101':'C','10110101':'D','1110111':'E','11011011':'F','11111101':'G','101010101':'H','1111111':'I','111111101':'J','101111101':'K','11010111':'L','10111011':'M','11011101':'N','10101011':'O','11010101':'P','111011101':'Q','10101111':'R','1101111':'S','1101101':'T','101010111':'U','110110101':'V','101011101':'W','101110101':'X','101111011':'Y','1010101101':'Z'}
ITA=("\0E\nA SIU\rDRJNFCKTZLWHYPQOBG_MXV^","\0003\n- '87\r#4\a,!:(5+)2$6019?&_./;^")
SSTV={"Martin 1":446.446,"Martin 2":226.798,"Scottie 1":428.22,"Scottie 2":277.692,"Scottie DX":1050.3,"Robot 36":150,"Robot 72":300,"PD50":388.16,"PD90":703.04,"PD120":508.48,"PD160":804.416,"PD180":754.24,"PD240":1000.,"PD290":937.28,"BW8":66.9}
class S:                                          # spectrum of the block, and bands cut from it
    def __init__(s,y,R):
        s.n=len(y);s.R=R;s.X=sf.rfft(np.asarray(y,np.float32));s.df=R/s.n;s.T=s.n/R
        k=max(1,int(round(10/s.df)));m=len(s.X)//k;q=s.X[:m*k];s.p=(q.real**2+q.imag**2).reshape(m,k).sum(1).astype(float);s.pf=(np.arange(m)+.5)*k*s.df;s.p[s.pf<110]=0;s.p[s.pf>min(5200,R*.48)]=0
    def band(s,a,b,over=4):                       # analytic signal of a..b Hz, moved down by a; returns z, rate
        i=max(1,int(a/s.df));j=min(len(s.X)-1,int(b/s.df));w=j-i;m=sf.next_fast_len(int(w*(over if b-a<1500 or over<4 else 2.5)));q=s.X[i:j].copy();t=max(2,w//16);h=.5-.5*np.cos(np.pi*np.arange(t)/t);q[:t]*=h;q[-t:]*=h[::-1]
        z=np.zeros(m,np.complex64);z[:w]=q; return sf.ifft(z,overwrite_x=True)*np.float32(2*m/s.n),m/s.T,i*s.df
def bands(s):
    p=s.p;tot=p.sum()
    if tot<=0:return []
    out=[];c=np.cumsum(p)/tot;a,b=np.searchsorted(c,.02),np.searchsorted(c,.98);out.append((s.pf[a],s.pf[min(b,len(p)-1)]))
    q=np.convolve(p,np.ones(9)/9,"same");q0=q.copy()
    for _ in range(3):
        k=int(q.argmax())
        if q[k]<q0.max()*.01:break
        lo=hi=k
        while lo>0 and q0[lo-1]>q0[k]*.03:lo-=1
        while hi<len(q)-1 and q0[hi+1]>q0[k]*.03:hi+=1
        out.append((s.pf[lo],s.pf[hi]));q[max(0,lo-3):hi+4]=0
    o2=sorted(out[1:])
    out+=[(u[0],v[1]) for u,v in zip(o2[:-1],o2[1:]) if v[1]>u[1]]
    r=[]
    for a,b in out:
        if b-a>3600:continue
        if not any(abs(a-c)+abs(b-d)<.15*(b-a)+30 for c,d in r):r.append((a,b))
    return r
def steady(z,r):                                  # part of each half second in which the loudness is nearly constant
    e=np.abs(z);w=max(8,int(r*.5));m=len(e)//w;e=e[:m*w].reshape(m,w);md=e.mean(1,keepdims=True)+1e-12
    g=(np.abs(e-md*np.float32(1.02))<md*np.float32(.47)).mean(1);lv=md[:,0];g[lv<.08*lv.max()]=0;return g,w
def clock(L):                                     # best beat for a list of run lengths: (score, beat)
    L=np.asarray(L);
    if len(L)<30:return 0,0
    b=np.percentile(L,8);T=b*np.exp(np.linspace(np.log(.35),np.log(1.5),240));K=L[L<12*b]
    c=np.cos(2*np.pi*K[None]/T[:,None]).mean(1)*(1-.1*(np.median(K)/T<1));
    # prefer the longest beat that does nearly as well (every divisor of a beat fits too)
    ok=np.flatnonzero(c>c.max()-.08);k=ok[-1];k=max(range(max(0,k-6),min(240,k+7)),key=lambda i:c[i]);return float(c[k]),float(T[k])
class Wave:                                       # two-level wave as edges
    def __init__(s,t,st):s.t=t;s.st=st            # state after edge i is st[i]
    def at(s,x):i=np.searchsorted(s.t,x)-1;return s.st[np.clip(i,0,len(s.st)-1)]
def uart(w,T,n,par,inv,stop=1):
    st=w.st^inv;E=w.t[(st==0)];good=[];i=0;t=-1;row=top=0;N=n+(par!='N')
    while True:
        i=np.searchsorted(E,t)
        if i>=len(E):break
        t0=E[i];q=w.at(t0+(np.arange(N+2)+.5)*T)^inv
        if t0+(N+2)*T>w.t[-1]:break
        ok=q[0]==0 and q[N+1]==1
        if ok and stop==2:ok=(w.at(t0+(N+2.4)*T)^inv)==1
        if ok and par!='N':ok=(q[1:N+1].sum()&1)==(par=='O')
        if ok:good.append((t0,int((q[1:n+1]<<np.arange(n)).sum()),1));t=t0+(N+1+.55)*T
        else:good.append((t0,-1,0));t=t0+.6*T
        row=row+1 if ok else 0;top=max(top,row)
        if len(good)==80 and top<12:break          # no sign of characters: stop early
    return good
def best_stretch(g):                              # longest stretch with 95 % right characters
    if len(g)<20:return None
    k=np.array([a[2] for a in g]);best=(0,0,0);c=np.concatenate([[0],np.cumsum(k*20-19)])
    m=np.minimum.accumulate(c);
    for j in range(len(k),19,-1):
        i=np.searchsorted(-m[:j],-c[j]);
        if j-i>best[0]:best=(j-i,i,j)
        if j<best[0]:break
    return best if best[0]>=20 else None
def sure(g,n):                                    # are the right stop bits more than chance, given how often the line is 'up' anyway
    c=np.array([v[1] for v in g if v[2]]);bits=(c[:,None]>>np.arange(n))&1;p0=min(.97,max(bits.mean(),bits[:,-2:].mean()*.9,.3));ok=len(c);bad=len(g)-ok;_,m=np.unique(c,return_counts=True)
    two=bits[:,1:]+bits[:,:-1]                  # single pulses of one side only are no message
    if (two==0).mean()<.06 or (two==2).mean()<.06:return False
    pr=m/ok;return ok*np.log(.97/p0)+bad*np.log(.03/(1-p0))>14 and -(pr*np.log2(pr)).sum()>2.5
def loops(c):                                     # does a row of characters only repeat itself (three times or more)
    c=np.asarray(c);n=len(c);return any((c[p:]==c[:-p]).mean()>.9 for p in range(1,n//3+1))
def fsk(z,r,f0,g,w,out,tag):
    for a,b in zip(*runs(g>.8)):
        if (b-a)*w/r<.6:continue
        x=z[a*w:b*w];f=np.angle(x[1:]*np.conj(x[:-1]))*r/2/np.pi%r;f=np.convolve(f,[.25,.5,.25],"same")
        lo,hi=np.percentile(f,[8,92]);
        for _ in range(8):
            m=(lo+hi)/2;u=f>m
            if u.all() or not u.any():break
            lo,hi=np.median(f[~u]),np.median(f[u])
        D=hi-lo
        if D<25:continue
        kk=int(.4/D*r)
        if kk>1:f=np.convolve(f,np.ones(kk)/kk,'same')
        near=((np.abs(f-lo)<.3*D)|(np.abs(f-hi)<.3*D)).mean()
        if near<.6:continue
        m=(lo+hi)/2;x=np.where(f>m+.12*D,1,np.where(f<m-.12*D,0,-1));i=np.maximum.accumulate(np.where(x>=0,np.arange(len(x)),0));s=(x[i]==1).astype(int);k=np.flatnonzero(np.diff(s));
        if len(k)<30:continue
        t=(k+np.clip((m+(2*s[k+1]-1)*.12*D-f[k])/(f[k+1]-f[k]+1e-9),0,1))/r;st=s[k+1];L=np.diff(t);keep=np.concatenate([[1],L>.15*np.median(L)]).astype(bool)
        if (~keep).sum()>.3*len(keep):continue
        if (~keep).any():                          # drop glitches
            bad=np.flatnonzero(~keep);kk=np.ones(len(t),bool);kk[bad]=0;kk[bad-1]=0;t,st=t[kk],st[kk];q=np.concatenate([[True],np.diff(st)!=0]);t,st=t[q],st[q];L=np.diff(t)
        if len(L)<30:continue
        q,T=clock(L[:3000]);A,B=f0+lo,f0+hi
        if not T or T*D<.45 or T*A<.7:continue
        info=f"{A:.1f}/{B:.1f} Hz, {1/T if T else 0:.2f} baud, clock {q:.2f}, {len(L)} runs, {tag}"
        def even(L,T1):                            # even out runs whose edges come early or late for one of the two tones
            LL=L.copy()
            for _ in range(6):
                n0=np.round(LL/T1);u=(n0>0)&(n0<9);v=st[:-1]==1;rs=LL-n0*T1
                if (u&v).sum()<5 or (u&~v).sum()<5:break
                de=(np.median(rs[u&v])-np.median(rs[u&~v]))/2;LL=np.where(v,LL-de,LL+de);T1=LL[u].sum()/max(1,n0[u].sum())
            return LL,T1
        L2=t[2:3000]-t[:-2][:2998];b2=np.percentile(L2,8);TT=b2*np.exp(np.linspace(np.log(.12),np.log(.8),240));K=L2[L2<14*b2];c2=np.cos(2*np.pi*K[None]/TT[:,None]).mean(1);k2=[i for i in range(1,239) if c2[i]>=c2[i-1] and c2[i]>=c2[i+1]];k2=sorted(k2,key=lambda i:-c2[i])[:3]
        syncs=[(L,T)]+[even(L,v) for v in [T]+[TT[i] for i in k2 if TT[i]*D>.45]]
        if any(o[1]=='HIT' and o[0] in('start/stop','HDLC') and abs(o[4]/A-1)<.05 for o in out if len(o)>4) or sum(len(o)>4 for o in out)>=40:return
        W=Wave(t,st);hit=0;n_out=len(out)
        if q>.6:out.append(("tone pair","lead",round(q,2),info+f", near {near:.2f}"))
        W2=Wave(t[:1500],st[:1500])
        if q>.4 and sum(len(o)>4 and abs(o[4]/A-1)<.03 for o in out[:n_out])<2:
            best=None
            for d in [m2*(1+v)-1 for m2 in(1,2,3,.5) for v in(-.02,-.01,0,.01,.02)]:
                for n,par,sp in((5,'N',1),(7,'E',1),(7,'O',1),(8,'N',1),(8,'N',2),(8,'E',1),(8,'O',1)):
                    for inv in(0,1):
                        g2=uart(W2,T*(1+d),n,par,inv,sp);bs=best_stretch(g2)
                        if bs and len({c[1] for c in g2[bs[1]:bs[2]]})>=8 and sure(g2[bs[1]:bs[2]],n):
                            sc=sum(c[2] for c in g2[bs[1]:bs[2]])*(n+1+(par!='N')+sp*.5)
                            if best is None or sc>best[0]:best=(sc,n,par,sp,inv,g2[bs[1]:bs[2]])
            if best:
                _,n,par,sp,inv,g2=best;ch=[c[1] for c in g2 if c[2]];wr=len(g2)-len(ch)
                if n==5:
                    sh=0;tx=""
                    for c in ch:
                        if c==27:sh=1
                        elif c==31:sh=0
                        else:tx+=ITA[sh][c]
                else:tx=bytes(c&127 if n==7 else c for c in ch).decode("latin1")
                out.append(("start/stop","lead" if loops(ch) else "HIT",len(ch),info+f", {n}{par}{sp} inv{inv}, wrong {wr}, distinct {len(set(ch))}: "+repr(tx[:300])));hit=1
        # synchronous bits
        if q>.4 or (len(k2) and c2[k2[0]]>.5):
            for LL,T2 in syncs:
                nb=np.maximum(1,np.round(LL/T2).astype(int));bits=np.repeat(st[:-1],np.minimum(nb,40));res=set()
                for nm,bb in(("plain",bits),("plain, inverted",1-bits),("change = 0",1-(np.diff(bits)!=0))):
                    s1="".join(map(str,bb))
                    fr=s1.split("01111110")
                    for v in fr[1:-1]:
                        v=v.replace("111110","11111")
                        if len(v)>=32 and len(v)%8==0 and len(v)<4000 and crc_ok(map(int,v)):res.add((nm,"".join("%02x"%int(v[i:i+8][::-1],2) for i in range(0,len(v),8))))
                    mid2=(A+B)/2*T2;k=[];p=-1 if min(abs(mid2/3.6-1),abs(mid2/5.833-1))>.07 or abs(D*T2/.667-1)>.2 else s1.find("11111111110000001111")
                    while p>=0:k.append(p);p=s1.find("11111111110000001111",p+1)
                    if len(k)>1:
                        for u,v in zip(k[:-1],k[1:]):
                            if 30<v-u<300 and s1[u:v]==s1[v:v+(v-u)][:v-u] and all(s1[o2]=='0' and s1[o2+9]=='1' for o2 in range(u+20,v-9,10)):out.append(("modem start message (V.8)","HIT",v-u,info+f", {nm}, same {v-u} bits twice"));hit=1;break
                if res and (len(res)>1 or max(len(h) for _,h in res)>=14):
                    for nm,h in list(res)[:4]:out.append(("HDLC","HIT",len(h)//2,info+f", {nm}, {len(res)} frames with right checksum, one of {len(h)//2} bytes"))
                    break
        out[n_out:]=[o+(A,) for o in out[n_out:]]
        if len(out)==n_out:out.append(('tried','lead',0,'',A))
def manytones(z,r,f0,g,w,out,tag):               # one tone at a time out of many on an even ladder, at an even beat (MFSK16, FT8 and the like)
    if (g>.8).mean()<.3:return
    for sm in(.012,.05):
        k=max(1,int(r*sm));q=z[1:]*np.conj(z[:-1]);f=np.angle(np.convolve(q,np.ones(k)/k,"same"))*r/2/np.pi%r;h=max(1,k);d=np.abs(f[h:]-f[:-h]);lim=max(4,.25*np.median(np.abs(f-np.median(f))))
        a,b=runs(d>lim);a,b=a[(b-a)>=2],b[(b-a)>=2]
        if len(a)<40:continue
        t=(a+b+h)/2/r;L=np.diff(t);b8=np.percentile(L,8);T=b8*np.exp(np.linspace(np.log(.45),np.log(1.4),200));K=L[L<10*b8];c=np.cos(2*np.pi*K[None]/T[:,None]).mean(1);i=int(c.argmax());T=T[i]
        lv=np.array([np.median(f[int(u*r+.2*T*r):int(v*r-.2*T*r)+1]) for u,v in zip(t[:-1],t[1:]) if v-u>.6*T]);
        if len(lv)<30:continue
        sp=np.linspace(max(3,.5/T),2.5/T,400);z2=np.abs(np.exp(2j*np.pi*lv[None]/sp[:,None]).mean(1));j=int(z2.argmax());n=len(set(np.round((lv-lv.min())/sp[j]).astype(int).tolist()))
        if c[i]>.7 and z2[j]>.7 and n>=5:out.append(("many tones","lead",round(float(c[i]*z2[j]),2),f"{len(lv)} tones on {n} steps of {sp[j]:.2f} Hz, {1/T:.2f} a second, clock {c[i]:.2f}, ladder {z2[j]:.2f}, {tag}"));return
def sstv(z,r,f0,g,w,out,tag):
    if (g>.75).mean()<.4:return
    f=f0+np.angle(z[1:]*np.conj(z[:-1]))*r/2/np.pi%r;k=max(1,int(r*.0012));f=np.convolve(f,np.ones(k)/k,"same");e=np.abs(z[1:]);on=e>.3*np.median(e)
    if on.sum()<100:return
    best=None
    for q in np.exp(np.arange(np.log(LO),np.log(HI),.03)):
        v=1200*q
        if ((f[on]>v*1.17)&(f[on]<v*2.05)).mean()<.7:continue
        a,b=runs((f<v*1.12)&(f>v*.85)&on);d=(b-a)/r*q;ok=(d>.003)&(d<.03);a,b=a[ok],b[ok]
        if len(a)<11:continue
        t=(a+b)/2/r;D=np.diff(t);
        for T in {round(float(np.median(D)),5),round(float(np.percentile(D,30)),5)}:
            if T<=0:continue
            h=np.abs(D/T-1)<.03;T2=np.median(D[h]) if h.any() else T;h=np.abs(D/T2-1)<.015;x,y=runs(h)
            if not len(x):continue
            i=int((y-x).argmax());c=y[i]-x[i]
            if c>=10:
                fs=np.median([np.median(f[u+(o-u)//4:o-(o-u)//4+1]) for u,o in zip(a[x[i]:y[i]],b[x[i]:y[i]])]);T3=(t[y[i]]-t[x[i]])/c;pr=T3*fs/1.2;m,l=min(((abs(pr/v2-1),n2) for n2,v2 in SSTV.items()))
                if best is None or c>best[0]:best=(c,T3,fs,pr,m,l)
    if best:
        c,T,fs,pr,m,l=best;out.append(("slow-scan TV","HIT" if m<.02 else "lead",c,f"{c+1} line pulses in a row, {T*1000:.2f} ms, pulse {fs:.1f} Hz; at normal speed {pr:.2f} ms = {l} within {100*m:.2f} %, speed {fs/1200:.3f}, {tag}"))
def fmrows(z,r,f0,g,w,out,tag):                   # picture sent as pitch, no line pulse (weather fax): lines alike at one period
    if (g>.75).mean()<.6:return
    f=np.angle(z[1:]*np.conj(z[:-1]))*r/2/np.pi%r;k=max(1,int(r*.004));
    if len(f)<r*5:return
    f=f[:len(f)//k*k].reshape(-1,k).mean(1);rr=r/k;f=f-np.convolve(f,np.ones(int(rr*4)|1)/(int(rr*4)|1),"same");n=len(f);lo,hi=np.percentile(f,[5,95])
    if hi-lo<150 or n<int(rr*2):return
    ac=np.fft.irfft(np.abs(np.fft.rfft(f,2*n))**2)[:n];ac/=ac[0]+1e-9;a,b=int(rr*.3),int(rr*.8);k=a+int(ac[a:b].argmax());s=min(ac[k],ac[min(n-1,2*k)-2:2*k+3].max())
    if s>.35:out.append(("picture by pitch","lead",round(float(s),2),f"line {k/rr*1000:.0f} ms, pitch range {f0+0:.0f}+ {hi-lo:.0f} Hz, {tag}"))
def tapes(y,R,out):
    y=y-np.convolve(y,np.ones(int(R/60))/int(R/60),"same");s=np.signbit(y);k=np.flatnonzero(s[1:]!=s[:-1])
    if len(k)<300:return
    t=k+y[k]/(y[k]-y[k+1]);h=np.diff(t)/R*1e6      # microseconds at normal speed
    # home computer (Sinclair): long lead tone, two short pulses, then pairs; last byte = XOR of the others
    H=h;m=len(H)
    c1=np.convolve(H,np.ones(64)/64,"valid");
    if len(c1)>10:
        c2=np.convolve(H*H,np.ones(64)/64,"valid");sd=np.sqrt(np.maximum(0,c2-c1*c1))/c1
        for a,b in zip(*runs(sd<.12)):
            if b-a<150:continue
            e=b+63;P=np.median(H[a:b]);j=None
            if not 619*.65<P<619*1.55:continue
            for i in range(max(0,e-70),min(m-20,e+6)):
                if H[i]+H[i+1]<.85*P and H[i]<.55*P and H[i+1]<.55*P and H[i-1]>.75*P:j=i+2;break
            if j is None:continue
            q=H[j:j+2*8*70000];q=q[:len(q)//2*2].reshape(-1,2).sum(1);bad=np.flatnonzero((q<.5*P)|(q>2.1*P));q=q[:bad[0]] if len(bad) else q;nb=len(q)//8
            if nb<3:continue
            by=np.packbits((q[:nb*8]>1.18*P).astype(np.uint8));x=np.bitwise_xor.accumulate(by);z=np.flatnonzero(x[2:]==0)+3
            if nb>=19 and len(by)>=19 and by[0]==0 and x[18]==0 and by[1]<4:out.append(("tape, Sinclair","HIT",19,f"header block with right check byte, type {by[1]}, lead tone {1e6/2/P:.1f} Hz"))
            elif len(z) and x[-1]==0 and nb>10 and len(set(by.tolist()))>8:out.append(("tape, Sinclair","HIT",nb,f"block of {nb} bytes with right check byte, lead tone {1e6/2/P:.1f} Hz"))
            else:out.append(("tape, Sinclair","lead",nb,f"lead tone {1e6/2/P:.1f} Hz, two short pulses, {nb} bytes, check byte wrong or past the block"))
    # Commodore: full waves of 352, 512, 672 microseconds; byte = long+medium, 8 bits (short+medium = 0), odd parity bit
    for o in(0,1):
        p=(h[o:len(h)-1:2]+h[o+1::2][:len(h[o:len(h)-1:2])])
        for ph in(1,):
            u=np.median(p)
            if not 352*.6<u<700*1.6:continue
            for q in np.exp(np.arange(np.log(LO),np.log(HI),.06)):
                S,M,L=352/q,512/q,672/q;c=np.where(p<.75*S,9,np.where(p<(S+M)/2,0,np.where(p<(M+L)/2,1,np.where(p<1.3*L,2,9))))
                if (c==2).sum()<20:continue
                k=np.flatnonzero((c[:-1]==2)&(c[1:]==1));k=k[k+20<=len(c)]
                if len(k)<20:continue
                a=c[k[:,None]+2+np.arange(18)].reshape(-1,9,2);ok=((a.sum(2)==1)).all(1);bt=(a[:,:,0]==1);par=ok&(bt.sum(1)%2==1);v=(bt[:,:8]<<np.arange(8)).sum(1)
                x,y2=runs(par)
                if len(x):
                    i=int((y2-x).argmax());n=y2[i]-x[i]
                    if n>=20 and len(set(v[x[i]:y2[i]].tolist()))>=8:
                        vv=v[x[i]:y2[i]].tolist();cd=any(vv[j:j+9]==[b0-i2 for i2 in range(9)] for b0 in(0x89,9) for j in range(len(vv)))
                        out.append(("tape, Commodore","HIT",int(n),f"{n} bytes in a row with marker and right parity, countdown {'yes' if cd else 'no'}, near speed {q:.2f}"));return
    # any tape-like wave: whole waves of two lengths only
    p=h[:-1]+h[1:];d=np.log(p[(p>120)&(p<2500)])
    if len(d)>1000:
        H2,e=np.histogram(d,np.arange(4.7,7.9,.02));k=int(H2.argmax());near=lambda c:np.abs(d-c)<.06;c1=e[k]+.01;rest=d[np.abs(d-c1)>.25]
        if len(rest)>.05*len(d):
            H3,_=np.histogram(rest,e);c2=e[int(H3.argmax())]+.01;fr=(near(c1).mean()+near(c2).mean());ra=np.exp(abs(c1-c2))
            if fr>.6 and near(c2).mean()>.05:out.append(("waves of two lengths","lead",round(float(fr),2),f"{1e6/np.exp(max(c1,c2)):.0f} and {1e6/np.exp(min(c1,c2)):.0f} Hz, ratio {ra:.2f}"))
def varicode(bits):
    w=[v.strip("0") for v in bits.split("00")];return "".join(VARI.get(v,"#") for v in w if v)
def viterbi(A,B,ga,gb,iv):                              # code of QPSK31: 5 bits long, 1 in 2 out
    par=lambda v:bin(v).count("1")&1;C=np.full(16,99.);C[:]=0;P=[]
    ea=np.array([par(v&ga) for v in range(32)]);eb=np.array([par(v&gb) for v in range(32)])
    old=np.array([[n>>1,(n>>1)|8] for n in range(16)]);full=np.array([[((o<<1)|(n&1)) for o in old[n]] for n in range(16)])
    old=np.array([[(n>>1),(n>>1)+8] for n in range(16)])
    for a,b in zip(A,B):
        c=C[old]+(ea[full]!=a)+(eb[full]!=b);k=c.argmin(1);P.append(k);C=c.min(1);C-=C.min()
    n=int(C.argmin());o=[]
    for k in P[::-1]:o.append(n&1);n=old[n][k[n]]
    return "".join(str(v^iv) for v in o[::-1])
def keyed(s,out):                                 # one line: Morse, PSK31, answer tone
    p=s.p;q=p.copy()
    for _ in range(2):
        k=int(q.argmax());pw=p[max(0,k-6):k+7].sum()
        if pw<.02*p.sum() or pw<=0:break
        q[max(0,k-9):k+10]=0;fc=s.pf[k]
        z,r,f0=s.band(max(20,fc-90),fc+90,8);e=np.abs(z);nz=np.percentile(e,[10,50,90])
        # Morse
        kk=max(1,int(r*.008));es=np.convolve(e,np.ones(kk)/kk,"same");hi=np.percentile(es,92)
        if np.percentile(es,12)<.35*hi:
            u=np.zeros(len(es),bool);st=False
            up,dn=.55*hi,.42*hi;x=np.where(es>up,1,np.where(es<dn,0,-1));i=np.maximum.accumulate(np.where(x>=0,np.arange(len(x)),0));u=x[i]==1
            a,b=runs(u)
            if len(a)>=25:
                on=(b-a)/r;off=(a[1:]-b[:-1])/r;c=np.sqrt(np.percentile(on,20)*np.percentile(on,85));da=on>c
                if .1<da.mean()<.9 and 2.2<np.median(on[da])/np.median(on[~da])<4.2:
                    D=(np.median(on[~da])+np.median(on[da]))/4;tight=(np.abs(on[~da]/np.median(on[~da])-1)<.3).mean()*(1-da.mean())+(np.abs(on[da]/np.median(on[da])-1)<.2).mean()*da.mean()
                    so=off[off<2*D];D2=np.median(so) if len(so)>5 else D;tx="";code="";n=bad=0;gaps=np.append(off,99)
                    for dd,gp in zip(da,gaps):
                        code+="-" if dd else "."
                        if gp>2*D2:
                            c2=MORSE.get(code,"");n+=1;bad+=c2=="";tx+=c2 or "#";code=""
                            if gp>5*D2:tx+=" "
                    og=off/D2;gq=((np.abs(og-1)<.4)|(np.abs(og-3)<.9)|(og>5)).mean()
                    com=np.mean([c in "ETAOINSHRDLUCM0123456789" for c in tx if c!=" "]) if n else 0
                    if n>=8 and tight>.7:out.append(("Morse","HIT" if n>=15 and not loops([ord(v) for v in tx]) and bad<=.1*n and tight>.85 and gq>.8 and len(set(tx))>=8 else "lead",round(float(tight*gq),2),f"{fc:.0f} Hz, dot {D*1000:.0f} ms, {n} signs, {bad} unknown, lengths fit {tight:.2f}, gaps fit {gq:.2f}: {tx[:200]!r}"))
        # PSK31
        z2,r2,f2=s.band(max(20,fc-70),fc+70,8);e2=np.abs(z2)**2;w=len(e2);sp=np.abs(np.fft.rfft((e2-e2.mean())*np.hanning(w)));fr=np.arange(len(sp))*r2/w;i=(fr>31.25*LO)&(fr<31.25*HI);md=np.median(sp[i]);j=int(np.where(i,sp,0).argmax())
        if sp[j]>12*md:
            l=sp[j-1:j+2];bd=fr[j]+(.5*(l[0]-l[2])/(l[0]-2*l[1]+l[2]))*r2/w
            tt=np.arange(w)/r2;ok=e2>.05*np.percentile(e2,90);u,v=np.flatnonzero(ok)[[0,-1]];bs=bd+np.linspace(-.06,.06,41);E3=e2[u:v];t3=tt[u:v]
            if len(E3)<100:continue
            bd=bs[int(np.argmax([abs((E3*np.exp(-2j*np.pi*q3*t3)).sum()) for q3 in bs]))];ph=np.angle((E3*np.exp(-2j*np.pi*bd*t3)).sum());ts=np.arange(np.ceil(t3[0]*bd),t3[-1]*bd-1)/bd+((-ph/2/np.pi)%1)/bd
            y=np.interp(ts,tt,z2.real)+1j*np.interp(ts,tt,z2.imag);d=y[1:]*np.conj(y[:-1]);d=d[np.abs(d)>.1*np.median(np.abs(d))];dp=np.angle(d)
            if len(dp)<40:continue
            m2,m4=np.exp(2j*dp).mean(),np.exp(4j*dp).mean();co=abs(m2);inf=f"{fc:.0f} Hz, {bd:.3f} baud"
            if co>.75:
                dp=dp-np.angle(m2)/2;best=(0,0,"")
                for sg in(1,-1):
                    tx=varicode("".join("1" if sg*np.cos(v)>0 else "0" for v in dp));good=np.mean([v in " etaoinshrdlucmETAOINSRQC" for v in tx]) if tx else 0
                    if tx.count("#")<.12*len(tx) and good>.6 and len(tx)>best[0]:best=(len(tx),good,tx)
                n,good,tx=best
                if n>=25 and len(set(tx))>=8:out.append(("PSK31","HIT" if n>=40 and co>.9 else "lead",n,inf+f", two phases {co:.2f}, {n} signs, readable {good:.2f}: {tx[:200]!r}"))
                else:out.append(("two phases","lead",round(float(co),2),inf+f", line {sp[j]/md:.0f} times the rest"))
            elif abs(m4)>.7:
                g4=np.round((dp-np.angle(m4)/4)/(np.pi/2)).astype(int)%4;res=None
                for rot in range(4):
                    for sg in(1,-1):
                        q4=(sg*g4+rot)%4;A,B=np.array([0,0,1,1])[q4],np.array([0,1,1,0])[q4];C1,D1=q4>>1,q4&1
                        for A2,B2 in((A,B),(A^1,B),(A,B^1),(A^1,B^1),(C1,D1),(D1,C1),(C1^1,D1),(D1,C1^1)):
                            for g1,g2 in(("11001","10111"),("10011","11101")):
                                syn=(np.convolve(A2,[int(c) for c in g1])+np.convolve(B2,[int(c) for c in g2]))[8:-8]&1;f4=1-syn.mean()
                                if f4>.9 and (res is None or f4>res[0]):res=(f4,A2,B2,int(g2[::-1],2),int(g1[::-1],2))
                if res:
                    tx=max((varicode(viterbi(*res[1:],iv)) for iv in(0,1)),key=lambda t:len(t)-20*t.count("#"));out.append(("QPSK31","HIT" if res[0]>.95 and len(g4)>=100 and len(set(tx))>=8 else "lead",round(res[0],3),inf+f", four phases {abs(m4):.2f}, its error code right in {100*res[0]:.1f} % of {len(g4)} signs: {tx[:200]!r}"))
                else:out.append(("four phases","lead",round(float(abs(m4)),2),inf))
        # answer tone: a phase turn every 945 waves
        z3,r3,f3=s.band(max(20,fc-40),fc+40,8);dph=z3*np.abs(z3);L=int(r3*.06);a=z3[L:]*np.conj(z3[:-L]);ea=np.abs(z3);ok=(ea[L:]>.5*np.percentile(ea,90))&(ea[:-L]>.5*np.percentile(ea,90))
        if 2100*LO<fc<2100*HI and ok.mean()>.03:
            carr=np.angle(np.median(a[ok].real)+1j*np.median(a[ok].imag));v=np.cos(np.angle(a)-carr);x,y=runs((v<-.4)&ok);t=(x+y)/2/r3;le=(y-x)/r3;t=t[(le>.02)&(le<.09)]
            if len(t)>=3:
                fT=np.diff(t)*(fc);h=np.abs(fT/945-1)<.015;x,y=runs(h)
                if len(x) and (y-x).max()>=2:out.append(("answer tone with phase turns","HIT" if (y-x).max()>=3 else "lead",int((y-x).max()+1),f"{fc:.0f} Hz, {(y-x).max()+1} turns, every {np.median(fT[h]):.0f} waves (standard 945)"))
ROW=np.log([697,770,852,941]);COL=np.log([1209,1336,1477,1633]);KEY="123A456B789C*0#D"
def dtmf(y,R,out):
    W=int(R*.0464)//2*2;H=W//4;n=(len(y)-W)//H+1
    if n<20:return
    w0=np.hanning(W).astype(np.float32);G=sf.rfft(np.lib.stride_tricks.sliding_window_view(y,W)[::W//2]*w0,axis=1);G=G.real**2+G.imag**2;g0=int(697*LO*.95/(R/W));G[:,:int(120/(R/W))]=0;gt=G.sum(1)+1e-20;gr=np.arange(len(G));T3=np.zeros(len(G));mx=[]
    for _ in(0,1):
        k=G.argmax(1);mx.append(k)
        for d0 in(-2,-1,0,1,2):kk=np.clip(k+d0,0,G.shape[1]-1);T3+=G[gr,kk];G[gr,kk]=0
    if ((T3>.68*gt)&(np.minimum(*mx)>=g0)&(gt>1e-3*np.percentile(gt,95))).sum()<4:return
    X=np.lib.stride_tricks.sliding_window_view(y,W)[::H]*w0;Z=4*W;P=sf.rfft(X.astype(np.float32),Z);P=P.real**2+P.imag**2;df=R/Z;a,b=int(697*LO*.97/df),int(min(1633*HI*1.03,R*.48)/df);P[:,:int(120/df)]=0;tot=P.sum(1)+1e-20;w=int(26/df)
    rows=np.arange(n);cs=np.cumsum(np.pad(P,((0,0),(1,0))),1);pk=lambda k:(cs[rows,np.minimum(k+w+1,P.shape[1])]-cs[rows,np.maximum(k-w,0)])
    Q=P[:,a:b].copy();k1=Q.argmax(1);e1=pk(k1+a);col=np.arange(b-a)[None];Q[np.abs(col-k1[:,None])<w*1.5]=0;k2=Q.argmax(1);e2=pk(k2+a);lo=np.minimum(k1,k2)+a;hi=np.maximum(k1,k2)+a
    ok=(e1+e2>.72*tot)&(e2>.03*e1)&(tot>1e-3*np.percentile(tot,95));f1,f2=np.log(lo*df),np.log(hi*df);seg=[];i=0
    if ok.mean()<.02:return
    same=ok[1:]&ok[:-1]&(np.abs(np.diff(f1))<.012)&(np.abs(np.diff(f2))<.012)
    for a,b in zip(*runs(same)):
        if b-a>=2:seg.append((a*H/R,np.median(f1[a:b+1]),np.median(f2[a:b+1]),b-a+1))
    if len(seg)<4:return
    A=np.array(seg);sc=np.arange(np.log(LO),np.log(HI),.004);best=(0,)
    for s in sc:
        r=np.abs(A[:,1,None]-ROW-s);c=np.abs(A[:,2,None]-COL-s);h=(r.min(1)<.018)&(c.min(1)<.018)
        n1=int(h.sum());e1=float(r.min(1)[h].mean()+c.min(1)[h].mean()) if n1 else 9
        if n1>best[0] or (n1==best[0] and n1 and e1<best[-1]):best=(n1,s,h,r.argmin(1),c.argmin(1),e1)
    if best[0]<4:return
    n,s,h,r,c,er=best;d="".join(KEY[i*4+j] for i,j,g in zip(r,c,h) if g);dn=len(set(d));i=np.flatnonzero(h);fr=h[i[0]:i[-1]+1].mean();rr=len(set(r[h].tolist()));cc=len(set(c[h].tolist()))
    if dn>=3 and rr>=2 and cc>=2:out.append(("touch tones","HIT" if fr>=.8 else "lead",n,f"{n} digits, {dn} different, {fr:.2f} of the pairs between them fit, speed {np.exp(s):.3f}, mean error {100*er/2:.2f} %"))
RATES={"V.27 4800":(1800,1600),"V.27 2400":(1800,1200),"V.29":(1700,2400),"V.32/V.17":(1800,2400),"V.34 2800":(1680,2800),"V.34 3000":(1800,3000),"V.34 3200":(1829,3200),"V.34 3429":(1959,3429)}
def symbols(s,out):
    p=s.p;c=np.cumsum(p)/(p.sum()+1e-20);a,b=s.pf[np.searchsorted(c,.03)],s.pf[min(len(p)-1,np.searchsorted(c,.97))]
    if b-a<400:return
    z,r,f0=s.band(max(50,a-150),min(b+150,s.R*.48),2.2);e=np.abs(z)**2;w=int(r*.05);m=np.convolve(e,np.ones(w)/w,"same")+1e-3*e.mean()+1e-20;e=np.minimum(e/m,6);S2=np.abs(np.fft.rfft((e-e.mean())*np.hanning(len(e))));fr=np.arange(len(S2))*r/len(e);i=np.flatnonzero((fr>1100*LO)&(fr<min(3500*HI,r*.49)))
    if len(i)<100:return
    q=S2[i];w2=2*int(40/(fr[1]))+1;m0=len(q)//w2
    if m0<4:return
    md=np.median(q[:m0*w2].reshape(m0,w2),1);loc=np.interp(np.arange(len(q)),np.arange(m0)*w2+w2//2,md);k=q/(loc+1e-20);j=int(k.argmax());pk=k[j];f=fr[i[j]];mid=(a+b)/2;ot=int((k>.5*pk).sum())
    DBG.append((round(float(pk),1),round(float(f),2),ot,round(mid/f,2)))
    if pk>7.5 and ot<=8 and .45<mid/f<2.4:
        m,l=min((abs(np.log(mid/f/(c0/b0))),n) for n,(c0,b0) in RATES.items());out.append(("symbol rate","lead",round(float(pk),1),f"{f:.3f} a second, band {a:.0f}-{b:.0f} Hz, nearest {l} ({100*(np.exp(m)-1):.0f} % off), {ot} lines as strong as half of it"))
def analyse(y,R,fast=False):
    out=[];y=np.asarray(y,np.float32);y=y-y.mean()
    if len(y)<R*1.5 or y.std()<1e-5:return out
    s=S(y,R)
    if s.p.sum()<=0:return out
    for a,b in bands(s):
        w0=b-a;z,r,f0=s.band(max(30,a-.12*w0-40),min(b+.12*w0+40,R*.49));g,w=steady(z,r);tag=f"band {a:.0f}-{b:.0f}"
        if (g>.75).sum()<2:continue
        fsk(z,r,f0,g,w,out,tag)
        if b-a<900:manytones(z,r,f0,g,w,out,tag)
        if a>1200*LO*.7 and b<2400*HI and b-a>150:
            sstv(z,r,f0,g,w,out,tag);fmrows(z,r,f0,g,w,out,tag)
    n=int(3*R)                                    # short signals: the same in pieces of three seconds
    for i in range(0,len(y)-n+1,int(2*R)):
        if not np.abs(y[i:i+n]).max()>1e-4:continue
        q=S(y[i:i+n],R);seen=len(out)
        for a,b in bands(q):
            if b-a<60 or b-a>2300:continue
            z,r,f0=q.band(max(30,a-.12*(b-a)-40),min(b+.12*(b-a)+40,R*.49));g,w=steady(z,r)
            if (g>.8).sum()>=2:fsk(z,r,f0,g,w,out,f"from {i/R:.0f} s, band {a:.0f}-{b:.0f}")
    if any(o[0]=='slow-scan TV' and o[1]=='HIT' for o in out):out=[o for o in out if o[0]!='start/stop']
    keyed(s,out);dtmf(y,R,out)
    tapes(y,R,out)
    if not fast:symbols(s,out)
    return [o[:4] for o in out if o[0]!='tried']
