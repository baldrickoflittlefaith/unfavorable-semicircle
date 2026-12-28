import sys,glob,csv; sys.path.insert(0,sys.argv[1]); from lib import *
z=np.load(glob.glob(R+"/out/*N_ BRILL*")[0])["ch"]; q=z[(z[:,0]==0)&(z[:,4]>.7)&(z[:,4]-z[:,5]>.05)]; q=q[np.argsort(q[:,2])]; ev=[(float(p[2]),AL[int(p[3])]) for p in q]; out=[]; i=0
while i<len(ev):
    if i+2<len(ev) and ev[i][1]+ev[i+1][1]+ev[i+2][1]=="ABC" and abs(ev[i+1][0]-ev[i][0]-1.82)<.1 and abs(ev[i+2][0]-ev[i+1][0]-1.96)<.12: out.append((ev[i][0],"*")); i+=3
    else: out.append(ev[i]); i+=1
s="".join(c for _,c in out); print(len(s)); open(R+"/n_brill.txt","w").write(s+"\n"); d=np.diff([t for t,_ in out]); print("spacing",d.min(),d.max(),d.mean())
b={int(r["number"]):("*" if r["char"]=="ABC" else r["char"]) for r in csv.DictReader(open(S+"/hunt/videos.csv")) if r["series"]=="brill"}
for off in(-1,0,1):
    print(off,"agree",sum(b.get(i+off)==c for i,c in enumerate(s)),"of",sum(i+off in b for i in range(len(s))))
print("mismatch",[(i,c,b[i]) for i,c in enumerate(s) if i in b and b[i]!=c][:30]); m=[(i,s[i]) for i in range(len(s)) if i not in b]; print("recovered missing BRILL numbers",len(m),m,"| all missing",len([i for i in range(29274) if i not in b]))
