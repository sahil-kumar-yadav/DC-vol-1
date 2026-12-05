"""Chapter 7 lab: number bases 2, 8, 10 and 16.

Run:  python3 ch07_bases.py
"""
DIGITS = "0123456789ABCDEF"


def to_base(n, base):
    """Non-negative integer -> digit string in the given base (2..16), by repeated division."""
    if n == 0:
        return "0"
    out = []
    while n > 0:
        n, r = divmod(n, base)
        out.append(DIGITS[r])
    return "".join(reversed(out))


def from_base(s, base):
    """Digit string in the given base -> integer, by place values."""
    return sum(DIGITS.index(ch) * base ** i for i, ch in enumerate(reversed(s.upper())))


def regroup(bits, group):
    """Group a binary string from the RIGHT into blocks of `group` bits (left-padded with 0)."""
    pad = (-len(bits)) % group
    bits = "0" * pad + bits
    return [bits[i:i + group] for i in range(0, len(bits), group)]


# 1. One number, four bases
for n in [156, 255, 1000, 2024]:
    print(f"{n:5d} = {to_base(n, 2):>12s}_2 = {to_base(n, 8):>5s}_8 = {to_base(n, 16):>4s}_16")

# 2. Hex and octal to decimal
print(from_base("1A3", 16), from_base("FF", 16), from_base("657", 8))

# 3. Regrouping bits: 10011100 -> hex and octal
bits = "10011100"
hex_digits = "".join(DIGITS[int(g, 2)] for g in regroup(bits, 4))
oct_digits = "".join(DIGITS[int(g, 2)] for g in regroup(bits, 3))
print(regroup(bits, 4), "->", hex_digits)
print(regroup(bits, 3), "->", oct_digits)
print("7-bit example 1011001:", regroup("1011001", 4), "->",
      "".join(DIGITS[int(g, 2)] for g in regroup("1011001", 4)))

# 4. Digits needed for the largest 32-bit number
for base in (2, 8, 10, 16):
    print(f"base {base:2d}: {len(to_base(2**32 - 1, base)):2d} digits")


# 5. Unix-style permissions: each octal digit is three bits r w x
def perms(octal):
    out = ""
    for d in octal:
        v = int(d)
        out += ("r" if v & 4 else "-") + ("w" if v & 2 else "-") + ("x" if v & 1 else "-")
    return out


print("755 ->", perms("755"), "  640 ->", perms("640"))
