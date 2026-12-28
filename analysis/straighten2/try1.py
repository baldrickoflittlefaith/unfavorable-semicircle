from cases import *; from place import *; import time
net=getnet(sys.argv[1]); P=int(sys.argv[2])
for nm,l,x,t in sets('design',(.1,.35)):
    if nm[0]=='d' and nm not in('d00','d03','d06'): continue
    s=time.time(); p,ev,r,w=sweep(net,x,100,P=P); m,a=middle(p[:16],100); print(nm,l,'one:',[round(v,2) for v in score(p[0],t,100)],'middle:',[round(v,2) for v in score(m,t,100)],'expects %.2f'%a,'%.0f bits, mean rate %.2f'%(ev,r.mean()),'%.0fs'%(time.time()-s),torch.cuda.max_memory_allocated()//10**6,flush=True)
