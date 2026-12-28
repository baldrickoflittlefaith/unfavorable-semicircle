"""A held program sent the way that RELOCK's sound is thought to have gone: bytes, sides in turn, 5,000 a second; pitch to 1/1.1 by pieces of 435 values (WSOLA with the lengths of SoundTouch); slowed to 0.61; RELOCK's silences; MP3 128 kbit/s; Vorbis.
Then restored like RELOCK. python -B control.py PROGRAM FIRST_BYTE NAME [u8|s8|q16|mono]   writes W/ctl-NAME.npy (pieces) and prints where they should lie"""
import sys; from lib import *
from scipy.signal import resample_poly,butter,sosfiltfilt
f,a0,nm=sys.argv[1],int(sys.argv[2]),sys.argv[3]; fm=sys.argv[4] if len(sys.argv)>4 else "u8"; SEC=150; n=int(SEC*3050); st={"q16":4,"mono":1}.get(fm,2)
d=np.fromfile(f,"u1")[a0:a0+st*(n+3000)]
if fm=="q16": v=np.frombuffer(d.tobytes(),"<i2").reshape(-1,2)/256.
elif fm=="mono": v=np.stack([d.astype("i4")-128,(np.fromfile(f,"u1")[a0+2000000:a0+2000000+len(d)] if os.path.getsize(f)>a0+3000000 else d[::-1].copy()).astype("i4")-128],1)       # each side its own stretch
else: v=(d.astype("i4")-128 if fm=="u8" else d.astype("i1").astype("i4")).reshape(-1,2)
v=v/128.*.6; t=np.arange(int((len(v)-2)*1.1))/1.1; i=t.astype(int); u=(t-i)[:,None]; x=v[i]*(1-u)+v[i+1]*u                 # a value lasts 1.1 units
OV,STEP,SEEK=40,435,105; out=[x[:STEP]]; src=[(0,0)]; mid=x[STEP:STEP+OV]; w=(np.arange(OV)/OV)[:,None]; pos=0.
for k in range(1,n//STEP):
    pos+=STEP*1.1; p=int(pos); 
    if p+SEEK+STEP+OV>=len(x): break
    s=x[p:p+SEEK+OV]; c=[(s[j:j+OV]*mid).sum()/np.sqrt((s[j:j+OV]**2).sum()+1e-9) for j in range(SEEK)]; q=p+int(np.argmax(c)); g=x[q:q+STEP].copy(); g[:OV]=mid*(1-w)+g[:OV]*w; out.append(g); src.append((k*STEP,q)); mid=x[q+STEP:q+STEP+OV]
y=np.concatenate(out); y44=resample_poly(y,882,61,axis=0).astype("f4")                                                   # 3,050 to 44,100
k0=int(900*61); R=len(np.load(OLD+"/kept.npy")); kept=np.load(OLD+"/kept.npy"); kk=kept[(kept>=k0)]-k0; N=int(SEC*1.3*SR); z=np.zeros((N,2),"f4"); used=[]
for j,i in enumerate(kk):
    a=E0+i*P; s=int(np.ceil(a)); e=int(np.floor(a+L)); 
    if e>=N or (j+1)*L>=len(y44)-2: break
    q=np.arange(s,e+1)-a+j*L; b=q.astype(int); z[s:e+1]=y44[b]*(1-(q-b))[:,None]+y44[b+1]*(q-b)[:,None]; used.append(i)
o=W+"/ctl-"+nm; subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar","44100","-ac","2","-i","-","-b:a","128k",o+".mp3"],input=np.clip(z,-1,1).astype("<f4").tobytes(),check=True); subprocess.run(["ffmpeg","-v","error","-y","-i",o+".mp3","-c:a","libvorbis","-q:a","4",o+".ogg"],check=True)
D=load(o+".mp3"); D=load(o+".ogg"); c=[np.dot(D[l:l+400000,0],z[:400000,0]) for l in range(0,3000)]; l=int(np.argmax(c)); D=D[l:]; r=restore(D,np.array(used[:-2])); hp=butter(4,[50,1250],"band",fs=SR,output="sos"); r=sosfiltfilt(hp,r,axis=0); np.save(o+"_h.npy",r.astype("f4"))
T=SR/2773.; m=240; G=STEP*SR/3050.; src=np.array(src); ps=[]; want=[]
rng=np.random.default_rng(3); pick=np.sort(rng.choice(np.arange(5,min(len(src),int(len(r)/G)-3)),8,replace=False))
for g in pick:                                          # pieces in the middle of a grain, as the search takes them for RELOCK
    s=g*G+OV*SR/3050+ (G-OV*SR/3050-m*T)/2; b=int(s); ps.append([[np.interp(s-b+(np.arange(m)+q)*T,np.arange(6000),r[b:b+6000,c]) for q in (0,.5)] for c in (0,1)]); un=s/(SR/3050.); want.append(a0+st*int((src[g,1]+un-src[g,0])/1.1))
np.save(o+".npy",np.array(ps,"f4")); print(nm,fm,"delay of the codecs",l,"| pieces should lie at bytes",want)
