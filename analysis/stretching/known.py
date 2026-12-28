"""Make each comparison sound, measure it, name it. known.py WORK train|test PART(0 or 1)     WORK holds the sources (make.py WORK sources)"""
import sys,os,shutil; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from make import *; import marks
W,which,part=sys.argv[1],sys.argv[2],int(sys.argv[3]); T=f'{W}/tmp{which}{part}'; os.makedirs(T,exist_ok=True)
for n in ('saints','joy','greensleeves','robotvoice','alsavoice','fdr'): shutil.copy(f'{W}/{n}.npy',T)
for i,p in enumerate(plan(which)):
    if i%2!=part: continue
    n,src,how,s,half,c=p
    if how=='paul' and half==1024: half=2048                # 1024 is also AAC's and Vorbis's own block, so it can't be seen; not claimed
    x=build((n,src,how,s,half,c),T).astype(float); print(KIND[how],how,src,s,half if how=='paul' else '-',c,marks.line(*marks.allmarks(x)),sep='\t',flush=True)
shutil.rmtree(T)
