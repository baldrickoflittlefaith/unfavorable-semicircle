"""Step 2: the known pieces, 48 s each, undamaged.  PY -B analysis/rapid-voice/pieces.py SCRATCH WORK > analysis/rapid-voice/pieces.txt
SCRATCH holds crem-control/{audio,clean} (made by analysis/crem-control/run.sh), mnat-sounds/{*.wav,other/*.mp3} (records of archive.org), unstretched/*.npy, tablerows/noises. Writes WORK/known.npz-like files WORK/k/NAME.npy"""
import sys,os,glob,json,subprocess,re,numpy as np
from scipy.signal import resample_poly,butter,sosfilt,sosfiltfilt
S,W=sys.argv[1:3]; SR=44100; L=48*SR; rng=np.random.default_rng(1); os.makedirs(W+"/k",exist_ok=True); rows=[]
def rd(f,a=0,d=None,af=None): return np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-ss",str(a),*(["-t",str(d)] if d else []),"-i",f,"-map","0:a:0","-af",af or "aresample=44100","-ar","44100","-ac","2","-f","f32le","-"],capture_output=True,stdin=subprocess.DEVNULL).stdout,"<f4").reshape(-1,2).astype(float).mean(1)
SPEED=[1,1,.75,.5,1.33]
def put(name,kind,half,x,v=None):
    v=v or SPEED[rng.integers(5)]; n=int(L*v)+2
    if len(x)<n: x=np.tile(x,int(np.ceil(n/len(x))))
    y=np.interp(np.arange(L)*v,np.arange(n),x[:n]); y=y-y.mean(); np.save(f"{W}/k/{name}.npy",(y/np.abs(y).max()).astype("f4")); rows.append((name,kind,half,v)); print(name,kind,half,v,sep="\t",flush=True)
