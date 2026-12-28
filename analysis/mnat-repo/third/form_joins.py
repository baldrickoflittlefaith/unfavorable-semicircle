"""E3, E4 of CHECKS.txt: the dots at FORM's right edge, and whether pixels are missing between the videos. Use: python3 -I form_joins.py FOLDER"""
import sys,numpy as np
F=[np.load(f"{sys.argv[1]}/form{i}.npy")[:,0] for i in range(3)]
def cells(y,start): p=start+np.arange(len(y)); return p//1664,p%1664
def dots(i,start):
    r,c=cells(F[i],start); k=c>=1614; return (r[k]%8)*8+c[k]%8,((F[i][k]<80.5)|(F[i][k]>83.5)),r[k]
def profile(i,start):
    r,c=cells(F[i],start); k=(c>=60)&(c<340); return np.bincount(c[k]-60,F[i][k],280)/np.bincount(c[k]-60,minlength=280)
start=[0,698,1396]
for i in range(3):
    q,d,r=dots(i,start[i]); odd=(r//8)%2==1; t=np.bincount(q[odd],d[odd],64)/np.bincount(q[odd],minlength=64)>.5; v=~odd
    print(f"FORM {i} alone: dot or not foretold in {(t[q[v]]==d[v]).sum()} of {v.sum()} = {(t[q[v]]==d[v]).mean():.4f}; commonest alone {max(d[v].mean(),1-d[v].mean()):.3f}")
    print("\n".join("     "+"".join("#" if t[a*8+b] else "." for b in range(8)) for a in range(8)))
q0,d0,_=dots(0,0); t0=np.bincount(q0,d0,64)/np.bincount(q0,minlength=64)>.5; p0=profile(0,0)
for i in (1,2):
    a=[];b=[]
    for o in range(-12,13):
        q,d,_=dots(i,start[i]+o); a.append((round(float((t0[q]==d).mean()),4),o)); b.append((round(float(np.abs(profile(i,start[i]+o)-p0).mean()),3),o))
    print(f"FORM {i} against FORM 0: lattice agrees best at offset",sorted(a)[::-1][:4],"| soft left edge differs least at offset",sorted(b)[:4])
q1,d1,_=dots(1,699); 
