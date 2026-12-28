"""offset.py : season 17 as straightened (100 wide), with the cut between rows moved. Run from the project folder.
The pixels stay one sequence: what leaves a row at the right enters the next row at the left. The cut is put where the picture is darkest over the
lower part (rows 28 on), which is the part that holds together. Rule set before looking at the result; the other cuts are drawn as well."""
from PIL import Image, ImageDraw; import numpy as np
a=np.array(Image.open("findings/season17-straightened.png").convert("RGB"))[3::6,624+3::6]; h,w=a.shape[:2]; q=a.reshape(-1,3); print("pixels",w,"x",h)
d=a[28:].mean((0,2)); s=np.array([np.roll(d,-c)[[0,1,-1,-2]].mean() for c in range(w)]); k=int(s.argmin())
print("mean brightness of the columns beside the cut: as drawn %.0f, at the chosen cut %.0f (column %d); middle of all %.0f"%(s[0],s[k],k,np.median(s)))
def cut(k):
    p=np.full((h+1)*w*3,60,"u1").reshape(-1,3); lead=(w-k)%w; p[lead:lead+len(q)]=q; return p.reshape(h+1,w,3)
def big(x,z): return x.repeat(z,0).repeat(z,1)
def edge(x):       # likeness of the two sides of the cut, against neighbours inside: mean difference of colour
    x=x.astype(float)[29:60]; return np.abs(x[1:,0]-x[:-1,-1]).mean(), np.abs(x[:,1:]-x[:,:-1]).mean()
b=cut(k); print("difference of colour across the cut: as drawn %.1f, chosen %.1f, between neighbours inside %.1f"%(edge(cut(0))[0],edge(b)[0],edge(b)[1]))
Image.fromarray(big(b,12)).save("analysis/season17-offset/offset.png"); Image.fromarray(big(255-b,12)).save("analysis/season17-offset/offset-inverted.png")
S=Image.new("RGB",(4*410+10,3*285+10),(12,12,12)); D=ImageDraw.Draw(S)
for i in range(12):
    c=round(i*w/12); x,y=10+i%4*410,10+i//4*285; D.text((x,y),"cut at column %d"%c,fill=(240,240,240)); S.paste(Image.fromarray(big(255-cut(c),4)),(x,y+16))
S.save("analysis/season17-offset/all-cuts-inverted.png")
