exec(open('icons.py').read().split(chr(10)+'if __name__')[0])
rows=list(csv.DictReader(open(P+"/analysis/sn-clock/verdict-BE.tsv"),delimiter="\t"))
def get(t,s,a):
    r=min([r for r in rows if r["track"]==t and r["side"]==s],key=lambda r:abs(float(r["start"])-a)); R=float(r["rate"]); x=dec(P+"/stabilitory-newing-BELT/⊕BELT %s.mp4"%t[2:],"LR".index(s)); st,l=float(r["start"]),float(r["length"]); return read(x[int(st*48000):int((st+l)*48000)],R),R,l
def im(u,w,k):
    lo,hi=np.percentile(u,(1,99)); u=np.clip((u-lo)/(hi-lo)*255,0,255).astype(np.uint8); h=len(u)//w; return np.kron(u[:h*w].reshape(h,w),np.ones((k,k),np.uint8))
def put(L,f):
    H=max(i.shape[0] for i in L); Image.fromarray(np.concatenate([np.pad(i,((0,H-i.shape[0]),(0,10)),constant_values=128) for i in L],1)).save(W+"/"+f)
if __name__=="__main__":
    v,R,l=get("BE22","L",30.18); print(len(v),R,l); u=v[:14000]; put([im(u[0::2],34,5),im(u[1::2],34,5),im(u,68,5),im(u[0::2],35,5)],"b22.png")
    v,R,l=get("BE12","R",0.01); print(len(v),R,l); u=v[4400:7000]; put([im(u,34,8),im(u,35,8),im(u,33,8),im(v[3000:9000],34,4)],"b12.png")
