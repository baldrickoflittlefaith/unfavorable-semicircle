"""Do the handshake's tones fit a telephone or modem standard at some speed? python3 -B analysis/handshake-page/phone.py > analysis/handshake-page/phone.txt
Changing the speed multiplies every pitch by the same number, so the ratio of two tones stays. The handshake's neighbours stand 1.6271 apart (hs_ladder.py), within 0.21 %. Tones two or three steps apart: 2.647, 4.308."""
import itertools
S = {"dialling keys (DTMF)": [(a, b) for a in (697, 770, 852, 941) for b in (1209, 1336, 1477, 1633)], "US dial, busy and ringing tones": [(350, 440), (480, 620), (440, 480)], "UK dial tone": [(350, 450)], "Bell 103 modem": [(1070, 1270), (2025, 2225)], "V.21 modem and fax set-up": [(980, 1180), (1650, 1850)],
     "V.23 modem": [(1300, 2100), (390, 450)], "Bell 202 modem": [(1200, 2200)], "V.22 modem carriers": [(1200, 2400)], "fax calling and answering": [(1100, 2100)], "radio teletype": [(2125, 2295), (1275, 1445), (2125, 2975)]}
q = 1.6271; L = sorted((abs(b / a / q ** k - 1) * 100, n, a, b, k) for n, P in S.items() for a, b in P for k in (1, 2, 3))
print("closest pairs, per cent away from one, two or three steps of the ladder"); [print(f"{d:5.2f} %  {n}: {a} and {b} Hz, ratio {b / a:.4f}, {k} step") for d, n, a, b, k in L[:6]]; print("allowed: 0.21 %")
