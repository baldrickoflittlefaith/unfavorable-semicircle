"""Left edges of C and D, and the shape of A. python3 -B edges.py FORM2.npy TMP"""
import sys; from common import *; T=sys.argv[2]; np.set_printoptions(precision=3,suppress=True,linewidth=200); Z=np.load(T+"/cd.npz")
for n in "CD":
    Q=Z[n]; h,w=Q.shape[1:3]
    for lab,q in (("odd",Q[::2]),("even",Q[1::2])):
        M=q.mean(0); M=(M-M.mean((0,1)))/M.std((0,1)); s=np.array([((M[:,c]-M[:,c-3])**2).mean() for c in range(w)]) # distance 3: a true edge raises 3 columns in a row
        s3=np.array([s[[c,(c+1)%w,(c+2)%w]].mean() for c in range(w)]); k=np.argsort(-s3)[:4]; one=np.array([((M[:,c]-M[:,c-1])**2).mean() for c in range(w)]); print(n,lab,"pictures: column edge before",k,s3[k],"middle",np.median(s3),"| one apart",np.argsort(-one)[:4],np.sort(one)[::-1][:4],np.median(one))
        v=np.array([((M[y]-M[y-1])**2).mean() for y in range(h)]); k=np.argsort(-v)[:4]; print("    row edge before",k,v[k],"middle",np.median(v))
print("\nA"); EA=19719600//16*16
def rows(M,L):
    m=M-M.mean(); F=np.fft.rfft(m,2*len(m)); ac=np.fft.irfft(np.abs(F)**2)[:9000]/np.arange(len(m),len(m)-9000,-1); ac/=ac[0]; g=np.arange(208,4400,16); luck=np.array([ac[i] for i in g if i not in (256,512,1024,2048,4096)]); print("   row length: likeness",{i:round(float(ac[i]),3) for i in (256,512,1024,2048,4096)},"| other multiples of 16: 99%% %.3f, highest %.3f at %d"%(np.percentile(luck,99),luck.max(),[i for i in g if i not in (256,512,1024,2048,4096)][int(luck.argmax())])," | steps 4,8,12,16,24,32:",np.array([ac[i] for i in (1,2,3,4,8,12,16,24,32)]))
Q=white(EA-34*262144,EA).reshape(34,-1); print(" large, all"); rows(Q.mean(0),0); print(" odd"); rows(Q[::2].mean(0),0); print(" even"); rows(Q[1::2].mean(0),0)
s=EA-34*262144-34*65536; Q2=white(s,s+34*65536).reshape(34,-1); print(" middle, all"); rows(Q2.mean(0),0); print(" odd"); rows(Q2[::2].mean(0),0); print(" even"); rows(Q2[1::2].mean(0),0)
for bs in (4,8,16):
    v=Q.reshape(-1,bs); print(" sd by place in %d"%bs, v.std(0), "mean", v.mean(0))
np.save(T+"/A.npy",Q.astype("f4")); np.save(T+"/A2.npy",Q2.astype("f4"))
