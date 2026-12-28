"""Prints the four Google+ posts of Unfavorable Semicircle beside their decoded form.
Run: python3 decode_posts.py      (Python 3 only, no other files needed)"""
import base64, datetime

def back(text):                       # every sign moved three places back in the computer's table of signs
    return "".join(chr(ord(c) - 3) if 35 <= ord(c) <= 129 else "?" for c in text)

print("1. MARCH 2016: signs moved by three. A sign that decodes to ? was put in as a disturbance.")
for word in ("lwhpsurs", "ghvfulswlrq"):
    print("  ", word, "->", back(word))
# The only line known with its enciphered marks. piecat had already moved its letters back, but not the other
# signs. The letters are therefore first moved forward again, within the alphabet, as they stood in the post.
half = "?link#itemprop@%url%#hrÝf@%http=22www1|Çutube1com2channel2UCLEBJ|qL4KKsKK}yaBqfPaQ%X"
post = "".join(chr((ord(c) - 65 + 3) % 26 + 65) if "A" <= c <= "Z" else
               chr((ord(c) - 97 + 3) % 26 + 97) if "a" <= c <= "z" else c for c in half)
print("  ", post, "\n   ->", back(post))
number = "etblVoPnOo6B-QWe-J64CA"      # from the same post: YouTube's number for one visit to a page
seconds = int.from_bytes(base64.urlsafe_b64decode(number + "==")[:4], "little")
print("  ", number, "->", datetime.datetime.fromtimestamp(seconds, datetime.timezone.utc))

print("\n2. MARCH 2016: MAX_TEND -> nothing to decode")

def dates(digits):                    # all ways to read the digits after the year
    found = []
    for cut in range(1, len(digits)):
        a, b = int(digits[:cut]), int(digits[cut:])
        for name, day, month in (("day, month", a, b), ("month, day", b, a)):
            try: found.append(f"{name}: {datetime.date(2016, month, day)}")
            except ValueError: pass
    n = int(digits)
    found.append(f"day of the year: {datetime.date(2016, 1, 1) + datetime.timedelta(n - 1)}")
    return "; ".join(found)

print("\n3. SEPTEMBER 2016: MAX_TENDMALFORM / RETSPLIT&#8853201639#98082016239")
for part in "8853201639#98082016239".split("#"):
    sign, year, rest = part[:4], part[4:8], part[8:]
    print(f"   {part} -> sign {sign} = {chr(int(sign))} | year {year} | {rest} = {dates(rest)}")

print("\n4. MARCH 2019: two letters, _ and an account")
names = dict(OR="first YouTube channel", TW="first Twitter account", NE="second YouTube channel",
             ST="Stabilitory Newing, YouTube", OT="OT channel, YouTube", GO="this Google+ page", LA="new Twitter account")
for line in """OR_UClZgZSNNQkhncRVj6lmNpWw TW_@unfavorablesemiUNTL91517 NE_UCLEBJyqL1KKsKKz_aBqfPaQ
ST_UCEUj7apDhQq5hh87U8iP4-w OT_UCA2j2wFhXsQej79c9V4v_Lg GO_100522957117354193465 LA_@unfavorablesem""".split():
    code, account = line.split("_", 1)
    if "UNTL" in account: account = account.replace("UNTL91517", " until 9/15/17")
    print(f"   {line} -> {names[code]}: {account}")
print("   HOMESICKDELOCK -> HOMESICK (a song) + DELOCK (the video that plays it)\n   STATICINDEF -> not explained")
