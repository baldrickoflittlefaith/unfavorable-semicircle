# bash follow.sh WORK PROJECT PYTHON > follow.txt    rules F2 and F3: our own files first, then the hits
f() { nice $3 -B "$(dirname "$0")/follow.py" "$1" "$2" "${@:4}"; }
for k in program sound picture; do f $1 $2 $3 ours_$k-vox-join5000.vorbis L 5000; f $1 $2 $3 ours_$k-vox-r8000.vorbis L 8000; done
f $1 $2 $3 ours_program-dw16-held650.aac L 650; f $1 $2 $3 no_B-low2-x10.vorbis L 8000; f $1 $2 $3 no_B-pink-x40.vorbis L 5000
f $1 $2 $3 f37feab9 L 5000 17440 60
for t in 0 60 120; do f $1 $2 $3 453e7b3f L 5000 $t 60; f $1 $2 $3 453e7b3f R 5000 $t 60; f $1 $2 $3 f6416871 L 5000 $t 60; done
f $1 $2 $3 8ca86b74 L 32000 248 60; f $1 $2 $3 8ca86b74 L 32000 803 60
f $1 $2 $3 7bcc8dcf L 5000 921 60; f $1 $2 $3 7e50c94f L 5000 921 60; f $1 $2 $3 7bcc8dcf L 5000 2823 60
for t in 90 330 570; do f $1 $2 $3 efc778d2 L 300 $t 60; done; for t in 41 89; do f $1 $2 $3 3e605dda L 765.625 $t 50; done
