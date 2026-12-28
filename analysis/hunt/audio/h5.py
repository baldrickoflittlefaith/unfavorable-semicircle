exec(open('pf.py').read())
v=np.load('harv_px.npy');import collections,json
W=6000;H=[]
for i in range(0,len(v)-W,W//2):
    s=score(v[i:i+W],30,1500)
    if s and s[0]>10 and s[4]>.1 and s[2]>.25:H.append((i,int(s[1]),round(float(s[0]),1),round(float(s[2]),2)))
json.dump(H,open('harv_hits.json','w'))
print('windows',len(v)//(W//2),'hits',len(H));c=collections.Counter(h[1] for h in H);print(c.most_common(25))
bl=collections.defaultdict(list)
for h in H: bl[h[1]].append(h[0]*70.56/44100)
for w in(220,221,64,68,32,48,96,128,256,192):
    if bl[w]:print(w,[round(t) for t in bl[w]][:40])
