from sym import *
import pickle,collections
# grid of the first package: class column start near export col 45 of the stream started at 3.1 s
n0=int(np.load(S+"stream_n0.npy")); f=int(np.load(S+"first.npy"))-5.25; b0=int(round(3.1*2400-f-n0))+n0+f   # absolute value number of col 0
o=[]
for d in np.arange(43,48,.25):
    w,s=fit(b0+d,62,0); o.append((round(s,1),float(d)))
print(sorted(o)[:5]); d=min(o)[1]; F=b0+d
r=[]
for k in range(-6,68): 
    v=read(w,F,1,k); r.append((k,np.round(v[0,1:4].mean()).astype(int)))
print("height of the class bytes by row",r)
w,s=fit(F,60,2); print("rms",s,"first row at %.4f s"%(F/2400)); np.save(S+"F1.npy",F); np.save(S+"w1.npy",w)
v=read(w,F,64,0); np.set_printoptions(linewidth=250); print("means",np.round(v.mean(0)).astype(int)[:33]); print(np.round(v[4:14,:33]).astype(int))
