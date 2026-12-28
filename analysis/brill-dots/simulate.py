"""python3 -B simulate.py AVG.npz SAMPLE.npz RULE OUT.npz [NUMBER] [SEED] : SIMULATED random dots, a baseline and not real data.
One simulated video for each real video in SAMPLE, with its background and quality step. RULE: grey rgb pure hsv, or rgb:LOW:HIGH, or half (rgb at half strength,
see-through). NUMBER: 10 (default), 9-11 or poisson. The environment variables CRF (18) and FILTER (none) change the first coding, the one before YouTube's; SECOND adds x264 settings to the second, PROFILE (baseline) and CAP (23) set its kind and coarsest step. Saves the averaged picture and the true dots."""
import sys,os,subprocess,colorsys,tempfile,numpy as np
SECOND=os.environ.get('SECOND',''); CRF=os.environ.get('CRF','18'); FILTER=['-vf',os.environ['FILTER']] if 'FILTER' in os.environ else []
D=np.load(sys.argv[1])['m']/100.; Z=np.load(sys.argv[2]); rule=sys.argv[3]; number=sys.argv[5] if len(sys.argv)>5 else '10'; g=np.random.default_rng(int(sys.argv[6]) if len(sys.argv)>6 else 7)
V=D if len(D)==len(Z['pick']) else D[Z['pick']]; bg=np.stack([np.median(V[:,:2500],1),np.median(V[:,2500:3125],1),np.median(V[:,3125:],1)],1); N=len(bg)
def rgb(yuv):
    y,u,v=(yuv[0]-16)*255/219,(yuv[1]-128)*255/224,(yuv[2]-128)*255/224; return np.clip([y+1.402*v,y-.344136*u-.714136*v,y+1.772*u],0,255)
def colour(k):
    if rule=='grey': return np.repeat(g.integers(0,256,(k,1)),3,1)
    if rule in('pure','hsv'): return np.array([colorsys.hsv_to_rgb(g.random(),*((1,1) if rule=='pure' else (g.random(),g.random()))) for _ in range(k)]).reshape(k,3)*255
    lo,hi=map(int,rule.split(':')[1:]) if ':' in rule else (0,255); return g.integers(lo,hi+1,(k,3))
J=[]
for i in range(N):
    k=10 if number=='10' else g.integers(9,12) if number=='9-11' else g.poisson(10)
    b=rgb(bg[i]); f=np.tile(np.rint(b),(2500,1)); p=g.integers(0,2500,k); c=colour(k)
    if rule=='half': c=(c+b)/2
    for q,x in zip(p,c): f[q]=np.rint(x)
    J.append((f.astype(np.uint8),p,c))
T=tempfile.mkdtemp(dir=os.path.dirname(os.path.abspath(sys.argv[4]))); L=50; M=np.zeros((N,3750),np.uint16)
Q=np.minimum(Z['qp'][:,0],int(os.environ.get('CAP','23')))   # the real coder starts some videos coarsely and refines them later; 23 gives the same smudges (bands.py)
for q,I in [(q,I) for q in np.unique(Q) for I in np.array_split(np.flatnonzero(Q==q),(Q==q).sum()//800+1)]:   # all videos of one quality step go through the coder in one stream, each starting afresh with a whole frame
    a,b=f'{T}/a.mp4',f'{T}/b.mp4'; R=['ffmpeg','-v','error','-nostdin','-y','-threads','1']; k=f'keyint={L}:min-keyint={L}:scenecut=0'
    subprocess.run(R+['-f','rawvideo','-pix_fmt','rgb24','-s','50x50','-r','25','-i','-',*FILTER,'-pix_fmt','yuv420p','-c:v','libx264','-crf',CRF,'-x264-params',k,'-threads','1',a],input=b''.join(J[i][0].tobytes()*L for i in I),check=True)
    subprocess.run(R+['-i',a,'-c:v','libx264','-profile:v',os.environ.get('PROFILE','baseline'),'-qp',str(q),'-x264-params',k+':ipratio=1'+SECOND,'-threads','1',b],check=True)
    o=subprocess.run(R+['-i',b,'-pix_fmt','yuv420p','-f','rawvideo','-'],capture_output=True,check=True).stdout; M[I]=np.rint(np.frombuffer(o,np.uint8).reshape(len(I),L,3750).mean(1)*100)
os.remove(a); os.remove(b); os.rmdir(T); n=np.array([len(j[1]) for j in J]); np.savez_compressed(sys.argv[4],m=M,n=n,place=np.concatenate([j[1] for j in J]),rgb=np.concatenate([j[2] for j in J]),bg=bg); print(rule,number,N)
