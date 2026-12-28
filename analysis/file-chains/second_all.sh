#!/bin/sh
# second route for every find in LOCUS: sh analysis/file-chains/second_all.sh PYTHON   (from the project's top folder)
A=archive-org/unfavorablesemicircle_201912/youtube2
r() { echo "== LOCUS $1, second $2"; nice $PY -B analysis/file-chains/second.py "$(ls $A/*LOCUS\ $1-*)" "$2" "$3" | grep -E "^(place|low|text|heights)"; }
PY=$1; CRC=hex:$(python3 -c "
import struct
t=[]
for n in range(256):
    for _ in range(8): n=(n>>1)^(0xEDB88320 if n&1 else 0)
    t.append(n)
print(struct.pack('<48I',*t[:48]).hex())")
X='<?xml version="1.0" encoding="UTF-8"?>'
r 2 0.5 'This program cannot be run in DOS mode.'
r 2 13755.1 '<assembly xmlns="urn:schemas-microsoft-com:asm.v1" manifestVersion="1.0">'; r 2 19942.5 '<assembly xmlns="urn:schemas-microsoft-com:asm.v1" manifestVersion="1.0">'
r 11 2525.1 "$X"; r 11 11873.0 "$X"; r 6 7685.2 "$X"
r 6 15260.0 '<assembly xmlns="urn:schemas-microsoft-com:asm.v1" manifestVersion="1.0">'
r 6 7506.0 ' Copyright 1995-'; r 6 8960.2 ' Copyright 1995-'
r 6 7647.3 "$CRC"
echo "== false alarm, for comparison"; r 6 7774.0 "$X"
