P=$(cd "$(dirname "$0")/../../.." && pwd)
A="$P/archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/Twitter"
for s in RIA "April 10 Twitter" CAB EL MUL POINT NIL LEE; do nice python3 -I $P/analysis/blends/1_clip_colours.py "$A/$s series" "$P/analysis/blends/data/clips-${s%% *}.npz" 2; done
