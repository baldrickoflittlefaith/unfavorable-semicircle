PROJECT=$(cd "$(dirname "$0")/../../.." && pwd)
cd /tmp/work/srcimg
while IFS='|' read a q; do nice python3 -I $PROJECT/analysis/sources-study/fetch_commons.py /tmp/work/srcimg/$a "$q" 40 330; done <<X
d-records|tree:Gramophone records
d-labels|tree:Record labels on gramophone records
d-cds|tree:Compact discs
d-coins|tree:Gold coins
d-clocks|tree:Clock faces
d-hubcaps|tree:Hubcaps
d-plates|tree:Ceramic plates
d-planets|tree:Jupiter
d-golden|tree:Voyager Golden Record
d-eyes|tree:Human irises
X
