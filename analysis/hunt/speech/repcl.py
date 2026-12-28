import sys,glob,pickle; sys.path.insert(0,sys.argv[1]); from lib import *
O=pickle.load(open(R+"/nonchar.pkl","rb")); best={}; A=[]
for f in sorted(glob.glob(R+"/out/*.npz")):
    nm=os.path.basename(f)[:-4]; z=np.load(f); c=z["cl"]; ck=z["ck"]
    for w,ch,t,j,s in c: best.setdefault((ck[int(j)],int(w)),[]).append((s,nm[:22],"MLRD"[int(ch)],round(t,2)))
for k in dict.fromkeys(a for a,_ in best):
    r=[]
    for w in(0,1): v=sorted(best[(k,w)])[::-1]; r.append("%.2f %s %s@%.1f (next %.2f, 99%% %.2f)"%(*v[0],v[1][0],np.quantile([q[0] for q in v],.99)))
    print(k,O[k][0],O[k][1],"|",r[0],"|",r[1])
