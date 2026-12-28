# Marks 5.   sh analysis/moved-rows/seeds.sh WORK > analysis/moved-rows/seeds.txt     (about an hour on one core)
# Each line: generator, first seed, last seed, most seconds. 1420070400 is 1 January 2015, 1468368000 is 13 July 2016, both as Unix time.
g++ -O3 -march=native -o $1/seeds analysis/moved-rows/seeds.cpp
while read a b c d; do nice $1/seeds $a $b $c $d; done <<X
msvc 0 2147483648 400
ansi 0 2147483648 400
type0 0 2147483648 400
borland 0 2147483648 400
minstd16807 1 2147483647 400
minstd48271 1 2147483647 400
v8mwc 0 4294967296 600
drand48 0 4294967296 600
glibc 0 4294967296 600
glibc 1420070400 1468368000 100
java 0 4294967296 500
java 1467763200000 1468368000000 300
mt19937 0 4294967296 400
mt19937 1420070400 1468368000 200
python 0 4294967296 300
python 1420070400 1468368000 400
dotnet 0 2147483648 400
dotnet 1420070400 1468368000 100
X
