# From genuine UE 4 packages (versions 380-458, 28-byte imports): how often is each import (class, full path) present when its object name is in the
# name table? usage: imps.py heads_folder out.pkl      (heads_folder = first 90 KB of each file, named by git blob; list in genuine-files.tsv)
import sys,glob,os,struct,collections,pickle
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../ue4');import uasset as U
C=collections.Counter();NM=collections.Counter();n=used=sortd=0
for f in sorted(glob.glob(sys.argv[1]+'/*')):
    if f.endswith('.n'):continue
    b=open(f,'rb').read()
    try:o=U.parse(b)
    except Exception:continue
    if not 380<=o['ver']<=458 or o['isz']!=28 or o['eo']>len(b) or 'BlueprintGeneratedClass' not in o['names']:continue
    N=o['names'];im=[]
    try:
        for i in range(o['ic']):
            r=struct.unpack_from('<7i',b,o['io']+28*i);im.append((N[r[2]],r[4],N[r[5]]))
        path=lambda i:(path(-im[i][1]-1)+('\t')if im[i][1]<0 else '')+im[i][2]
        a=[(im[i][0],path(i)) for i in range(len(im))]
    except Exception:continue
    used+=1;C.update(set(a));NM.update(set(N));s=[c+' '+p.replace('\t','.') for c,p in a];sortd+=all(x.lower()<=y.lower() for x,y in zip(s,s[1:]))
pickle.dump((used,C,{m:NM[m] for m in {p.split('\t')[-1] for _,p in C}}),open(sys.argv[2],'wb'))
print('files',used,'with imports sorted by class and path',sortd,'distinct imports',len(C))
