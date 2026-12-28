# The drawing without the depth: one flat grey per layer, outlines where the height jumps.   usage: python flat.py OUTDIR
import sys,io,contextlib,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
with contextlib.redirect_stdout(io.StringIO()): from face import *
b=~np.isnan(F); H=np.where(b,F,300.); e=[0,11,40,100,150,200,256,301]; g=[255,228,185,140,100,60,0]; k=np.digitize(H,e)-1
S=6; big=np.kron(H,np.ones((S,S))); big=nd.median_filter(nd.zoom(H,S,order=0),9); lab=np.digitize(big,e)-1; im=np.array(g)[lab].astype(float); im=nd.gaussian_filter(im,3)
hi,lo=nd.maximum_filter(nd.gaussian_filter(big,2.5),7),nd.minimum_filter(nd.gaussian_filter(big,2.5),7); line=np.clip((hi-lo-9)/12,0,1); f=nd.gaussian_filter((big<11)*1.,5); line=np.maximum(line,np.clip((nd.maximum_filter(f,5)-nd.minimum_filter(f,5)-.12)*6,0,.85)*(nd.gaussian_filter(big,3)<34));   # the slight step round the eyes and nose
A=im*(1-line); C=255*(1-line)
Image.fromarray(A.clip(0,255).astype("u1")).save(O+"/drawing-shaded.png"); Image.fromarray(C.astype("u1")).save(O+"/drawing-lines.png")
W=Image.new("L",(2*1536+20,2*1536+20),90)
for j,x in enumerate((A,C)): i=Image.fromarray(x.clip(0,255).astype("u1")); W.paste(i,(j*1556,0)); W.paste(i.transpose(0),(j*1556,1556))
W.resize((1546,1546),1).save(O+"/drawing-both-ways.png")
