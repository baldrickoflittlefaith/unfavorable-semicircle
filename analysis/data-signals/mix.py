"""Controls under other sound, at normal speed, 1/4 and 4 times, Vorbis 128 kbit/s. python mix.py REALDIR OWNDIR WORK OUT.tsv OTHER.webm ...   The number in column 3 is how much louder the signal is than the other sound, in dB."""
import sys,os,glob,numpy as np;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));other=sys.argv[5:];sys.argv=sys.argv[:5];import reach
real,own,work,out=sys.argv[1:5];rng=np.random.default_rng(3);o=open(out,"w");C=[]
for d in sorted(glob.glob(real+"/*")):
    n=os.path.basename(d)
    if n not in("hffax","dial1","dial14400","morse1"):C.append(("real",n,reach.read(glob.glob(d+"/a.*")[0],*reach.CUT.get(n,(0,45)))))
B=[("noise",None)]+[(os.path.basename(f).replace("♐","").split("-")[0],reach.read(f,20,60)) for f in other]
for w,n,x in C:
    for s in(.25,1.,4.):
        y=reach.speed(x,s);act=np.convolve(y*y,np.ones(4410)/4410,"same");lv=np.sqrt(np.median(act[act>.05*act.max()]))
        for bn,b in B:
            if b is None:q=np.fft.irfft(np.fft.rfft(rng.standard_normal(len(y)))/np.sqrt(np.arange(len(y)//2+1)+20),len(y))
            else:q=np.resize(b,len(y))
            q=q/np.sqrt((q**2).mean()+1e-12)*lv
            for dB in(20,10,0):
                m=y+q*10**(-dB/20);m=(m/np.abs(m).max()*.9).astype(np.float32);r=reach.look(reach.code(m,"vorbis128"),s);H=sorted({v[2] for v in r if v[3]=="HIT"});o.write(f"{w}\t{n}\t{s:g}\t{bn} {dB}\t{'; '.join(k+' 1' for k in H)}\t\n");o.flush()
