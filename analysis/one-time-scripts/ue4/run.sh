cd /tmp/work/ue4
k=$1;n=$2;sg=$3;lim=$4; rm -f fir_$k.npy; nice python3 dec.py $k $n $sg >$k.out 2>$k.err; head -1 $k.out
for i in 1 2; do python3 fir.py $k $lim|grep robust|tail -1; nice python3 dec.py $k $n $sg >$k.out 2>$k.err; head -1 $k.out;done
