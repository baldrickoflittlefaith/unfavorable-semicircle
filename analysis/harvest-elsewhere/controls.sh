# bash controls.sh HARVEST.webm : three raw single plays, 30 s of silence between, played at 12 speeds -> HE/ctl/, list in HE/ctl.tsv
mkdir -p $HE/ctl; : > $HE/ctl.tsv
for q in 0.052 0.0785 0.103 0.205 0.505 0.71 1.03 1.51 2.27 4.1 8.3 14.2 19.3; do r=$(python3 -B -c "print(round(44100*$q))")
nice ffmpeg -nostdin -v error -y -threads 1 -ss 20115 -t 560 -i "$1" -ss 10360 -t 190 -i "$1" -ss 5125 -t 120 -i "$1" -filter_complex "[0:a][1:a][2:a]concat=n=3:v=0:a=1,asetrate=$r,aresample=16000[o]" -map "[o]" -ac 1 -c:a flac $HE/ctl/$q.flac
printf 'ctl%s\t%s\t1\t0\t%s\n' $q $(python3 -B -c "print(870/$q)") $HE/ctl/$q.flac >> $HE/ctl.tsv; done