TRAIN=("cawein","guiney","rice","mckinney"); words={}
def loop(x,n): return np.tile(x,int(np.ceil(n/len(x))))[:n]
# speech: readings, and the same readers' words as a list
for i,f in enumerate(sorted(glob.glob(S+"/crem-control/audio/*.mp3"))):
    b=os.path.basename(f)[:-9]; half="train" if any(t in b for t in TRAIN) else "held"; x=rd(f,10 if "ozy" not in b else 3); put("read-"+b,"reading",half,x)
    if i%2: continue
    raw=json.load(open(f"{S}/crem-control/clean/{b}_64kb.json")); y=rd(f); c=[y[int((p-.03)*SR):int((q+.06)*SR)] for w,p,q in raw if .2<q-p<.62 and len(w)>3 and p>1]; step=[.72,.72,1.0,.6][i//2%4]
    if len(c)<8: print('LEFT OUT (word times missing)','list-'+b); continue
    o=np.zeros(L+SR*18)
    for k in range(int(len(o)/SR/step)-2):
        z=c[k%len(c)]; z=z*np.minimum(1,np.minimum(np.arange(len(z)),np.arange(len(z))[::-1])/300); a=int((k+.1+rng.normal(0,.03))*step*SR); a=max(a,0); o[a:a+len(z)]+=z/(np.abs(z).max()+1e-9)
    put(f"list-{b}","list",half,o,1.)
T=("The committee met again on Tuesday to discuss the new bridge across the river and the cost of the work. Several members asked for more time, while others said that the plan had already been delayed for two years. A report about the old railway station will follow next month, and the garden behind the library will open in spring. Farmers in the valley expect a good harvest, because the summer was warm and the rain came at the right moment. The museum has bought three paintings of ships, and the school choir will sing at the opening. ")*2
N="alfa, bravo, charlie, delta, echo, foxtrot, golf, hotel, india, juliett, kilo, lima, mike, november, oscar, papa, quebec, romeo, sierra, tango, uniform, victor, whiskey, xray, yankee, zulu, "*3
for v,h,t in (("en-us+m3","train",T),("en-gb+f2","train",T),("en-us+m7","train",N),("en-gb+m1","held",T),("en-us+f3","held",T),("en-gb+m5","held",N)):
    w=np.frombuffer(subprocess.run(["espeak-ng","-v",v,"-s","130","--stdout",t],capture_output=True).stdout[44:],"<i2").astype(float); put("espeak-"+v+("-list" if t is N else ""),"computer voice",h,resample_poly(w,2,1))
np1=lambda n:np.load(f"{S}/unstretched/{n}.npy").astype(float).ravel(); put("speech-1933","reading","held",np1("fdr")); 
# music
for i,f in enumerate(sorted(glob.glob(S+"/mnat-sounds/other/*.mp3"))):
    x=rd(f); b=os.path.basename(f)[:-4]; h="held" if i%2 or b[0]=="h" else "train"; [put(f"record-{b}-{k}","record",h,x[int((15+80*k)*SR):]) for k in (0,1)]
for b,h in (("delock","held"),("redloc","held"),("loyal","train"),("retio","train")): x=rd(f"{S}/mnat-sounds/{b}.wav"); [put(f"channel-{b}-{k}","channel music",h,x[int((20+70*k)*SR):],1.) for k in (0,1)]
put("channel-love","channel music","held",rd(glob.glob("one-offs/second-channel/LOVE*.webm")[0],20,70),1.)
for b,h in (("joy","train"),("saints","held"),("greensleeves","held")): put("tune-"+b,"computer tune",h,np1(b))
t=np.arange(L+SR*17)/SR
def env(n,a,d): u=np.arange(n)/SR; return np.minimum(1,u/a)*np.exp(-u/d)
def place(o,z,a): a=max(0,int(a*SR)); m=max(0,min(len(o)-a,len(z))); o[a:a+m]+=z[:m]
def drumA(step,hi,lo,seed):
    r=np.random.default_rng(seed); o=np.zeros(len(t)); n=int(.35*SR); u=np.arange(n)/SR
    for k in range(int(len(t)/SR/step)):
        f=lo+(hi-lo)*np.exp(-u/.05); place(o,np.sin(2*np.pi*np.cumsum(f)/SR)*env(n,.002,.12),k*step)
        if k%2: place(o,(r.normal(size=n)*.5+np.sin(2*np.pi*185*u)*.5)*env(n,.001,.08),k*step+step/2*0)
        for q in (0,.5): place(o,np.diff(r.normal(size=n//3+1))*.3*env(n//3,.001,.03),(k+q)*step)
    return o
def drumB(step,hi,lo,seed):
    r=np.random.default_rng(seed); o=np.zeros(len(t)); n=int(.3*SR); u=np.arange(n)/SR; pat=r.random(16)<.55
    for k in range(int(len(t)/SR/step)):
        j=1+r.normal(0,.04); f=(hi-(hi-lo)*np.minimum(1,u/.2))*j; p=2*np.pi*np.cumsum(f)/SR; place(o,(np.sin(p)+.5*np.sin(1.59*p)+.35*np.sin(2.14*p)+.2*np.sin(2.65*p))*env(n,.004,.1)*r.uniform(.6,1),k*step+r.normal(0,.008))
        for q in range(4):
            if pat[(k*4+q)%16]: b=sosfilt(butter(2,(500,2500),"band",fs=SR,output="sos"),r.normal(size=n//2)); place(o,b/b.std()*.25*env(n//2,.001,.04),(k+q/4)*step)
    return o
for i,(s,a,b) in enumerate(((.72,100,80),(.72,150,50),(.6,120,60),(.5,110,45),(.72,130,80),(.9,100,70),(.72,105,85))): put(f"drumA-{i}","drums","train",drumA(s,a,b,i),1.)
for i,(s,a,b) in enumerate(((.72,100,80),(.72,110,75),(.7,105,85),(.55,140,90),(.72,130,60),(1.0,100,80),(.36,100,80))): put(f"drumB-{i}","drums","held",drumB(s,a,b,i),1.)
def tone(f,n,k): u=np.arange(n)/SR; return sum(np.sin(2*np.pi*f*h*u)/h for h in range(1,k))*env(n,.01,.4)
def band(seed,step,k): 
    r=np.random.default_rng(seed); o=np.zeros(len(t)); sc=[0,2,4,5,7,9,11,12]; m=4
    for i in range(int(len(t)/SR/step)): m=int(np.clip(m+r.integers(-2,3),0,7)); place(o,tone(220*2**(sc[m]/12),int(step*1.2*SR),k),i*step); (place(o,tone(110*2**(sc[[0,3,4,0][i//4%4]]/12),int(step*3*SR),k+3)*.8,i*step) if i%4==0 else None)
    return o
for i in range(4): put(f"tuneA-{i}","computer tune","train",band(i,[.25,.36,.5,.18][i],[4,12,8,20][i]))
def fm(seed,step):
    r=np.random.default_rng(seed); o=np.zeros(len(t))
    for i in range(int(len(t)/SR/step)):
        n=int(step*1.5*SR); u=np.arange(n)/SR; f=[130.8,146.8,164.8,196,220,261.6,293.7][r.integers(7)]; [place(o,np.sin(2*np.pi*f*c*u+r.uniform(1,3)*np.exp(-u/.2)*np.sin(2*np.pi*f*c*u))*env(n,.02,.3),i*step) for c in (1,1.26,1.5)[:r.integers(1,4)]]
    return o
for i in range(4): put(f"tuneB-{i}","computer tune","held",fm(i,[.3,.45,.72,.2][i]))
def engA(seed):
    r=np.random.default_rng(seed); w=sosfiltfilt(butter(2,.3,fs=SR,output="sos"),r.normal(size=len(t))); w=w/w.std(); f=[28,45,70,95][seed%4]*(1+.12*w); p=2*np.pi*np.cumsum(f)/SR; return sum(np.sin(h*p+r.uniform(0,6))/h**.8 for h in range(1,25))+.5*r.normal(size=len(t))*(1+np.sin(p))
def engB(seed):
    r=np.random.default_rng(seed); o=np.zeros(len(t)); T0=0; q=[11,17,25,33][seed%4]; res=[]
    for _ in range(4): f=r.uniform(150,2500); n=int(.06*SR); u=np.arange(n)/SR; res.append(np.sin(2*np.pi*f*u)*np.exp(-u/.012))
    res=sum(res)
    while T0<len(t)/SR-1: place(o,res*r.uniform(.5,1),T0); T0+=(1+.25*np.sin(2*np.pi*T0/r.choice((3,)) ))/q*r.uniform(.96,1.04)
    return o+.05*r.normal(size=len(t))
for i in range(4): put(f"engineA-{i}","engine or machine","train",engA(i)); put(f"engineB-{i}","engine or machine","held",engB(i))
for i,u in enumerate((.7,1.39,3,5)): put(f"beatA-{i}","noise with a beat","train",rng.normal(size=len(t))*(1+np.sin(2*np.pi*u*t)),1.); g=np.repeat(rng.random(int(len(t)/SR*u*3)+2)**2,int(SR/u/3)+1)[:len(t)]; put(f"beatB-{i}","noise with a beat","held",rng.normal(size=len(t))*g,1.)
# the channel's noises and files
A="archive-org/unfavorablesemicircle_201912/youtube2/"; one="one-offs/second-channel/"
for b,h,at in ((A+"♐BROTHER 12","train",20),(A+"♐BROAD 0","train",100),(A+"♐LOCUS 5","train",60),(one+"♐HULL","train",60),(one+"HOLDOUT","train",10),(A+"♐SLIM 1","train",30),(A+"♐BROTHER 3","train",30),(A+"♐DUAL 3","held",60),(A+"♐BROAD 5","held",100),(one+"♐GOLDEN","held",100),(A+"♐MOTH 7","held",30),(one+"JALVINSACH","held",600),(one+"♐FOLD","held",4),(one+"♐CRIMP","held",30),(one+"♐BRILL 49999-D","held",200)):
    f=[p for p in glob.glob(glob.escape(b)+"*")]; x=rd(f[0],at,50) if f else np.zeros(0)
    if len(x)<20*SR or x.std()<1e-5: print("LEFT OUT (short or silent)",b,len(x)/SR); continue
    put("noise-"+os.path.basename(b).lstrip("♐").replace(" ",""),"channel noise",h,x,1.)
for key,h in (("thumping.flac","train"),("glitchy-sounds.flac","held"),("odd-music.flac","train")):
    x=np.concatenate([rd(f,0,6) for f in sorted(glob.glob(f"{S}/tablerows/noises/*_{key}"))]); [put(f"clips-{key.split('.')[0]}-{k}","channel noise",h,x[k*L:],1.) for k in range(int(len(x)//L))]
# singing: a reading whose pitch is put on held notes and whose vowels are drawn out
import parselmouth; from parselmouth.praat import call
def sing(x,seed,slow,step):
    r=np.random.default_rng(seed); x=resample_poly(x,160,441); s=parselmouth.Sound(x,16000); m=call(s,"To Manipulation",.01,60,350); p=call(m,"Extract pitch tier"); f0=np.median([v for v in s.to_pitch(.01,60,350).selected_array["frequency"] if v>0]); call(p,"Remove points between",0,s.duration); a=0; sc=[-5,-3,-1,0,2,4,5,7]; k=3
    while a<s.duration-.02:
        d=step*r.choice([1,1,2])/slow; k=int(np.clip(k+r.integers(-2,3),0,7)); g=f0*1.2*2**(sc[k]/12); [call(p,"Add point",min(a+q*d,s.duration),g*(1+.012*np.sin(2*np.pi*5.5*(a+q*d)*slow))) for q in np.linspace(0,.97,12)]; a+=d
    call([m,p],"Replace pitch tier"); D=call(m,"Extract duration tier"); call(D,"Add point",0,slow); call([m,D],"Replace duration tier"); return resample_poly(call(m,"Get resynthesis (overlap-add)").values[0],441,160)
for h in ("train","held"):
    fs=[f for f in sorted(glob.glob(S+"/crem-control/audio/*.mp3")) if any(t in f for t in TRAIN)==(h=="train")][1::4][:6]
    for i,f in enumerate(fs): put(f"sung-{os.path.basename(f)[:-9]}","singing",h,sing(rd(f,10,40),i,[1.6,2.0][i%2],[.35,.5,.72][i%3]),1.)
from collections import Counter; [print(k,v,sep="\t") for k,v in sorted(Counter((r[1],r[2]) for r in rows).items())]
open(W+"/list.tsv","w").write("".join("\t".join(map(str,r))+"\n" for r in rows))
