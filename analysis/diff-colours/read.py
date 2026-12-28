"""DIFF read again by both colour rules, from the stored brightness and colour differences.   nice PYTHON -B analysis/diff-colours/read.py > analysis/diff-colours/read.txt
Mark, written first: if the label BT.709 is wrong, BT.601 brings red and blue nearer to multiples of 16 and leaves fewer than the 47 wrong characters known so far; if the damage comes from compression, both rules leave about as many."""
import subprocess,glob,re,numpy as np
F=[x for x in glob.glob('archive-org/**/*DIFF.webm',recursive=True)][0]
w,h=map(int,subprocess.run(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=width,height','-of','csv=p=0',F],capture_output=True,text=True).stdout.strip().strip(',').split(',')[:2])
raw=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',F,'-map','0:v:0','-fps_mode','passthrough','-pix_fmt','yuv420p','-f','rawvideo','-'],capture_output=True).stdout,np.uint8)
cw,ch=(w+1)//2,(h+1)//2; raw=raw.reshape(-1,w*h+2*cw*ch).astype(float); print('frames',len(raw),'size',w,h)
Y=np.median(raw[:,:w*h],1); U=np.median(raw[:,w*h:w*h+cw*ch],1); V=np.median(raw[:,w*h+cw*ch:],1)
Ym=raw[:,:w*h].mean(1); Um=raw[:,w*h:w*h+cw*ch].mean(1); Vm=raw[:,w*h+cw*ch:].mean(1)
def rgb(y,u,v,kr,kb):
    y=(y-16)*255/219; u=(u-128)*255/224; v=(v-128)*255/224; kg=1-kr-kb
    return np.stack([y+2*(1-kr)*v, y-2*kb*(1-kb)/kg*u-2*kr*(1-kr)/kg*v, y+2*(1-kb)*u],1)
speech=("Four score and seven years ago our fathers brought forth on this continent, a new nation, conceived in Liberty, and dedicated to the proposition that all men are created equal. Now we are engaged in a great civil war, testing whether that nation, or any nation so conceived and so dedicated, can long endure. We are met on a great battle-field of that war. We have come to dedicate a portion of that field, as a final resting place for those who here gave their lives that that nation might live. It is altogether fitting and proper that we should do this. But, in a larger sense, we can not dedicate -- we can not consecrate -- we can not hallow -- this ground. The brave men, living and dead, who struggled here, have consecrated it, far above our poor power to add or detract. The world will little note, nor long remember what we say here, but it can never forget what they did here. It is for us the living, rather, to be dedicated here to the unfinished work which they who fought here h")
import difflib
for est,(a,b,c) in (('median',(Y,U,V)),('mean',(Ym,Um,Vm))):
  for name,kr,kb in (('BT.709',.2126,.0722),('BT.601',.299,.114)):
    x=rgb(a,b,c,kr,kb); keep=np.arange(len(x))%6!=5; x=x[keep]
    q=lambda z: np.clip(np.round(z/16),0,15).astype(int)
    d=np.abs(x/16-np.round(x/16))*16; t=''.join(chr(16*i+j) if 32<=16*i+j<127 else '?' for i,j in zip(q(x[:,0]),q(x[:,2])))
    m=sum(k.size for k in difflib.SequenceMatcher(None,t,speech,False).get_matching_blocks())
    g=x[:,1]; dd=np.abs(np.diff(np.sort(g)))
    print(f"\n{est} {name}: distance from a multiple of 16: red {d[:,0].mean():.2f}, blue {d[:,2].mean():.2f}, green {d[:,1].mean():.2f} (chance 4.00); characters {len(t)}, agreeing with the speech {m} of {len(speech)}")
    print(' red below 0 or above 255: %.1f%%, green %.1f%%, blue %.1f%%'%tuple(100*((x<-1.5)|(x>256.5)).mean(0)),'| green: lowest %.1f highest %.1f mean %.1f'%(g.min(),g.max(),g.mean()))
    print(' green against red %.3f, against blue %.3f; distance from whole number %.3f (chance .25); share printable %.3f'%(np.corrcoef(g,x[:,0])[0,1],np.corrcoef(g,x[:,2])[0,1],np.abs(g-np.round(g)).mean(),((np.round(g)>=32)&(np.round(g)<127)).mean()))
    print(' ',t[:260])
