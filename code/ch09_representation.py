"""Chapter 9 lab: two's complement, floating point and byte order.

Run:  python3 ch09_representation.py
"""
import struct


def twos(value, n=8):
    """Bit pattern (as a string) of a signed integer in n-bit two's complement."""
    lo, hi = -(2 ** (n - 1)), 2 ** (n - 1) - 1
    if not lo <= value <= hi:
        raise OverflowError(f"{value} does not fit in {n} bits ({lo}..{hi})")
    return format(value & (2 ** n - 1), f"0{n}b")


def from_twos(bits):
    """Value of a two's complement bit string: -d_{n-1} 2^{n-1} + sum of the rest."""
    n = len(bits)
    value = int(bits, 2)
    return value - 2 ** n if bits[0] == "1" else value


# 1. Encode and decode
for v in [5, -5, 127, -128, 0, -1]:
    print(f"{v:5d} -> {twos(v)}   decode -> {from_twos(twos(v))}")

# 2. Negation = invert and add one
x = 5
inverted = "".join("1" if b == "0" else "0" for b in twos(x))
print(f"\n+5 = {twos(5)}, inverted = {inverted}, +1 = {twos(-5)}")

# 3. Addition ignores the sign: 7 + (-3), 5 + (-5), and overflow 127 + 1
for a, b in [(7, -3), (5, -5), (127, 1)]:
    raw = (int(twos(a), 2) + int(twos(b), 2)) & 0xFF
    print(f"{a} + {b}: {twos(a)} + {twos(b)} -> {raw:08b} = {from_twos(format(raw, '08b'))}")

# 4. 32-bit floating point (IEEE 754) fields
for f in [0.15625, 0.1, -2.5]:
    bits = format(struct.unpack(">I", struct.pack(">f", f))[0], "032b")
    sign, exp, frac = bits[0], bits[1:9], bits[9:]
    print(f"\n{f}: sign={sign} exponent={exp} ({int(exp, 2)}) fraction={frac[:8]}...  hex={int(bits, 2):#010x}")
print("0.1 stored as float32:", struct.unpack(">f", struct.pack(">f", 0.1))[0])

# 5. Byte order
n = 0x12345678
print("\nbig-endian   :", n.to_bytes(4, "big").hex(" "))
print("little-endian:", n.to_bytes(4, "little").hex(" "))

# 6. The same byte, three interpretations
b = 0xFF
print(f"\n0xFF unsigned = {b}, signed = {from_twos(format(b, '08b'))}")
b = 0x41
print(f"0x41 unsigned = {b}, signed = {from_twos(format(b, '08b'))}, ASCII = {chr(b)!r}")
