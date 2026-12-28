# every season-15 clip against genuine files of about the right size: allm.py dir...
import sys,glob,os,pickle,numpy as np
import clips as C
B=np.arange(256)
def ul():
    t=[]
    for b in range(256):
        i=~b&255;v=(((i&15)<<3)+0x84)<<((i&0x70)>>4);t.append((0x84-v) if i&0x80 else (v-0x84))
    return np.array(t)/32768
C.TAB['ulaw']=ul()
nm={l.split()[0]:l.split()[1].split('/HEAD/')[-1] for f in('stock.txt','urls.txt') for l in open(f)}
F=[(os.path.getsize(f),f) for d in sys.argv[1:] for f in glob.glob(d+'/*') if '.' not in os.path.basename(f)]
d=pickle.load(open(C.P,'rb'))
for m,o in d.items():
    if 15 not in o['seasons']:continue
    a=o['a'][1600:].astype('f8');st=not(a.shape[1]==1 or abs(a[:,0]-a[:,1]).max()<1e-4);e=np.nonzero(abs(a).max(1)>.03)[0][-1]+1
    res=[];nt=0
    for enc in('u8','s8','alaw','ulaw','s16'):
        for ch in((2,) if st else (1,)):
            nb=e*ch*(2 if enc=='s16' else 1);s=a[:e].reshape(-1) if ch==2 else a[:e,0]
            for sz,f in F:
                if not nb-60<=sz<=nb+max(1500,.01*nb):continue
                b=open(f,'rb').read();nt+=1
                for ph in((0,1) if enc=='s16' or ch==2 else (0,)):
                    y=C.synth(b,enc,ch,ph)
                    for fr in(.1,.55,.85):
                        W=min(2000,len(s)//6);t=s[int(fr*len(s)):int(fr*len(s))+W]
                        if len(y)<W+10 or t.std()<.01:continue
                        r=C.ncc(y,t);i=int(r.argmax());res.append((round(float(r[i]),3),enc,fr,i-int(fr*len(s)),sz,nm.get(os.path.basename(f),f)))
    res.sort(reverse=True);print(m[:8],o['label'],'st' if st else 'mono',e,'tested',nt)
    for r in res[:4]:print('    ',r)
