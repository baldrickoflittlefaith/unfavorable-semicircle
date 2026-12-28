# planted series with a late start: OFFSET draws are used before the season's first video
import sys,random
sys.path.insert(0,'.'); from plant import Net
mode,seed,loss,step,season,off=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]),sys.argv[5],int(sys.argv[6])
random.seed(seed); R=[l.split() for l in open('real.txt')]; g=Net(seed)
for _ in range(off): g.next(2)
for r in R:
    if r[0]!=season: continue
    while True:
        d=[g.next(x) for x in ([37]+[1000000]*(step-1) if mode=='letters' else [1000000]+[37]*(step-1) if mode=='titles' else [10]*step)]
        if random.random()>=loss: break
    r[1 if mode!='titles' else 2]=str(d[0])
sys.stdout.writelines(' '.join(r)+'\n' for r in R)
