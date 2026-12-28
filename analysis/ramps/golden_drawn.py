"""Draws golden-text-pattern-and-drawn-phrase.png. Run with python3 -I."""
import sys; sys.path.insert(0, __file__.rpartition("/")[0] or ".")
from golden_words import *
d=np.abs(A-V).max(-1); y,x=np.nonzero(d>20); print(len(y),y.min(),y.max(),x.min(),x.max(),'max diff elsewhere',np.delete(d,[364,365,366],0).max())
# picture: pattern, then the four words drawn
Z=24; W=52; rows=[MM[:,2:2+W]]; T=np.zeros((3,W))
im=Image.new('L',(W*20,60),0)
f=ImageFont.truetype(B+'LiberationSans-Bold.ttf',40); t,h=f.getbbox('H')[1],f.getbbox('H')[3]-f.getbbox('H')[1]
for w,(a,b) in SLOT.items():
    bb=f.getbbox(w); q=Image.new('L',(bb[2]-bb[0],60),0); ImageDraw.Draw(q).text((-bb[0],0),w,255,f); im.paste(q.resize((round((b-a)*20),60)),(round((a-2)*20),0))
rows.append(np.asarray(im.resize((W,3),Image.BOX,box=(0,t,W*20,t+h)),float)); big=np.asarray(im.crop((0,t-3,W*20,t+h+3)).resize((W*Z,130)))
U=lambda a,m:np.asarray(Image.fromarray((a/a.max()*255).astype(np.uint8)).resize((W*Z,3*Z),m)); g_=np.full((8,W*Z),128,np.uint8)
Image.fromarray(np.concatenate([U(rows[0],0),g_,U(rows[0],Image.BICUBIC),g_,U(rows[1],0),g_,big])).save(OUT+'/golden-text-pattern-and-drawn-phrase.png')
print('whole line r = %.3f'%np.corrcoef(rows[0].ravel(),rows[1].ravel())[0,1])
