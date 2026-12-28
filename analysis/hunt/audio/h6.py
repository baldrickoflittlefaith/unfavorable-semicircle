exec(open('pf.py').read())
import json
H=json.load(open('harv_hits.json'));t=[h[0] for h in H if h[1] in(220,221,441)]
print('range s',min(t)*.0016,max(t)*.0016,'n',len(t));h,e=np.histogram(np.array(t)*.0016,30);print(h,e.round())
v=np.load('harv_px.npy');w=220.5;rows=900
st=[int(min(t))+int(k*(max(t)-min(t)-rows*w)/6) for k in range(7)]
ims=[]
for s in st:
    idx=(s+np.arange(rows)[:,None]*w+np.arange(220)).round().astype(int);im=v[idx]
    lo,hi=np.percentile(im,[1,98]);ims.append(Image.fromarray((np.clip((im-lo)/(hi-lo),0,1)*255).astype('u1')))
W=228*7;S=Image.new('L',(W,rows),90)
for i,p in enumerate(ims):S.paste(p,(i*228,0))
S.save('harvest_sheet.png');print([round(s*.0016) for s in st])
# finest: best one 2x
