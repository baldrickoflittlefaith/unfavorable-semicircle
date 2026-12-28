"""CLEAN's opening tone, right channel. Timing only from the list that follows it, then five values.
Mark set before running: the list must fit 0 to Z with CR LF (mean miss < 1 step) at ONE start; the five
values are then read at that start with no word supplied, and count as letters if all miss a whole number by < 0.25.
Rival (a plain tone at 100 Hz): values need not be whole, and nothing ties their timing to the list.
Use: python3 greet.py FILE..."""
import subprocess,sys,resource,itertools,numpy as np
resource.setrlimit(resource.RLIMIT_AS,(3<<30,3<<30))
SR=44100;D=88.2
def load(p): return 128+128*np.frombuffer(subprocess.run(["ffmpeg","-v","error","-nostdin","-i",p,"-t","1.2","-vn","-ar","44100","-f","f32le","-"],stdout=subprocess.PIPE).stdout,"<f4").reshape(-1,2)[:,1].astype(float)
for p in sys.argv[1:]:
    x=load(p); print(p.split("/")[-1])
    F=np.fft.rfft(x*np.hanning(len(x))); f=np.fft.rfftfreq(len(x),1/SR); P2=np.abs(F)**2
    # list: characters 48.. in order, each with 13 10. The start of the list is unknown: try all.
    chars=[c for k in range(48,91) for c in (k,13,10)]; s=np.array(chars,float)
    def at(t0,n): return np.interp(t0+D*np.asarray(n),np.arange(len(x)),x)
    best=[]
    # the list is long, so the values off its ends are not needed: compare the wave at the characters 6..-6
    n=np.arange(6,len(s)-6)
    for t0 in np.arange(.2*SR,.75*SR,1.0):
        if t0+D*len(s)>len(x)-2: break
        v=at(t0,n); best.append((np.sqrt(np.mean((v-s[n])**2)),t0))
    best.sort(); t0=best[0][1]
    far=[b for b in best if abs(b[1]-t0)>D*.6][0]
    r,t0=min((np.sqrt(np.mean((at(t,n)-s[n])**2)),t) for t in np.arange(t0-3,t0+3,.05))
    print("  list 0 to Z: starts at sample %.2f (%.4f s), root mean square miss %.3f; best start more than 0.6 character away: %.2f"%(t0,t0/SR,r,far[0]))
    # opening: go back from t0 on the same grid of 88.2 samples
    k=np.arange(1,int(t0/D)); w=at(t0,-k)[::-1]   # w[-1] is the value directly before the list
    print("  last 12 values before the list:",w[-12:].round(1))
    # where is the five-fold loop regular?
    m=len(w)//5*5; q=w[-m:].reshape(-1,5); med=np.median(q[len(q)//4:-len(q)//4],0)
    reg=np.abs(q-med).max(1)<1.5; print("  rounds of five on this grid: %d, regular: %d"%(len(q),reg.sum()))
    a=q[reg]; v=a.mean(0); print("  the five values:",v.round(2)," scatter",a.std(0).round(2)," nearest letters:","".join(chr(int(round(z))) for z in v), "miss",np.abs(v-np.round(v)).round(2))
    i=np.flatnonzero(reg); print("  regular from %.3f s to %.3f s"%((t0-D*(m-5*i[0]))/SR,(t0-D*(m-5*i[-1]-5))/SR))
    # which strings of five capitals fit? at the timing found
    c=np.arange(65,91); e=[(c-z)**2 for z in v]
    tot=e[0][:,None,None,None,None]+e[1][None,:,None,None,None]+e[2][None,None,:,None,None]+e[3][None,None,None,:,None]+e[4][None,None,None,None,:]
    o=np.argsort(tot,axis=None)[:4]; print("  all 26^5 strings of capitals, best four (rms):",[("".join(chr(c[j]) for j in np.unravel_index(z,tot.shape)),round(float(np.sqrt(tot.flat[z]/5)),3)) for z in o]," within 0.25:",int((np.sqrt(tot/5)<.25).sum()))
    # and with the timing left free (the tone alone): every phase of the loop, whole-number misses
    G=np.fft.fft(v)/5; res=[]
    for d in np.arange(0,5,.01):
        g=G*np.exp(2j*np.pi*np.fft.fftfreq(5)*d*1.0); u=np.real(np.fft.ifft(g*5)); res.append((np.sqrt(np.mean((u-np.round(u))**2)),d,"".join(chr(int(round(z))) for z in u)))
    seen=[];
    for r_ in sorted(res):
        if r_[2] not in seen: seen.append(r_[2]); print("    timing free: miss %.3f at shift %.2f characters: %s"%r_)
        if len(seen)>=12: break
