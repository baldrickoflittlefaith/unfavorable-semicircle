# Added after the answers: where does a place other than 1 or 48 come from?   python3 -I again.py WORK > again.txt
# a) comparison: the MP3 of a public tune inside an MP4 as AAC, decoded with and without the MP4's note of how much to trim
# b) every video we hold in two formats: the place in each
import os,sys,re,subprocess; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); sys.argv=[sys.argv[0],'0','1',sys.argv[1]]
import numpy as np, lib, survey as s
W=sys.argv[3]; x=np.fromfile(W+'/saints_0.f32','f4').tobytes(); I=['ffmpeg','-v','error','-y']
subprocess.run(I+['-f','f32le','-ar','44100','-ac','1','-i','-','-c:a','libmp3lame','-b:a','128k',W+'/q.mp3'],input=x); subprocess.run(I+['-i',W+'/q.mp3','-c:a','aac','-b:a','128k',W+'/q.mp4'])
for n,o in(('trimmed',[]),('not trimmed',['-ignore_editlist','1','-flags2','+skip_manual'])):
    b=subprocess.run(['ffmpeg','-v','error',*o,'-i',W+'/q.mp4','-ac','2','-f','f32le','-'],capture_output=True).stdout; y=np.frombuffer(b,'<f4').reshape(-1,2); z,k,_=lib.grid(y[:,0]); print('MP3 (48) then AAC in MP4,',n,'z %.1f place %d'%(z,k))
R=[l.rstrip('\n').split('\t') for l in open(lib.H+'/inventory.tsv')][1:]; F={}
for r in R:
    if r[0]=='second' and len(r)==10 and r[9]: F.setdefault(os.path.splitext(os.path.basename(r[1]))[0],[]).append(r)
for n,v in F.items():
    if len({r[1][-4:] for r in v})<2: continue
    for r in v:
        f=s.P+r[1]; q=int(r[5]); reg,_,_=s.regions(f,q); c=s.cut(f,q,[a for a,_ in reg if a>=0]); print(n,r[4],*['%.1f@%d/%d%s'%s.one(c[a],q)[0] for a,_ in reg if a>=0],flush=True)
# c) sounds near the mark, or with two places: every 13-second stretch in turn, best place in each (44.1 kHz), and the four highest places overall
for key in('RESQEN','SQEN.mp4','MAX_TEND','FOND 0-','984586-','♐LOCK-','♐GEN'):
    r=next(r for r in R if key in r[1] and len(r)==10 and r[9] and not(key=='SQEN.mp4' and 'RESQEN' in r[1])); f=s.P+r[1]; q=int(r[5]); P={}; U={}; n=0
    A=np.concatenate([a for a,_ in zip(s.stream(f,q),range(330))])                       # up to about 28 minutes
    A=s.to(A,q,44100); step=max(s.N,len(A)//40//576*576)
    for o in range(0,max(1,len(A)-300*576),step):
        for side,v in lib.views(A[o:o+s.N]).items():
            if np.ptp(v)<.002 or len(v)<300*576: continue
            z,k,u=lib.grid(v,1000); P.setdefault(side,[]).append((z,k)); U[side]=U.get(side,0)+u/u.std()
    for side,v in P.items():
        u=U[side]; far=np.abs((np.arange(576)-u.argmax()+288)%576-288)>3; print(r[1].split('/')[-1][:24],side,len(v),'stretches; reach 6:',sum(z>=6 for z,_ in v),'at',sorted({k for z,k in v if z>=6})[:12],'| together: '+' '.join('%.1f@%d'%((u[i]-u[far].mean())/u[far].std(),i) for i in np.argsort(-u)[:5]),flush=True)
