"""python3 -B extra.py : lay the last 996 held BRILL videos over each other; how many cells differ from the background by more than a cut-off?"""
import glob,re,subprocess,numpy as np
F=sorted((int(m[1]),f) for f in glob.glob('archive-org/first-channel-clips/brill/*.mp4') if (m:=re.search(r'BRILL (\d+)-',f)) and int(m[1])<29274)[-996:]
D=[]
for n,f in F:
    b=subprocess.run(['ffmpeg','-v','error','-nostdin','-threads','1','-i','file:'+f,'-an','-frames:v','31','-pix_fmt','yuv420p','-f','rawvideo','-'],capture_output=True).stdout
    y=np.frombuffer(b[30*3750:30*3750+2500],np.uint8).astype(int); D.append(abs(y-int(np.median(y))))
D=np.array(D); top=D.argmax(1); print('numbers',F[0][0],F[-1][0],'distinct cells of the strongest spots',len(set(top)))
for t in (5,8,10,12,15,20,25,30,40): m=D>t; print('cut-off',t,': cells filled',m.any(0).sum(),', spots per video %.2f'%m.sum(1).mean(),', videos with none',(~m.any(1)).sum(),', with more than one',(m.sum(1)>1).sum())
