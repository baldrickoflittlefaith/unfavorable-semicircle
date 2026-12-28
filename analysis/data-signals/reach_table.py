"""python reach_table.py reach.tsv [mix]: recognised with the right kind of message, out of the four compressed versions (Vorbis and AAC at 64 and 128 kbit/s); then leads that carry no check"""
import sys,collections
RIGHT={"dial1":"modem start message (V.8)|HDLC|start/stop","dial14400":"answer tone with phase turns|HDLC|modem start message (V.8)","dial2":"modem start message (V.8)|HDLC","dial3":"HDLC|modem start message (V.8)","dial33600":"modem start message (V.8)|HDLC","fax1":"HDLC","fax3":"HDLC","dtmf1":"touch tones","dtmf2":"touch tones","morse1":"Morse","morse2":"Morse","psk31":"QPSK31","rtty1":"start/stop","rtty2":"start/stop","sstv1":"slow-scan TV","sstv2":"slow-scan TV","sstv_iss":"slow-scan TV","tape_c64":"tape, Commodore",
 "Morse_16_wpm":"Morse","PSK31":"PSK31","fax_frames_300_baud_(V.21)":"HDLC","modem_1200_baud_(Bell_202),_start-stop":"start/stop","modem_300_baud_(Bell_103)":"start/stop","packet_1200_baud":"HDLC","slow-scan_TV_(Martin_1)":"slow-scan TV","tape,_1200_baud_(MSX)":"start/stop","tape,_Commodore":"tape, Commodore","tape,_Kansas_City_300_baud":"start/stop","tape,_Sinclair":"tape, Sinclair","teletype_45_baud":"start/stop","touch_tones":"touch tones"}
LEAD={"weather_fax":"picture by pitch","16_tones_(MFSK16)":"many tones","8_tones,_6.25_a_second_(FT8-like)":"many tones","modem_1200_bit-s,_600_signs_a_second_(V.22)":"symbol rate","modem_or_fax_9600_bit-s,_2400_signs_a_second_(V.29,_V.32)":"symbol rate","dial14400":"symbol rate"}
rows=[l.rstrip("\n").split("\t") for l in open(sys.argv[1])];kinds=lambda s:{v.rsplit(" ",1)[0] for v in s.split("; ") if v};wrong=collections.Counter()
SP=sorted({r[2] for r in rows},key=float)
for title,M,col in(("RECOGNISED (message with its own check)",RIGHT,4),("LEADS ONLY",LEAD,5)):
    print(title);print("%-62s"%""+"".join("%7s"%s for s in SP))
    for n in dict.fromkeys(r[1] for r in rows):
        if n not in M:continue
        q=[r for r in rows if r[1]==n];o=""
        for s in SP:
            v=[r for r in q if r[2]==s and r[3] not in("none","opus64")];o+="%7s"%(f"{sum(bool(kinds(r[col])&set(M[n].split('|'))) for r in v)}/{len(v)}")
        print("%-62s"%(q[0][0]+" "+n)+o)
for r in rows:
    for k in kinds(r[4])-set(RIGHT.get(r[1],"").split("|"))-({"touch tones","answer tone with phase turns","start/stop"} if r[1][:4]=="dial" or r[1][:3]=="fax" else set()):wrong[r[1],k]+=1
print("hits of a wrong kind:",dict(wrong),"in",len(rows),"runs")
