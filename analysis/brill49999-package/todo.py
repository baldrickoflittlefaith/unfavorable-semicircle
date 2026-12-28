import os,sys,collections
H={f for f in os.listdir(sys.argv[1]) if not f.endswith('.n')}; n=collections.Counter(); out=[]; seen=set()
for l in open(sys.argv[2]).read().split('\n')[1:]:
    p=l.split('\t')
    if len(p)<3: continue
    e=p[2].rsplit('.',1)[-1].lower()
    if e not in('uasset','umap'): continue
    s=int(p[1]); n[e,'all']+=1
    if p[0] in H: n[e,'held']+=1; continue
    if p[0] in seen: n[e,'dup']+=1; continue
    seen.add(p[0]); 
    if 120000<=s<=3000000: n[e,'size ok']+=1; out.append((e!='umap',p[0],s,p[2]))
    elif e=='umap' and s<20000000: n[e,'other size']+=1; out.append((2,p[0],s,p[2]))
print(n); out.sort(); print(collections.Counter(x[3].split('/')[3]+'/'+x[3].split('/')[4] for x in out if x[0] is True).most_common(12)); open(sys.argv[3],'w').write('\n'.join('\t'.join(map(str,x)) for x in out))
