import sys
src=open(sys.argv[1]+'/dedupe.py').read().split("run('s9 white'")[0];exec(src)
ix=rg(9,(255,255,255))
with ThreadPoolExecutor(1) as ex:r=list(ex.map(fr,ix))
G=collections.defaultdict(list)
for a,h,m,x,y in r:G[(U[a]['audio_md5'],h)].append((int(a),x,y,int(ut[a]),int(un[a]),U[a]['youtube_id'],AL[uc[a]]))
for v in G.values():
  if len(v)>1:print(v)
same=collections.defaultdict(list)
for a,h,m,x,y in r:same[(x,y)].append(AL[uc[a]])
print('white season 9: cells with 2+ videos',sum(len(v)>1 for v in same.values()),'pairs 0/1',sum(sorted(v)==['0','1'] for v in same.values()),'pairs 00/11',sum(v in(['0','0'],['1','1']) for v in same.values()),'triples',sum(len(v)>2 for v in same.values()))
