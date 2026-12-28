"""Figures: each season as posted, with gaps from times, with gaps from colours (100 wide); and season 17's straightness against width"""
from common import *
from PIL import Image,ImageDraw,ImageFont
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib import font_manager
F=ImageFont.truetype(font_manager.findfont('DejaVu Sans'),17); GAP=(255,0,255)
NAMES=(('as_posted','As posted'),('times_only','Gaps from upload times'),('colours_only','Gaps from colours'))
for s in (17,16):
    x,t=season(s); z=np.load(f'{TMP}/main_{s}.npz'); P=[picture(x,z[k],100,GAP) for k,_ in NAMES]; k=5; h=max(map(len,P)); im=Image.new('RGB',(3*100*k+4*20,h*k+50),(255,255,255)); d=ImageDraw.Draw(im)
    for i,(p,(_,nm)) in enumerate(zip(P,NAMES)): X=20+i*(100*k+20); d.text((X,14),nm,font=F,fill=(11,11,11)); im.paste(Image.fromarray(p).resize((100*k,len(p)*k),0),(X,42))
    im.save(f'{H}/season{s}-before-after.png'); print(s,im.size)
fig,ax=plt.subplots(figsize=(9,4.6),facecolor='#ffffff'); ax.set_facecolor('#ffffff')
for nm,lab,c in (('colours_only','Gaps from colours','#257de0'),('colours_with_times','Colours and times','#f47230'),('times_only','Gaps from times','#00b894')):
    z=np.load(f'{TMP}/width_17_{nm}.npz'); ax.plot(z['W'],z['al'],color=c,lw=2,label=lab,solid_capstyle='round')
ax.axhline(0,color='#c3c2b7',lw=1); ax.grid(axis='y',color='#e1e0d9',lw=.7); ax.set_axisbelow(True)
for q in ('top','right','left','bottom'): ax.spines[q].set_visible(False)
ax.tick_params(colors='#52514e',length=0); ax.set_xlabel('Row width tried (videos)',color='#52514e'); ax.set_ylabel('Straightness',color='#52514e'); ax.set_xlim(85,120); ax.set_ylim(-.15,.7)
ax.set_title('Season 17: no width stands out',loc='left',color='#0b0b0b',fontsize=13,pad=30); ax.legend(frameon=False,ncol=3,loc='lower left',bbox_to_anchor=(-.01,1.0),labelcolor='#52514e'); fig.tight_layout(); fig.savefig(f'{H}/season17-widths.png',dpi=130)
