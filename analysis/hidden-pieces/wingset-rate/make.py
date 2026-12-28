"""make.py : all made sounds of CHECKS.txt -> made/"""
from lib import *
t=np.arange(n)/SR; g=np.random.default_rng(5); sine=np.sin(2*np.pi*F0*t+1); hum=sum(np.sin(2*np.pi*F0*h*t+g.uniform(0,6.283)) for h in range(1,13)); clip=lambda x:np.clip(unit(x),-1.5,1.5)
for a,b in (("harvest","redloc"),("holdout","crem"),("love","lone")):
    slow=resample_poly(src("one-offs/"+a,150),2,1); host=unit(src("one-offs/"+b,T)[:n]); j=lay(slow); u=slow[:n]
    for r in (4,2,1,.5,.25):
        for c,y in (("P",j),("U",u)):
            save(clip(unit(y)*r+host),"%s_%s_a_%g"%(c,a,r)); save(hard(y)*r+hard(host),"%s_%s_b_%g"%(c,a,r))
    for r in (2,1,.5,.25,.1):
        for c,y in (("sine",sine),("hum",hum)): s=unit(y)*r+host; save(clip(s),"T_%s_a_%s_%g"%(b,c,r)); save(s,"T_%s_n_%s_%g"%(b,c,r))
    G=((t>=76)&(t<128)).astype(float)
    big=lambda r:hard(slow)*r+hard(np.tile(host,3)[:len(slow)])
    for r in (1,2): save(hard(j)*r+hard(host)*G,"L1_%s_%g"%(a,r)); save(hard(host)+hard(j)*r*G,"L2_%s_%g"%(a,r)); save(lay(big(r)),"L3_%s_%g"%(a,r))
    print(a,b,flush=True)
w=unit(src("one-offs/wingset",T)[:n])
for r in (.3,.1,.03,.01,.003): save(w+unit(sine)*r,"I_sine_%g"%r); save(w+unit(hum)*r,"I_hum_%g"%r)
