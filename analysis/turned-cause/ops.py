"""Blend modes against BRING: score of each, half A; the best again in half B   -> ops.txt.   PY -B ops.py FOLDER_FOR_TEMPORARY_FILES"""
import sys,subprocess; sys.path[:0]=["analysis/turned-cause"]
from decode import *
from PIL import Image
T=sys.argv[1]; cor=np.array(list(np.ndindex(2,2,2)))*1.; TX=np.nan_to_num(np.rot90(X)); tc=np.clip(TX,0,1); Tn=code(np.where(tc>.5,1,0)); clean=(abs(TX-(tc>.5))<.1).all(-1)
mid=ok&((X>.11)&(X<.89)).any(-1)&clean
def score(R,h):
    "R[p,c] = colour; share met by some P, only pairs that the operation changes"
    m=mid&h; f=X[m]; r=R[:,Tn[m]].transpose(1,0,2); return (abs(f[:,None]-r).max(2).min(1)<.1).mean()
def ref(a,b): 
    w=np.where((cor.min(1)==cor.max(1)),a,b)[:,None,None]; return (1-w)*cor[:,None]+w*cor[None]
print("pixels used, A and B",(mid&A).sum(),(mid&Bh).sum()); print("reference, two shares .18/.58: %.3f; one share: best %.3f; own middle steps only by chance (turned the other way) "%(score(ref(.18,.58),A),max(score(ref(a,a),A) for a in np.arange(.05,.96,.01))),end="")
sv=Tn.copy(); T3=np.nan_to_num(np.rot90(X,3)); Tn=code((T3>.5)*1); print("%.3f"%score(ref(.18,.58),A)); Tn=sv
Pi=(np.repeat(cor[:,None],8,1)*255).astype(np.uint8); Ci=(np.repeat(cor[None],8,0)*255).astype(np.uint8); Image.fromarray(Pi).save(T+"/p.png"); Image.fromarray(Ci).save(T+"/c.png")
modes=[m for m in subprocess.run(["magick","-list","compose"],capture_output=True,text=True).stdout.split() if m not in("Blur","Displace","Distort","None","Clear","Stereo","RMSE","SaliencyBlend","SeamlessBlend","Freeze","Interpolate")]
sp=["sRGB","RGB","HSL","HSB","HCL","Lab","YCbCr","Oklab"]; res=[]; bad=0; al=np.round(np.arange(.05,.96,.05),2)
for s in sp:
    for m in modes:
        for sw in(0,1):
            f=[T+"/p.png",T+"/c.png"][::-1 if sw else 1]
            q=subprocess.run(["magick",f[0],"-colorspace",s,"(",f[1],"-colorspace",s,")","-compose",m,"-composite","-set","colorspace",s,"-colorspace","sRGB","-alpha","off","-depth","16","rgb:-"],capture_output=True,stdin=subprocess.DEVNULL).stdout
            if len(q)!=8*8*6: bad+=1; continue
            R=np.frombuffer(q,"<u2").reshape(8,8,3)/65535.; 
            for nm,base in(("over the picture",cor[:,None]),("over the copy",cor[None])):
                for a in al: V=(1-a)*base+a*R; res.append((score(V,A),s,m,"copy below" if sw else "copy above",nm,float(a),V))
                # the same mixed in linear light
            for a in al: res.append((score(np.clip(.5+(R-.5)*a,0,1),A),s,m,"copy below" if sw else "copy above","contrast lowered",float(a),np.clip(.5+(R-.5)*a,0,1)))
def lin(v): return np.where(v<=.04045,v/12.92,((v+.055)/1.055)**2.4)
def gam(v): v=np.clip(v,0,1); return np.where(v<=.0031308,v*12.92,1.055*v**(1/2.4)-.055)
import colorsys
def via(to,back,a): return np.array([[back(*((1-a)*np.array(to(*p))+a*np.array(to(*c)))) for c in cor] for p in cor])
for a in np.arange(.02,.99,.02):
    a=round(float(a),2)
    for nm,V in(("average",(1-a)*cor[:,None]+a*cor[None]),("average in linear light",gam((1-a)*cor[:,None]+a*cor[None])),("average in HSV",via(colorsys.rgb_to_hsv,colorsys.hsv_to_rgb,a)),("average in HLS",via(colorsys.rgb_to_hls,colorsys.hls_to_rgb,a)),("average in YIQ",via(colorsys.rgb_to_yiq,colorsys.yiq_to_rgb,a))): res.append((score(V,A),"own",nm,"","",a,V))
for g in np.arange(.4,2.6,.2):
    for a in np.arange(.05,.96,.05): V=((1-a)*cor[:,None]+a*cor[None])**g; res.append((score(V,A),"own","average, gamma %.1f"%g,"","",round(float(a),2),V))
res.sort(key=lambda r:-r[0]); print("settings tried",len(res),"modes that gave no picture",bad); seen=set(); k=0
for r in res:
    if r[1:4] in seen: continue
    seen.add(r[1:4]); k+=1; print("  A %.3f B %.3f"%(r[0],score(r[6],Bh)),*r[1:6],"| white on black %.2f, red on black"%r[6][7,0,0],r[6][4,0].round(2),"red on white",r[6][4,7].round(2))
    if k==14: break
print("reference in B %.3f"%score(ref(.18,.58),Bh))
