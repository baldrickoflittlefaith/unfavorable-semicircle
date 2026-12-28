# usage: match.py out.tsv  : best NCC of clip windows (name-table region) against each head file
import sys,glob,os,numpy as np;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import clips as C, parse as Pz
S=C.load();W={}
WIN={'8f9439bb':[0,400,800,1200,1600],'d66ea459':[0,400,800,1200,1600],'fa8ce465':[0,400,800,1200],'d23dbbbe':[0,250,500,750],'ff765913':[0,250,500,750]}
out=open(sys.argv[1],'w');files=[f for f in glob.glob(os.path.dirname(os.path.abspath(__file__))+'/heads/*') if '.' not in os.path.basename(f)]
for f in files:
    b=open(f,'rb').read()
    try:o=Pz.parse(b)
    except Exception:continue
    e=min(o['names_end'],60000);nb=b[o['no']:e]
    if len(nb)<900:continue
    r=[]
    for k,(enc,ch) in C.CL.items():
        L=400 if enc!='s16' else 250;best=(0,)
        for ph in((0,1) if (enc=='s16' or ch==2) else (0,)):
            y=C.synth(nb,enc,ch,ph)
            for w in WIN[k]:
                if len(y)<=L:continue
                q=C.ncc(y,S[k][w:w+L]);
                if ch==2:q=q[::2]
                i=int(q.argmax());best=max(best,(round(float(q[i]),3),w,i))
        r.append(best)
    print(os.path.basename(f),o['ver'],o['nc'],o['ic'],o['ec'],*[ '%s@%s:%s'%(x if len(x)==3 else (0,0,0)) for x in r],sep='\t',file=out)
