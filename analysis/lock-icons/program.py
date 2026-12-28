"""H of CHECKS.txt: cuts a program file into slices of 16,384 bytes and looks for each, played backwards, anywhere in LOCK's left channel.
  python3 -B analysis/lock-icons/program.py LOCK.f32 DOOM3FOLDER PROGRAM.exe > analysis/lock-icons/program.txt
It takes every second slice."""
import sys; sys.path.insert(0,"analysis/lock-icons")
from bytesearch import *
x=load(sys.argv[1]); F=Finder(x,star_filter(x,sys.argv[2])); b=open(sys.argv[3],"rb").read(); N=16384; rng=np.random.default_rng(0)
print("program:",len(b),"bytes"); h=struct.unpack("<I",b[60:64])[0]; k,o=struct.unpack("<H",b[h+6:h+8])[0],h+24+struct.unpack("<H",b[h+20:h+22])[0]
import datetime; print("built",datetime.datetime.fromtimestamp(struct.unpack("<I",b[h+8:h+12])[0],datetime.timezone.utc)); S=[]
for i in range(k):
    n=b[o+40*i:o+40*i+8].rstrip(b"\0").decode("latin1"); sz,p=struct.unpack("<II",b[o+40*i+16:o+40*i+24]); S.append((p,p+sz,n)); print("section",n,p,p+sz)
res=[]
for a in range(0,len(b)-N,2*N):
    q=b[a:a+N]
    if np.frombuffer(q,np.uint8).std()<5: continue
    r=F.find(q)[0]; sh=np.frombuffer(q,np.uint8).reshape(-1,16)[rng.permutation(N//16)].tobytes(); s=F.find(sh)[0]; res.append((a,*r,s[0],r[1]+(a+N)*PER/R))
E0=np.array([r[4] for r in res]); L=float(max(E0,key=lambda e:(abs(E0-e)<.05).sum())); T=len(x)/R
inside=[r for r in res if L-r[0]*PER/R<T and L-(r[0]+N)*PER/R>0]; hit=[r for r in inside if abs(r[4]-L)<.05]
print(f"the line: last byte at {L-len(b)*PER/R:.2f} s, first byte would be at {L:.2f} s; LOCK's sound ends at {T:.2f} s, near byte {int((L-T)*R/PER)}")
print(len(res),"slices;",len(inside),"fall inside LOCK by that line;",len(hit),"of them found there unaided;",sum(abs(r[4]-L)<.05 for r in res if r not in inside),"of the others on the line")
print("best shuffled slice",max(abs(r[3]) for r in res))
print("position, section, best likeness anywhere, its second, best shuffled, distance from the line in s, likeness on the line")
for a,r,t,s,e in res:
    v=F.at(b[a:a+N])[0] if L-a*PER/R<T and L-(a+N)*PER/R>0 else []; i=int(round((L-(a+N)*PER/R)*2*R/PER)); on=max(v[max(0,i-80):i+80],default=0) if 0<=i<len(v) else float("nan"); print(a,next((n for p,q,n in S if p<=a<q),"-"),r,t,s,round(e-L,2),round(float(on),3))
