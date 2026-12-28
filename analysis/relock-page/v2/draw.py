"""Draws two-ways.png: silence in place of sound, and silence between pieces of sound.  A made-up wave, not RELOCK's.  From the project folder."""
import sys; sys.path.insert(0,"analysis/shorter-pages")
import numpy as np
from kit import *
im,d=sheet(1010); X0,W=30,940; t=np.linspace(0,1,2000); y=lambda u:.55*np.sin(2*np.pi*2.1*u+.3)+.35*np.sin(2*np.pi*5.3*u+1)
sc=W/1.2; n=6; on=1/n
def wave(a,b,x,cy,c):
    u=np.linspace(a,b,200); d.line([(x+(v-a)*sc,cy-75*y(v)) for v in u],fill=c,width=6)
def gap(x0,x1,cy): d.rectangle([x0,cy-88,x1,cy+88],fill="#6b431d"); d.line([x0,cy,x1,cy],fill=ORANGE,width=5)
cols=[BLUE,GREEN]
words(d,X0,55,"The sound before"); cy=165
for i in range(n): wave(i*on,(i+1)*on,X0+i*on*sc,cy,cols[i%2])
words(d,X0,345,"Replaced: the parts under the silence are lost",n=36); cy=455
g=on*.2
for i in range(n):
    wave(i*on,(i+1)*on-on/6,X0+i*on*sc,cy,cols[i%2]); gap(X0+((i+1)*on-on/6)*sc,X0+(i+1)*on*sc,cy)
words(d,X0,635,"Inserted: nothing is lost, and the sound lasts longer",n=36); cy=745
for i in range(n):
    x=X0+i*(on+g)*sc; wave(i*on,(i+1)*on,x,cy,cols[i%2]); gap(x+on*sc,x+(on+g)*sc,cy)
words(d,X0,910,"Brown: silence, one sixth of each period",DIM,34); words(d,X0,965,"RELOCK is like the lowest drawing",ORANGE,36)
im.save("analysis/relock-page/v2/two-ways.png",optimize=True)
