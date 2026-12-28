"""chain2.py WORK [quick] : one path through FORM 0, 1 and 2 at once. Uses the fit tables of path.py. Needs a graphics card."""
import sys,os,subprocess; import numpy as np,torch; H=os.path.dirname(os.path.abspath(__file__)); W=sys.argv[1]; O=1103
if len(sys.argv)>2:                                                      # chain2.py WORK formN : write that table and stop
    src=open(H+'/path.py').read(); src=src[:src.index("TAB={}")]; g={'__file__':H+'/path.py','__name__':'x'}; exec(src,g); del g['xs']; K=g['K']; t=np.empty((K,2*O-1),'f2')
    for k in range(0,K,2000): t[k:k+2000]=g['table'](1219.77,np.arange(k,min(K,k+2000)))
    np.save(f'{W}/tab_{sys.argv[2]}.npy',t); sys.exit()
for n in ('form0','form1','form2'):
    if not os.path.exists(f'{W}/tab_{n}.npy'): subprocess.run([sys.executable,'-B',__file__,W,n],check=True)
T=[torch.tensor(np.load(f'{W}/tab_form{i}.npy'),device='cuda') for i in range(3)]; T[1]=T[1][1:]; G=[torch.log(torch.clamp(1.02-t.float(),min=.02)).half() for t in T]; del T
r0=1220; o=torch.arange(O,device='cuda'); base=o[:,None]-o[None,:]; IX={f:(base+f+O-1).clamp(0,2*O-2) for f in range(-3,4)}
def run(D,seams):
    """seams: None = free, else (distance, steps) from the last piece of one video to the first used piece of the next"""
    k=0; v=torch.zeros(O,device='cuda'); tot=0.
    for i in range(3):
        if i:
            if seams is None: v=v.max().expand(O).clone()
            else:
                d,s=seams[i-1]; a=int(round((k+s)*D))-int(round(k*D)); sh=d-a; k+=s; w=torch.full((O,),-1e9,device='cuda')             # new place = old place + distance - steps x D ; 4 samples of play
                for e in range(-4,5):
                    z=sh+e; lo=max(0,z); hi=min(O,O+z)
                    if hi>lo: w[lo:hi]=torch.maximum(w[lo:hi],v[lo-z:hi-z])
                v=w
        for row in G[i].split(1):
            f=int(round((k+1)*D))-int(round(k*D))-r0; v=(v[None,:]-row[0].float()[IX[f]]).amax(1); k+=1
        x=float(v.max()); tot+=x; v=v-x
    return tot
M=[(2288,2),(959,1)]
for D in (1219.76,1219.7625,1219.765,1219.7675,1219.77,1219.7725,1219.775): a,b=run(D,None),run(D,M); print('step %.4f: seams free %.1f, seams as measured %.1f, loss %.1f'%(D,a,b,a-b),flush=True)
for D in (1219.765,1219.7675,1219.77):
    for e in (-400,-200,-100,100,200,400): print('step %.4f, seams wrong by %d: first %.1f, second %.1f'%(D,e,run(D,[(2288+e,2),M[1]]),run(D,[M[0],(959+e,1)])),flush=True)
