exec(open('d1.py').read().split('its=[]')[0])
import collections
tests=0
for m,o in d.items():
    if 15 not in o['seasons'] :continue
    a=o['a'];
    mono=a.shape[1]==1 or np.abs(a[:,0]-a[:,1]).max()<1e-4
    s=a[1500:,0] if mono else a[1500:].reshape(-1)
    e=np.nonzero(np.abs(s)>0.012)[0][-1];s=s[:e+1]
    W=8192 if len(s)>16000 else 4096
    out=[]
    for i in range(0,len(s)-W//2,W//2):
        v=s[i:i+W]
        r=score(v,12,1300);tests+=1
        if r and r[0]>9 and r[4]>.12: out.append((i,r[1],int(r[0]),round(float(r[2]),2),round(float(r[3]),2)))
    c=collections.Counter(q[1] for q in out)
    print(m[:8],o['label'],'mono' if mono else 'ST','len',len(s),'windows',len(range(0,len(s)-W//2,W//2)),'hits',len(out),'| widths',c.most_common(8))
    print('    ',out[:14])
print('tests',tests)
