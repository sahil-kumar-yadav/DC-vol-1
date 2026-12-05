"""Chapter 10 lab: ASCII, Unicode and UTF-8.

Run:  python3 ch10_text.py
"""

# 1. ASCII codes
for ch in "AZaz09 ":
    print(f"{ch!r:5} = {ord(ch):3d} = {ord(ch):#04x} = {ord(ch):08b}")

# 2. Upper case to lower case: set bit 5 (value 32)
print("\n'K' | 0x20 ->", chr(ord("K") | 0x20), "  'k' & ~0x20 ->", chr(ord("k") & ~0x20))

# 3. Digit characters: code = 48 + digit
print("'7' - '0' =", ord("7") - ord("0"))

# 4. UTF-8 encodings of some characters
print()
for ch in ["H", "\u00e9", "\u00b0", "\u00b5", "\u03bc", "\u20ac", "\u20b9", "\u0905", "\U0001F600"]:
    data = ch.encode("utf-8")
    print(f"U+{ord(ch):04X}  {len(data)} byte(s)  {data.hex(' '):12s}  {''.join(format(b, '08b') + ' ' for b in data)}")

# 5. Length of a string in characters and in UTF-8 bytes
for s in ["Hi", "na\u00efve", "\u0928\u092e\u0938\u094d\u0924\u0947"]:
    print(f"{ascii(s)}: {len(s)} characters, {len(s.encode('utf-8'))} bytes")

# 6. Wrong decoding ("mojibake"): UTF-8 bytes read as Latin-1
data = "\u00e9".encode("utf-8")
print("\nbytes", data.hex(" "), "read as Latin-1 ->", ascii(data.decode("latin-1")))

# 7. Decode three bytes by hand: E2 82 AC
euro = bytes.fromhex("e282ac").decode("utf-8")
print(ascii(euro), f"U+{ord(euro):04X}")
