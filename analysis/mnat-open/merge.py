"""Join mnat-round11/inventory.tsv with the changes of rounds 12 to 19 and the two lists of partly answered statements."""
import csv,glob,sys
csv.field_size_limit(10**7)
R=lambda p:list(csv.DictReader(open(p,newline=''),delimiter='\t',quoting=csv.QUOTE_NONE))
rows=R('analysis/mnat-round11/inventory.tsv'); by={r['id']:r for r in rows}
for r in rows: r['notes']=[]; r['first']=r['state']
for n in range(12,20):
    for c in R(f'analysis/mnat-round{n}/inventory-changes.tsv'):
        i=c['entry']
        if i not in by: print('not in inventory',n,i,file=sys.stderr); continue
        by[i]['state']=c['new state']; by[i]['notes'].append(f"round {n}: "+' '.join(filter(None,[c.get('where'),c.get('reason'),c.get('note')])))
for n in (16,18):
    for c in R(f'analysis/mnat-round{n}/partly.tsv'):
        i=c['id']
        if i in by: by[i]['partly']=f"round {n}: {c['state after this round']}: {c['what is open or what closed it']} | {c['what would settle it']} | {c['value']}"
if __name__=='__main__':
    from collections import Counter
    print(Counter(r['state'] for r in rows))
    for r in rows:
        print('\t'.join([r['id'],r['kind'],r['state'],r['where_here'],r['note'],' ; '.join(r['notes']),r.get('partly','')]))
