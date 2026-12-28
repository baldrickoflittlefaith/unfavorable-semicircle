# expands (R:id) reddit and (Y:id) youtube shorthands in hand-written pages, and installs them
from pathlib import Path as _Path; PROJECT = str(_Path(__file__).resolve().parents[3])
import re,glob,os,sys
P=PROJECT + '/'
u={}
for f in glob.glob(P+'sources/community-wiki/docs/*.md'):
    for m in re.finditer(r'https://www\.reddit\.com/r/UnfavorableSemicircle/comments/(\w+)/[\w%-]*/?',open(f).read()): u.setdefault(m[1],m[0])
def R(m):
    if m[1] not in u: print('unknown reddit',m[1])
    return '('+u.get(m[1],'')+')'
for f in glob.glob('*/*.md'):
    t=re.sub(r'\(R:(\w+)\)',R,open(f).read()); t=re.sub(r'\(Y:([\w-]+)\)',r'(https://youtu.be/\1)',t)
    open(P+'wiki/pages/'+f,'w').write(t)
