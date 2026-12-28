"""Scores any model file against SLIM's surface.   nice PYTHON -I -B analysis/slim-model/compare.py MODEL [MODEL...]      from the project folder; .obj .off .stl .ply .glb, .zip/.tar.gz/.gz of them, .npz (V, F). The file is read as data, never run.
Prints the overlap (IoU: points in both / points in either), its place among the models of scores.tsv, and the position found. A model that is the source should give 0.70 or more and lead all others by 0.10."""
import os,sys; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H); os.chdir(os.path.join(H,"..","..")); from lib import *
old=np.loadtxt(H+"/scores.tsv",delimiter="\t",skiprows=1,usecols=(0,1),comments=None) if os.path.exists(H+"/scores.tsv") else None; T=Target(slim())
for p in sys.argv[1:]:
    for n,V,F in models(p):
        if V is None: print(n,"-",F); continue
        for m in solids(n,V,F):
            a,b=T.match(m); print("%s | fill %s | right angles %.3f | free %.3f"%(n,m["fill"],a[0],b[0]),end="")
            if old is not None: print(" | higher than %.2f%% and %.2f%% of the %d models tried; their best %.3f and %.3f"%(100*(old[:,0]<a[0]).mean(),100*(old[:,1]<b[0]).mean(),len(old),old[:,0].max(),old[:,1].max()),end="")
            print("\n    scale %.1f boxes along the longest side; turn %s"%(b[2],np.round(b[1],2).tolist()))
