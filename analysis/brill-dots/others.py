"""python3 -B others.py PROJECT TMP : step 6. Dots per video in other numbered series (up to 300 videos each, seed 1), and per frame in BRINE 0. Same rule as dots.py"""
import sys,os,glob,subprocess,csv,numpy as np; from dots import *; from average import one
P,W=sys.argv[1:3]; g=np.random.default_rng(1); A=P+'/archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/Twitter/'
S={d:sorted(glob.glob(glob.escape(A+d)+'/*.mp4')) for d in sorted(os.listdir(A)) if os.path.isdir(A+d)}
for r in csv.DictReader(open(P+'/analysis/videos.csv')):
    if r['series']=='unnamed': S.setdefault('original series, season %02d'%int(r['season']),[]).append(r['path'])
def tell(n,Y,extra=''):
    v,q,d,b=find(Y); c=np.bincount(v,minlength=len(Y)); k=b>=40
    print(f"{n:34s} {len(Y):5d} looked at{extra}; dots each: mean {c.mean():.2f}, most common {np.bincount(c).argmax()} ({np.mean(c==np.bincount(c).argmax())*100:.0f}%), range {c.min()}-{c.max()}; "+(f"backgrounds of 40 or more ({k.sum()}): mean {c[k].mean():.2f}, one dot in {np.mean(c[k]==1)*100:.0f}%; " if k.any() else '')+(f"lighter than background {np.mean(d>0)*100:.0f}%" if len(d) else ''),flush=True)
for n,F in S.items():
    if not F: continue
    F=[F[i] for i in np.sort(g.choice(len(F),min(300,len(F)),replace=False))]; R=[one(f) for f in F]; M=np.array([m for m,k in R if k]); 
    if len(M): tell(n,M[:,:2500].reshape(-1,50,50)/100.,f' ({len(F)-len(M)} not 50 x 50)')
    else: print(n,'not 50 x 50')
for n in (0,7,15):
    f=glob.glob(P+f'/brine/BRINE {n}-*')[0]; Y=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-nostdin','-threads','1','-i','file:'+f,'-an','-fps_mode','passthrough','-pix_fmt','gray','-f','rawvideo','-'],capture_output=True).stdout,np.uint8).reshape(-1,50,50).astype(np.float32); tell(f'BRINE {n}, frame by frame',Y)
    np.save(W+f'/brine{n}.npy',Y[1000:1012].astype(np.uint8))
D=P+'/archive-org/unfavorablesemicircle_201912/youtube2/'; F=sorted(glob.glob(D+'*BRILL 500*')); R=[one(f) for f in F]; M=np.array([m for m,k in R if k])
if len(M): tell('BRILL 50000 to 50099',M[:,:2500].reshape(-1,50,50)/100.,f' ({len(F)-len(M)} not 50 x 50)')
f=glob.glob(P+'/archive-org/first-channel-clips/brill/*37067*.mp4')[0]; b=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','file:'+f,'-an','-vf','crop=720:720,scale=50:50:flags=area','-pix_fmt','gray','-f','rawvideo','-'],capture_output=True).stdout,np.uint8).reshape(-1,50,50); tell('BRILL 37067, a copy at 720 lines',b.mean(0,keepdims=True).astype(np.float32))
