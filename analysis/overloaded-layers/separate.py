"""Takes the handshake off the pieces of FOLD and RAPID where it lies over a second sound.  python -B separate.py WORK > separate.txt   -> WORK/*.npy"""
import sys,numpy as np; from scipy.signal import medfilt; from under_handshake import *
def jumps(s): return np.nonzero(s[1:]!=s[:-1])[0]
def dwell(s): j=jumps(s); return np.diff(j)/SR*1000
for nm,f,a,b,lev in (("FOLD start","fold",.034,.432,(-.95,-.57,-.19)),("RAPID start","rapid",.034,.432,(-.94,0,.94)),("RAPID end","rapid",51.15,51.69,(-.94,0,.94))):
    X=np.memmap(W+f+".s16","i2","r"); x=X[int(a*SR):int(b*SR)].astype(float)/32768; L=np.array(lev); st=np.abs(x[:,None]-L[None]).argmin(1)-1.; h=hand(SR); o,q=best(st,h); y=lay(h,o,len(st)); H1=np.where(y>=0,1.,-1.)
    B=np.where(st==0,-H1,st); bad=(st!=0)&(st!=H1)           # full height fixes both, the middle means they are opposite
    Bm=medfilt(B,9); jB,jH=jumps(Bm),jumps(medfilt(H1,9)); near=lambda j,k,d=0:np.mean([np.min(np.abs(k+d-i))<=2 for i in j]); 
    if f=="fold":     # cut at the bottom after adding: middle or top = handshake up, bottom = handshake down
        B=np.where(H1<0,0,np.where(st==1,1.,-1.)); n,c=contra(np.where(st==-1,-1.,1.),y); u=H1>0; print("%s %.3f-%.3f s: likeness %.3f; contradictions with 'handshake down = lowest height' %.2f%% of %d; the buzz can be read at %.0f%% of the samples"%(nm,a,b,q,100*c,n,100*u.mean())); np.save(W+"FOLD_start.npy",np.stack([x,H1,B,B])); continue
    if nm=="RAPID start": i=int(.016*SR); n,c=contra(st[i:],y[i:]); print("RAPID start without its first 16 ms: contradictions %.2f%% of %d"%(100*c,n))
    n,c=contra(st,y); strict=(np.abs(x-L[1])>.8*(L[2]-L[1])); jj=np.zeros(len(x),bool); jj[jH]=True; strict&=~(np.convolve(jj,np.ones(7),"same")>0); cs=np.mean(np.sign(x[strict]-L[1])!=H1[strict])
    wr=[np.mean((np.sign(x-L[1])!=np.roll(H1,int(d*44.1)))[strict]) for d in (-50,-20,-10,10,20,50)]
    print("%s %.3f-%.3f s: likeness %.3f; contradictions, mark of (iii) %.2f%% of %d; only where the wave is over 0.8 of the full height %.3f%% of %d, laid wrong %s"%(nm,a,b,q,100*c,n,100*cs,strict.sum(),"/".join("%.0f"%(100*w) for w in wr)))
    # rests at the middle: a sum gives them wherever the two are opposite
    print("   second sound: %d jumps, handshake %d; jumps of the second sound within 2 samples of one of the handshake %.1f%%, handshake moved by 100 to 900 samples %.1f%%"%(len(jB),len(jH),100*near(jB,jH),100*np.mean([near(jB,jH,d) for d in range(-900,901,100) if d])))
    print("   up %.1f%% of the time (handshake %.1f%%); share of the piece at top, middle, bottom %s; as two independent sounds would %s"%(100*np.mean(B>0),100*np.mean(H1>0),np.round([np.mean(st==1),np.mean(st==0),np.mean(st==-1)],2),np.round([np.mean(B>0)*np.mean(H1>0),np.mean(B>0)*np.mean(H1<0)+np.mean(B<0)*np.mean(H1>0),np.mean(B<0)*np.mean(H1<0)],2)))
    # the edge: jumps of the second sound just inside and outside the handshake
    e0,e1=(b,b+.4) if "start" in nm else (a-.54,a); z=X[int(e0*SR):int(e1*SR)].astype(float)/32768; mid=(L[0]+L[1])/2 if f=="fold" else 0; Z=medfilt(np.where(z>mid,1.,-1.),9); dz,db=dwell(Z),dwell(Bm); print("   lengths between jumps, ms (10, 50, 90%% points): under the handshake %s; beside it %s; the handshake's own %s; jumps a second %.0f, %.0f, %.0f"%(*[np.round(np.percentile(u,(10,50,90)),2) for u in (db,dz,dwell(medfilt(H1,9)))],len(jB)/(b-a),len(jumps(Z))/(e1-e0),len(jH)/(b-a)))
    F=lambda s:np.abs(np.fft.rfft((s-s.mean())*np.hanning(len(s)),1<<16)); ff=np.fft.rfftfreq(1<<16,1/SR); band=(ff>60)&(ff<4000); sm=lambda s:np.log(np.convolve(F(s)**2,np.ones(60),"same")[band]+1e-9); cc=lambda u,v:np.corrcoef(u,v)[0,1]
    print("   pitches (60 to 4,000 Hz), likeness of the second sound to the sound beside it %.2f, to the handshake %.2f; handshake to the sound beside it %.2f"%(cc(sm(Bm),sm(Z)),cc(sm(Bm),sm(H1)),cc(sm(H1),sm(Z))))
    np.save(W+nm.replace(" ","_")+".npy",np.stack([x,H1,B,Bm]))
