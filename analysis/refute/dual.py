"""R6. DUAL 5: heights of the quiet parts by own code, then a straight line from letter numbers to heights."""
import subprocess,numpy as np,glob,re
from scipy.ndimage import uniform_filter1d
f=glob.glob('archive-org/unfavorablesemicircle_201912/youtube2/*DUAL 5*.mp4')[0]; sr=2000
x=np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-i",f,"-vn","-af","aresample=2000","-f","f32le","-"],stdout=subprocess.PIPE).stdout,np.float32).reshape(-1,2)[:,0].astype(float)
m=uniform_filter1d(x,100); sd=np.sqrt(np.maximum(uniform_filter1d(x*x,1000)-uniform_filter1d(x,1000)**2,0)); d=np.abs(m-np.roll(m,60)); quiet=(np.abs(np.gradient(uniform_filter1d(m,200)))<2e-6*5)&(uniform_filter1d((x-m)**2,400)<1e-6)
print('quiet share %.3f'%quiet.mean())
runs=[];i=0;q=np.flatnonzero(np.diff(np.r_[0,quiet.astype(int),0])).reshape(-1,2)
for a,b in q:
    if b-a>1000: runs.append((a/sr,(b-a)/sr,np.median(m[a+200:b-200])))
print('flat pieces',len(runs)); g=[]; 
for r in runs:
    if g and r[0]-g[-1][-1][0]-g[-1][-1][1]<1.0: g[-1].append(r)
    else: g.append([r])
print('lengths of the groups',[len(a) for a in g])
for a in g[:2]: print([(round(p[0],2),round(p[1],2),round(p[2],5)) for p in a])
# CHANGE after a first run: my detector loses the first height, which touches the loud noise, so 16 heights are found per group. The first letter is kept as a test: calculated from the line, then measured.
S='HEREISALWAYSMORE'; G=[a for a in g if len(a)==16]; full=[np.array([p[2] for p in a]) for a in G]; print('groups of 16:',len(full),'largest spread of one height between groups %.5f'%np.std(full,0).max())
H=np.mean(full,0); n=np.array([ord(c) for c in S],float); print('heights',H.round(5))
def res(N): # rms distance from a straight line, as share of the spread
    N=N-N.mean(-1,keepdims=True); h=H-H.mean(); b=(N*h).sum(-1)/np.maximum((N*N).sum(-1),1e-9); return np.sqrt(((h-b[...,None]*N)**2).mean(-1))/h.std(),b
v,b=res(n[None]); a0=H.mean()-b[0]*n.mean(); print('sentence: residual %.4f of the spread; unit %.6f; silence at number %.2f'%(v[0],b[0],-a0/b[0]))
t=re.sub('[^A-Z]','',' '.join(re.sub(r'\[\[[^|\]]*\|','',open(p).read().split('---')[-1]) for p in glob.glob('wiki/pages/**/*.md',recursive=True) if 'dual' not in p and 'golden' not in p).upper()).replace(S,''); A=np.frombuffer(t.encode(),np.uint8).astype(float); rng=np.random.default_rng(3)
Z=np.lib.stride_tricks.sliding_window_view(A,16); w=np.concatenate([res(Z[i:i+20000])[0] for i in range(0,len(Z),20000)]); print('every passage of 16 letters of the wiki: %d, best residual %.3f, '%(len(w),w.min()),t[w.argmin():w.argmin()+16],'| under 0.3:',(w<.3).sum())
P=np.stack([rng.permutation(n) for _ in range(200000)]); w=res(P)[0]; print('200,000 other orders of the sentence: best %.3f'%w.min())

first=[np.median(m[int((a[0][0]-1.3)*sr):int((a[0][0]-0.7)*sr)]) for a in G]; print('height before the 16: %.5f (spread %.5f) = number %.2f; the sentence asks for T = 84'%(np.median(first),np.std(first),(np.median(first)-a0)/b[0]))
