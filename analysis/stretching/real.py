"""The same marks in the five sounds. real.py PART(0 or 1)"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np, subprocess, marks
P=os.path.dirname(os.path.abspath(__file__))+'/../../'; A=P+'archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/Third YouTube/'; C=P+'archive-org/unfavorablesemicircle_201912/youtube2/'
def read(f,a,d,side):
    b=subprocess.run(['ffmpeg','-nostdin','-v','error','-threads','1','-ss',str(a),'-t',str(d),'-i',f,'-vn','-ar','44100','-f','f32le','-']+[],capture_output=True,check=True).stdout; n=int(subprocess.run(['ffprobe','-v','error','-select_streams','a:0','-show_entries','stream=channels','-of','csv=p=0',f],capture_output=True,text=True).stdout.strip().split(',')[0]); y=np.frombuffer(b,'<f4').reshape(-1,n).astype(float); return y[:,int((y**2).sum(0).argmax()) if side is None else min(side,n-1)]      # None: the louder side
J=[('NEO',A+'♐NEO.mp4',a,56,0) for a in range(0,449,56)]+[('NEO right',A+'♐NEO.mp4',a,56,1) for a in (0,224)]
for i in range(3): J+=[(f'FORM {i}',A+f'FORM series/♐FORM {i}.mp4',a,60,0) for a in np.linspace(30,3700,8).round()]
for l in open(P+'analysis/flash-timing/limit-sounds.tsv').read().splitlines()[1:]:
    q=l.split('\t'); J.append((f'LIMIT {q[0]}',P+'one-offs/second-channel/LIMIT-lWOQ1qEzM0c.webm',float(q[9]),min(60,float(q[3])),None))
J+=[('HARVEST',P+'one-offs/second-channel/♐HARVEST-Zi0Xvn2AeFc.webm',a,60,0) for a in np.linspace(60,34900,16).round()]
J+=[('CLEAN 0 42s',C+'♐CLEAN 0-RqJooF8SNL8.webm',42.3,42,0),('CLEAN 1 169s',C+'♐CLEAN 1-hgFnQt3hP3k.webm',169,60,0),('CLEAN 0 330s',C+'♐CLEAN 0-RqJooF8SNL8.webm',726,60,0),('CLEAN 0 11s',C+'♐CLEAN 0-RqJooF8SNL8.webm',10.6,10.5,0)]
if __name__=='__main__':
    for i,(n,f,a,d,s) in enumerate(J):
        if i%2!=int(sys.argv[1]): continue
        x=read(f,a,d,s)
        if len(x)<60000 or np.abs(x).max()<1e-4: print(n,a,'silent or too short',len(x)/44100,sep='\t',flush=True); continue
        print(n,'%.1f'%a,'%.1f dB'%(10*np.log10((x**2).mean())),marks.line(*marks.allmarks(x)),sep='\t',flush=True)
