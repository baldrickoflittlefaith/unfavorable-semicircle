PROJECT=$(cd "$(dirname "$0")/../../.." && pwd)
cd /tmp/work/srcimg
while IFS='|' read a q; do nice python3 -I $PROJECT/analysis/sources-study/fetch_nasa.py /tmp/work/srcimg/$a "$q" 90; done <<X
n-sunorbit|sun earth horizon
n-sunrise|orbital sunrise
n-sunearth|sun over earth
n-sunglare|sun glare
n-moonlimb|moon earth limb
n-solar|solar dynamics observatory
n-soho|SOHO
n-eclipse|solar eclipse
n-transit|venus transit
n-apollosun|apollo sun
n-ctl-saturn|saturn rings
n-ctl-mars|mars surface
n-ctl-aircraft|aircraft
n-ctl-galaxy|galaxy
n-ctl-earth|earth clouds
X
