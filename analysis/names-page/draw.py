"""The 56 title words of the accepted accounts in order of time: titles-in-time.png. Needs PIL; from this folder: python3 -B draw.py"""
import re
from PIL import Image,ImageDraw,ImageFont
from matplotlib import font_manager
F=lambda n,b=False: ImageFont.truetype(font_manager.findfont(font_manager.FontProperties(family='Noto Sans',weight='bold' if b else 'normal')),n)
NOT=set(re.search(r'neither: \d+: (.*)',open('words_test.txt').read())[1].upper().split())
rows=[l.rstrip('\n').split('\t') for l in open('titles.tsv')][1:]
P=(('2015','2015-01','2016-01'),('January to March 2016','2016-01','2016-04'),('April to July 2016','2016-04','2016-08'),('September to December 2016','2016-08','2017-01'),('January to September 2017','2017-01','2018-01'))
def lay(d):
    y=20
    for name,a,b in P:
        if d: d.text((30,y),name,font=F(34),fill='#a5a5a2')
        y+=50; x=30
        for t in [w for r in rows if a<=r[1]<b for w in r[0].split()]:
            w=F(38,True).getlength(t)
            if x+w>970: x=30; y+=52
            if d: d.text((x,y),t,font=F(38,True),fill='#ff8a3d' if t in NOT else '#f3f3f1')
            x+=w+26
        y+=80
    return y
h=int(lay(None))-10; im=Image.new('RGB',(1000,h),'#0c0c0c'); lay(ImageDraw.Draw(im)); im.save('titles-in-time.png',optimize=True); print(im.size)
