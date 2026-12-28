"""R5 and R6 share the English passages: the wiki's own prose. HOLDOUT: noises grouped without text, then laid beside the poem and other passages."""
import subprocess,numpy as np,re,glob,sys
from collections import Counter
sr=11025; vid=sys.argv[1]
x=np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-i",vid,"-vn","-ar",str(sr),"-f","f32le","-"],stdout=subprocess.PIPE).stdout,np.float32)
ch=int(subprocess.run(["ffprobe","-v","error","-select_streams","a:0","-show_entries","stream=channels","-of","csv=p=0",vid],stdout=subprocess.PIPE,text=True).stdout.strip().strip(',')); x=x.reshape(-1,ch)[:,0]
L=1.000139*sr; s0=int(np.argmax(np.abs(x)>.2)); W=8192; n=5495
# feature without phase trouble: cyclic cross-correlation of a 8192-sample window with the first example of each group
F=[];lab=[];worst=1;other=0
for i in range(n):
    a=s0+int(round(i*L))+900; w=x[a:a+W].astype(np.float64)
    if len(w)<W: break
    w=(w-w.mean())/(np.linalg.norm(w-w.mean())+1e-9); f=np.fft.rfft(w)
    c=[np.roll(np.fft.irfft(f*np.conj(g),W),30)[:60].max() for g in F]
    if not c or max(c)<.6: F.append(f); lab.append(len(F)-1); other=max([other]+c)
    else:
        j=int(np.argmax(c)); lab.append(j); worst=min(worst,c[j]); other=max(other,sorted(c)[-2] if len(c)>1 else 0)
lab=np.array(lab); print('pieces',len(lab),'groups',len(F),'lowest likeness to own group %.3f, highest to another %.3f'%(worst,other))
same=[(np.mean(lab[d:]==lab[:-d]),d) for d in range(20,1500)]; print('best return distances',sorted(same)[::-1][:4])
page=open('wiki/pages/second-channel/holdout.md').read(); poem=[l for l in page.split('\n') if l.startswith('> ')]; poem=''.join(re.sub(r'<br>|\*\*|^> ','',l) for l in poem[:19]).replace('penmanshipInk','penmanship Ink'); print('poem',len(poem))
seq=lab[129:129+560]   # after the first 129 pieces; no text used to choose them: a stretch of 560, holds missing pieces
def score(t,q):  # share explained if each noise is given its commonest letter in t; and each letter its commonest noise
    c=Counter(zip(q,t)); a={};b={}
    for (u,v),k in c.items(): a[u]=max(a.get(u,0),k); b[v]=max(b.get(v,0),k)
    return min(sum(a.values()),sum(b.values()))/len(t)
q=lab[:120]                  # the opening
P=poem+poem
r=sorted(((score(P[o:o+120],q),o) for o in range(708)),reverse=True); print('opening 120 pieces, poem at every start: best',r[:3])
txt=' '.join(re.sub(r'[^A-Za-z ]','',re.sub(r'\[\[[^|\]]*\|','',open(p).read().split('---')[-1])) for p in glob.glob('wiki/pages/**/*.md',recursive=True)); txt=re.sub(r' +',' ',txt); rng=np.random.default_rng(5)
o=[score(txt[a:a+120],q) for a in rng.integers(0,len(txt)-200,20000)]; print('20,000 other passages of 120: highest %.3f mean %.3f'%(max(o),np.mean(o)))
# long stretches, allowing dropped pieces: walk through the poem cyclically, skipping text letters when needed
def follow(P,o,q,key):       # greedy with key known: how far
    pass
key={}; [key.setdefault(int(l),P[r[0][1]+i]) for i,l in enumerate(q)]
i=0;p=r[0][1];ok=bad=skip=jump=unk=0
T=poem*2
while i<len(lab):
    c=key.get(int(lab[i])); w=T[p%708]
    if c is None: key[int(lab[i])]=w; unk+=1; i+=1; p+=1; continue
    if c==w: ok+=1; i+=1; p+=1; continue
    # disagreement: one text letter missing? else jump to the place where the next 25 agree best
    nx=[key.get(int(v)) for v in lab[i:i+25]]; f=lambda s:sum(a==T[(s+j)%708] for j,a in enumerate(nx) if a)
    if f(p+1)>=.95*sum(a is not None for a in nx): p+=1; skip+=1; continue
    b=max(range(708),key=f)
    if f(b)>=.9*sum(a is not None for a in nx) and f(b)>f(p)+3: p=b; jump+=1; continue
    bad+=1; i+=1; p+=1
print('whole sound with the key of the opening: agree',ok,'disagree',bad,'letters missing',skip,'jumps',jump,'new noises named on the way',unk,'distinct letters',len(set(key.values())),'noises',len(key))
