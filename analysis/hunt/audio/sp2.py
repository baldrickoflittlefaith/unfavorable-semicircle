exec(open('sp.py').read().split("if __name__")[0])
import json
from PIL import ImageDraw
D=json.load(open('distinct.json'))
def sheet(items,name,cols=3):
    w,h=500,150;R=(len(items)+cols-1)//cols;S=Image.new('L',(cols*(w+8),R*(h+18)),60);d=ImageDraw.Draw(S)
    for i,(t,p) in enumerate(items):
        x=(i%cols)*(w+8);y=(i//cols)*(h+18);S.paste(p.resize((w,h)),(x,y+14));d.text((x,y),t,fill=255)
    S.save(name);print(name,len(items),S.size)
lo=[];
for k,m in sorted(D.items(),key=lambda t:t[1]['files'][0]):
    if m['dur']<100 or 'STEM' in m['files'][0]:continue
    a=np.load('feat/%s.npy'%k,mmap_mode='r')[:,0,:]
    for ch in range(m['ch'] if 'LOCK-P5' in m['files'][0] or 'RATE' in m['files'][0] else 1):
        v=np.array(a[:,ch]);n=len(v)
        if n>4e6: v=v[:n//4*4].reshape(-1,4).mean(1);q=4
        else:q=1
        lbl=m['files'][0].encode('ascii','ignore').decode()[:22]+' '+'LR'[ch]+' x%d (top %.0f Hz)'%(m['B']*q,m['sr']/m['B']/q/2)
        lo.append((lbl,spec(v,512,W=1000)))
n=len(lo);sheet(lo[:n//2],'slow1.png');sheet(lo[n//2:],'slow2.png')
