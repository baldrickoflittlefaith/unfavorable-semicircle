"""holdout_box.py POINTS.tsv PUB.pkl : the second heard stretch of HOLDOUT laid on the same box of public index 629 (windows of 100 bytes, best shift from -30 to 80)"""
import sys, re, struct

from index import *
q=pickle.load(open(sys.argv[2],"rb")); P=np.array([float(l.split("\t")[1]) for l in open(sys.argv[1]) if l[0].isdigit()])-1; f=P[::2]; A0=5152//2+21
b=q[629][1]; x=np.frombuffer(b,'u1').astype(float)
for m in re.finditer(rb"\x11\0\0\0AddMovementInput\0",b):
    a=m.start()+4; s=b.find(b"\x0c\0\0\0Scale Value\0",a); print('box number',struct.unpack_from('<I',b,a-21)[0],'SV number',struct.unpack_from('<I',b,s-17)[0], 'dist',s-m.start())
    out=[]
    for w in range(-900,2100,100):
        h=f[A0+w:A0+w+100]; k=np.isfinite(h)
        if k.sum()<60: out.append((w,'-')); continue
        r=[(np.corrcoef(h[k],x[a+w+d:a+w+d+100][k])[0,1],d) for d in range(-30,81)]; out.append((w,round(max(r)[0],2),max(r)[1]))
    print(out)
e=entries(b); i=[k for k,x_ in enumerate(e) if x_[5]==b'AddMovementInput'][0]; print([(x_[0],x_[5].decode('latin1')[:16]) for x_ in e[i-12:i+60]])
