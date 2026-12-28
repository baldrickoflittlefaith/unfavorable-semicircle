"Figure of the slanted view, and where the panel's sharp features fall. usage: tilt_figure.py SHAPES.npz WORLDFOLDER OUTFOLDER OUT.png"
import sys, json; A=sys.argv; OUT=A[4]; sys.argv=["tilt.py",A[1],A[2],A[3],"none"]
from tilt import *; import shapes as S
from PIL import Image, ImageDraw, ImageFont
B="analysis/golden-map/"; e=json.load(open(B+"europe-tilt.json")); E=World(A[2]+"/earth.npz"); X1,Y1,n1,m1=cells(1); p=torch.tensor([e["p"]],device=dev); lo,la,_=view(p,X1[None],Y1[None],e["flat"]); lo,la=(np.degrees(v.cpu().numpy().reshape(n1,m1)) for v in (lo,la))
for t,y,x in (("top of the dark wedge at the right",173,306),("dark box, upper left corner",226,152),("dark box, upper right corner",242,290),("dark corner at the top",38,257),("foot of the dark area at the left",188,93)): print(f"{t}: row {y}, column {x} -> {la[y,x]:.1f} N {lo[y,x]:.1f} E")
near=lambda LO,LA: np.unravel_index(np.argmin((lo-LO)**2*.45+(la-LA)**2),lo.shape)
def coast(p,fl):
    L=E.sample(E.blur(11.,float(p[0,2].exp())),*view(p,X1[None],Y1[None],fl))[0].view(n1,m1).cpu().numpy(); b=L>.5; c=np.zeros_like(b); c[:,1:]|=b[:,1:]!=b[:,:-1]; c[1:]|=b[1:]!=b[:-1]; return b,c|np.roll(c,1,0)|np.roll(c,1,1)
def show(q,c): im=np.clip(q*1.25+12,0,255).astype(np.uint8); im[c]=im[c]*.3+np.array((90,145,185)); return Image.fromarray(im).resize((m1*2,n1*2),0)
P=S.P["PANEL"].copy(); red=(P[...,0]>64)&(P[...,1]<64)&(P[...,2]<64); b,c=coast(p,e["flat"]); f1=show(P,c); f0=show(P,c&False); d=ImageDraw.Draw(f1); ft=ImageFont.load_default(17)
for t,LO,LA in (("Brittany",-3.2,48.2),("England",-1.0,51.6),("Spain",-3.5,42.0),("Italy",10.5,43.7),("Adriatic",13.8,44.2),("Alps",9.5,46.6)):
    y,x=near(LO,LA); d.text((x*2,y*2),t,fill=(255,255,255),font=ft,anchor="mm",stroke_width=3,stroke_fill=(12,12,12))
q=p.clone(); q[0,4]=r(50); q[0,6]=math.log(1.5); b2,c2=coast(q,1); rng=np.random.default_rng(6); u=rng.random((n1,m1)); m=np.where(b2,u<.1,u<.0013); Q=P.copy(); Q[red]=0; Q[m&(Q.max(-1)<=64)]=(128,0,0); f2=show(Q,c2)
g=34; I=Image.new("RGB",(m1*4+36,(n1*2+g)*2+14),(12,12,12)); D=ImageDraw.Draw(I)
v=[l.split() for l in open(B+"tilt-windows.txt") if l.split()[0] in ("invented","earth")]; ct=[l for l in open(B+"tilt-controls.txt") if l.startswith("ours")]; ct=[(float(l.split("whole ")[1].split(",")[0]),float(l.split("held out ")[1].split(",")[0])) for l in ct]
F4=Image.new("RGB",(m1*2,n1*2),(12,12,12)); k=ImageDraw.Draw(F4); ux=lambda a: 70+(a-.7)/.3*660; uy=lambda a: 505-(a+.2)/1.2*480; s=ImageFont.load_default(15)
for a in (.7,.8,.9,1.): k.line([(ux(a),25),(ux(a),505)],fill=(42,42,42)); k.text((ux(a),520),f"{a:.1f}",fill=(170,170,170),font=s,anchor="mm")
for a in (0,.25,.5,.75,1.): k.line([(70,uy(a)),(730,uy(a))],fill=(42,42,42)); k.text((62,uy(a)),f"{a:.2f}",fill=(170,170,170),font=s,anchor="rm")
dot=lambda a,b,rr,col: k.ellipse([ux(a)-rr,uy(b)-rr,ux(a)+rr,uy(b)+rr],fill=col)
for n,a,b_ in v: dot(float(a),float(b_),3,(120,120,120) if n=="invented" else (95,160,215))
for a,b_ in ct: dot(a,b_,5,(150,225,130))
dot(e["whole"],e["held"],8,(240,95,80)); k.text((ux(e["whole"])+14,uy(e["held"])-12),"the panel on Europe",fill=(240,130,115),font=s)
for i,(t,col) in enumerate((("the panel on invented places",(150,150,150)),("the panel on real places elsewhere",(95,160,215)),("ten true slanted maps (ours)",(150,225,130)))): k.text((85,35+i*20),t,fill=col,font=s)
k.text((400,545),"fit of the whole panel (across); fit held out on halves (up)",fill=(190,190,190),font=s,anchor="mm")
for i,(im,t) in enumerate(((f0,"The panel, dots brightened"),(f1,"Best slanted view of Europe: tilt 1 degree. Blue: coast"),(f2,"Ours: a true map of that place at a slant of 50 degrees, as dots"),(F4,"Scores: 230 other places, and ten true maps"))):
    x,y=12+(i%2)*(m1*2+12),(i//2)*(n1*2+g)+g; I.paste(im,(x,y)); D.text((x,y-26),t,fill=(225,225,225),font=ft)
I.save(OUT,optimize=True)
