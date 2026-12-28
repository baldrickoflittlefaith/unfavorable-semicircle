"""header.py BASE START:PE...: fields of a Windows program in decoded bytes (BASE.bin), at the given places START:PE.
The PE place is given by hand (found by "PE 0 0 4C 01" within the blur of the letters), since one wrong byte in the pointer at START+3C would lose it."""
import sys, struct, datetime
b = open(sys.argv[1]+".bin", "rb").read(); u = lambda p, f: struct.unpack_from("<"+f, b, p)[0]
for a in sys.argv[2:]:
    s, p = (int(v, 0) for v in a.split(":")); p += s; n = u(p+6, "H"); t = u(p+8, "I"); o = p+24; print("0x%x mark %r at 0x%x machine 0x%04x sections %d built 0x%08X %s kind 0x%04x" % (s, b[s:s+2], p-s, u(p+4, "H"), n, t, datetime.datetime.fromtimestamp(t, datetime.timezone.utc), u(p+22, "H")))
    d = o+(112 if u(o, "H") == 0x20b else 96); q, z = u(d+32, "I"), u(d+36, "I"); print("   base 0x%x size of image 0x%x signature at 0x%x length 0x%x end 0x%x" % (u(o+28, "I"), u(o+56, "I"), q, z, q+z))
