"""Reads the whole layer: python decode_all.py [WIDTH]   In WORK. -> num.i16 (two channels, 21,875,000 numbers each, frame n = points 8n+2 .. 8n+9, one point earlier after the slip), err.f32 (middle error of each second, % of full height), rms.f32"""
from vox import *; import sys,time
B=int(sys.argv[1]) if len(sys.argv)>1 else 64; G,A=7.5,30.; NS=35000; num=np.lib.format.open_memmap("num.npy","w+",np.int16,(NS*625,2)); err=np.full((NS,2),99,np.float32); t0=time.time(); SL=24487   # the slip is found exactly by slip.py; one block may be lost there
for t in range(0,NS,40):
    o=0 if t<24480 else -1; a=t*5000+o; lead=2000 if t else 0; y=np.array(P5[a-lead:a+200000+16],float)
    if len(y)<200000+lead: y=np.pad(y,(0,200016+lead-len(y)))
    if np.abs(np.median(y))<3 and y.std()<50: continue
    z=(y-A)/G; c,f=search(z,sig=110,B=B,start=2,prior=10000.); v=numbers(c,2)[lead//8:lead//8+25000]; num[t*625:t*625+len(v)]=v; e=(z-f)[lead:lead+200000].reshape(40,-1); err[t:t+40,0]=np.median(abs(e),1)/40.96; err[t:t+40,1]=e.std(1)/40.96
    if t%1000==0: print(t,"%.0f s"%(time.time()-t0),err[t:t+40].mean(0),flush=True); np.save("err.npy",err)
np.save("err.npy",err); num.flush(); print("readable share",(err[:,0]<1.5).mean())
