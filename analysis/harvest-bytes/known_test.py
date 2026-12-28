"""Test 3 of CHECKS.txt: decoded numbers against the normal-speed copy, which the search never saw. python known_test.py HARVESTMAP > known_test.txt    HARVESTMAP: folder with avg_early.npz, avg_late.npz (analysis/harvest-map)"""
from vox import *; import sys; from scipy.signal import resample_poly,butter,sosfiltfilt
def truth(k): z=np.load(sys.argv[1]+"/avg_%s.npz"%k); return resample_poly(np.nan_to_num(z["avg"].astype(float)),5,1)
S={"first":(truth("early"),29469),"second":(truth("late"),-13528832)}; so=butter(4,[60,2000],"band",fs=44100,output="sos"); lp=lambda v: sosfiltfilt(so,np.asarray(v,float))
G,A=7.5,30.; N=25000
def plain(z,start):
    """points as bytes, read as plain numbers -> {name: channel mean}"""
    o={}
    for sg in (0,1):
        b=np.clip(np.round(z/16)+128,0,255).astype(np.uint8); b=b^128 if sg else b; b=b[start:]; b=b[:len(b)//8*8].tobytes(); n="signed" if sg else "unsigned"
        for e in "<>":
            f=np.nan_to_num(np.frombuffer(b,e+"f4").astype(float),nan=0,posinf=0,neginf=0); o["32-bit float "+e+n]=np.clip(f,-1,1).reshape(-1,2).mean(1); i=np.frombuffer(b,e+"i4").astype(float); o["32-bit whole "+e+n]=i.reshape(-1,2).mean(1); o["16-bit, 4 channels "+e+n]=np.frombuffer(b,e+"i2").astype(float).reshape(-1,4).mean(1)
            j=np.frombuffer(b,e+"u4"); j=(j<<8 if e=="<" else j>>8<<8).astype(np.uint32).astype(np.int32) if e=="<" else ((j<<8)&0xffffffff).astype(np.uint32).view(np.int32); o["24-bit in 32 "+e+n]=j.astype(float).reshape(-1,2).mean(1); d=np.nan_to_num(np.frombuffer(b,e+"f8"),nan=0,posinf=0,neginf=0); o["64-bit float "+e+n]=np.clip(d,-1,1)
    return o
for nm,T in (("first",(500,1500,2500,4500,8500)),("second",(25100,26500,28050,29050,30500,32050))):
    s,B=S[nm]; tab={}; luck=[]
    for t in T:
        a=t*5000-(t>24490); y=(np.array(P5[a:a+8*N],float)-A)/G; i=t*625+B; x=lp(s[i-44100:i+N+44100]); near=lambda v,o=0: max(((np.corrcoef(lp(v),x[44100+o+d:44100+o+d+len(v)])[0,1]) for d in (-1,0,1)),key=abs)
        def put(k,v): tab.setdefault(k,[]).append(near(v))
        for kn,kind,yy in (("VOX",0,y),("VOX, wrong step table",2,y),("IMA",1,y),("VOX, upside down",0,-y)):
            c,_=search(yy,sig=80,B=200,kind=kind)
            for st in range(8):
                for big in (False,True): put("%s, start %d, %s"%(kn,st,"big-endian" if big else "little-endian"),numbers(c,st,big=big).mean(1))
                put("%s, start %d, halves swapped"%(kn,st),numbers(c,st,swap=True).mean(1))
            if kn=="VOX": v=numbers(c,1); luck+=[near(v.mean(1),o) for o in (-40000,-30000,-20000,20000,30000,40000)]; put("VOX, start 1, first channel alone",v[:,0]); put("VOX, start 1, second channel alone",v[:,1]); print(nm,t,"channels with each other %.3f"%np.corrcoef(v.T)[0,1])
        c,_=search(y,sig=80,B=200,prior=2000.,start=1); v=numbers(c,1); put("VOX, start 1, helped by smoothness",v.mean(1)); luck+=[near(v.mean(1),o) for o in (-40000,40000)]
        for st in range(8):
            for k,v in plain(y,st).items(): put(k+", start %d"%st,v)
    q=sorted(((np.median(v),k,v) for k,v in tab.items()),key=lambda r:-abs(r[0])); print(nm,"recording, middle correlation, moved by 0.5 to 0.9 s at most %.3f"%max(map(abs,luck))); fam={}
    for m,k,v in q:
        f=k.split(", start")[0]; fam.setdefault(f,0)
        if fam[f]<4 or "helped" in k or "alone" in k: print("  %+.3f %s"%(m,k),np.round(v,3).tolist())
        fam[f]+=1
