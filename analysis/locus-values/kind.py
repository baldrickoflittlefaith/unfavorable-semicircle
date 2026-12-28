import numpy as np,sys,re
for f in sys.argv[1:]:
    b=np.fromfile(f,"u1"); B=65536; o=""
    for i in range(0,len(b)-B+1,B):
        c=b[i:i+B]; p=np.bincount(c,minlength=256)/B; e=-(p[p>0]*np.log2(p[p>0])).sum(); s=c.tobytes()
        x64=len(re.findall(rb"[\x40-\x4f][\x89-\x8d]",s)); cc=(c==0xe8).mean(); z=(c==0).mean(); t=((c>=32)&(c<127)).mean()
        o+= "Z" if z>.6 else "c" if e>7.9 else "T" if t>.75 else "8" if x64>1500 else "3" if cc>.004 and z<.4 else "."
    print(f.split("/")[-1],len(b),o)
