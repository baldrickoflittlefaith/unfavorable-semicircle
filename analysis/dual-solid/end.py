"""M0: which planes between the big boxes does DUAL's tail reach?  PYTHON -B end.py FACES"""
from work import *
W=sys.argv[1]; T=tris(W); u=unit(T.mean(1)); b=box(u,1); v=(u-.5)*SIDE; N=len(T)
print("counts in the 8 boxes, whole list",np.bincount(b,minlength=8)); g=[np.bincount(b[i:i+200],minlength=8) for i in range(0,N,200)]; print("first box by 200s:","".join(str(x.argmax()) for x in g)[-60:])
for i in range(195000,N,100): x=v[i:i+100]; print(i,"boxes",np.bincount(b[i:i+100],minlength=8),"median distance from the three middle planes",np.median(np.abs(x),0).round(1),"| within 2 levels",(np.abs(x)<2).mean(0).round(2))
print("whole solid: triangles within 0.7 level of plane 1, 2, 3, by quarter (boxes on both sides together)")
for a in range(3): o=[k for k in range(3) if k!=a]; w=np.abs(v[:,a])<.7; print("  plane",a+1,np.bincount((v[w][:,o[0]]>0)*2+(v[w][:,o[1]]>0),minlength=4),"of them in the tail",np.bincount(((v[:,o[0]]>0)*2+(v[:,o[1]]>0))[w&(np.arange(N)>=195300)],minlength=4))
