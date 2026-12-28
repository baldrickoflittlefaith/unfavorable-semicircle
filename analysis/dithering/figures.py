"Pictures for the pages."
from methods import *
D="analysis/dithering/"
def row(L,n,z):
    h=max(a.shape[0] for a in L)*z;g=12;im=Image.new("RGB",(sum(a.shape[1]*z+g for a in L)-g,h),(110,110,110));x=0
    for a in L: im.paste(Image.fromarray(np.clip(a,0,255).astype(np.uint8)).resize((a.shape[1]*z,a.shape[0]*z),0),(x,0));x+=a.shape[1]*z+g
    im.save(D+n)
a=P["GOLDEN BL"];d=smooth(dots(a)[...,:3],2.5)*255; pal=PAL["8 pure"].astype(np.float32); r=np.random.default_rng(1)
t=thresh(d.astype(np.float32),r.random(d.shape[:2]+(1,)),pal,255); K,dv=ED["Floyd-Steinberg"]; f=diffuse(d.astype(np.float32),np.ascontiguousarray(pal),np.array(K,np.int64),dv,False)
c=(slice(195,285),slice(215,315)); row([a[c],t[c],f[c]],"fig-golden-bl-real-random-floyd.png",6)
w=H7[2:320,0:373]; row([w[1::2,1::2],w[::2,::2]],"fig-harvest-tl-two-pictures.png",4)
w=P["GOLDEN TR"]; row([w[1::2,1::2],w[::2,::2]],"fig-golden-tr-two-pictures.png",4)

