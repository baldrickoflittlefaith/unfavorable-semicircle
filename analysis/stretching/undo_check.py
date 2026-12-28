"""Does undo.py read the right slowing, and does the put-back sound lose the mark? undo_check.py WORK"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from make import *; import undo; from marks import cutmark
W=sys.argv[1]; x=np.concatenate([np.load(f'{W}/{n}.npy') for n in ('fdr','greensleeves')]).astype(float)
for s,secs in ((14.89,440),(4.25,300),(7.5,300)):
    y=codec(soundtouch(x[:int(secs*SR/s)+7000],s),'aac',W).astype(float); p,R,w,b=undo.follow(y,5160); g=R[:,1]>.8; D=np.where(g,R[:,0],np.median(R[g,0])); print(f'made {s}: read {5160/D.mean():.2f}; pieces matched {g.mean():.3f}; joins at {p}',flush=True)
for n in ('neo','form0','form1','form2'):
    q=np.load(f'{W}/{n}.npz')['sound'].astype(float)[:60*SR]; c=cutmark(q); print(n,'put back: strongest join step %.0f, strength %.1f'%(c['step'],c['z']),flush=True)
q=np.load(f'{W}/neo.npz')['sound']; run(['ffmpeg','-v','error','-y','-f','f32le','-ar','44100','-ac','1','-i','-','-af','volume=0.6','-b:a','128k',os.path.dirname(os.path.abspath(__file__))+'/neo-sound-unstretched.mp3'],q.astype('<f4').tobytes())
