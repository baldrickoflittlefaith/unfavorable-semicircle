"""Cross-check without colours: are pauses between uploads longer where the chosen layout puts a lost video? Mean pause (cut at 3 times the middle one), against the same gaps moved along the season by 50 or more videos (all shifts in steps of 7).
Also the end: how full the last row is, and round sizes. Season, width and program from season-*-rule2.txt."""
import sys,glob,re;sys.path.insert(0,'analysis/straighten')
from st import *
print('season width program | gaps at | pause at gaps, elsewhere (s) | moved gaps as high | rows from the first held video, last row filled to')
for f in sorted(glob.glob(H+'/season-*-rule2.txt')):
    m=re.search(r'season (\w+), (\d+) wide. Rule 2 draws it by the (\w+)',open(f).read())
    if not m: print(f.split('/')[-1],'no result'); continue
    S,W,k=m[1],int(m[2]),m[3]; ok='PASSED' in open(f).read(); q=f'{TMP}/layout-{S}-{W}-{k}.npz'
    if not os.path.exists(q): q=f'{TMP}/layout-{S}-{W}.npz'; k+='(mixed layout)'
    z=np.load(q); t=z['t']; m_=np.minimum(t[:,0],t[:,1]-back(S)); d=np.diff(m_).astype(float); d=np.clip(d,0,3*np.median(d)); r=np.diff(z['pos'].astype(int))-1; g=r>0; a=d[g].mean(); n=len(d)
    c=np.array([d[np.roll(g,s)].mean() for s in range(50,n-50,7)]); p=(1+(c>=a).sum())/(1+len(c)); e=int(z['pos'][-1]-z['pos'][0]+1)
    print(f'{S:3} {W:3} {k} | {g.sum()} | {a:.2f}, {d[~g].mean():.2f} | {p:.3f} | {e} places = {e//W} rows + {e%W} | control {"passed" if ok else "FAILED"}')
