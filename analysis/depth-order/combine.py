"""Pick the final score on the four tuning joins only, and save all scores. python3 -I combine.py CODEDIR EDGES FOLD EVENTS OUT.json"""
import sys,json;sys.path.insert(0,sys.argv.pop(1));sys.argv.insert(4,"none");from score2 import *
off=~np.eye(N,dtype=bool);z=lambda M:(M-M[off].mean())/M[off].std();ln=lambda M:np.mean(np.log([q[0] for q in rank(M,tune)]))
Hs={(c,l,g):z(hum(c,l,g)) for c,l,g in product((200,400),(.1,.2,.35),(1e-3,1e-2,1e-1))};Wd={}
for l,b,k in product((.1,.2,.35),((60,1700),(250,1700)),("joint","min")):M=word(l,*b,k,tune);show(f"word len {l} band {b} {k}",M);v=M>-9;Wd[(l,b,k)]=np.where(v,(M-M[v].mean())/M[v].std(),-9)
Rh=z(rhythm());best=[]
for (hk,h),(wk,w) in product(Hs.items(),Wd.items()):
    for a,b,r in product((0,1,2,4),(0,1,2,4),(0,1)):
        if a+b+r==0 or (a==0 and hk!=(200,.1,1e-3)) or (b==0 and wk!=(.1,(60,1700),"joint")):continue
        best.append((float(ln(a*h+b*w+r*Rh)),hk,wk,a,b,r))
best.sort(key=lambda q:q[0]);print("settings tried:",len(best))
for q in best[:8]:print(q,rank(q[3]*Hs[q[1]]+q[4]*Wd[q[2]]+q[5]*Rh,tune))
json.dump(best[0],open(sys.argv[5],"w"))
