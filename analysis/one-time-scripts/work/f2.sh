PROJECT=$(cd "$(dirname "$0")/../../.." && pwd)
cd /tmp/work/srcimg
while IFS='|' read a q; do nice python3 -I $PROJECT/analysis/sources-study/fetch_commons.py /tmp/work/srcimg/$a "$q" 120 330; done <<X
c-view|tree:Sun by viewpoint
c-feat|tree:Featured pictures of the Sun
c-qual|tree:Quality images of the Sun
c-earthsun|tree:Earth and Sun
c-moon|tree:Sun and the Moon
c-transit|tree:Transits of Venus
c-color|tree:Sun by color
c-ctl-moon|tree:Moon by phase
c-ctl-land|tree:Featured pictures of landscapes
X
