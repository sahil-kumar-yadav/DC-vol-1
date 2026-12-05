"""Chapter 6 lab: converting between decimal and binary by hand-written algorithms.

Run:  python3 ch06_binary.py
"""


def to_binary(n, width=0):
    """Decimal -> binary by repeated division by 2 (remainders read bottom-up)."""
    if n < 0:
        raise ValueError("unsigned integers only")
    digits = []
    while n > 0:
        n, r = divmod(n, 2)
        digits.append(str(r))
    s = "".join(reversed(digits)) or "0"
    return s.zfill(width)


def from_binary(s):
    """Binary -> decimal by summing digit * place value."""
    total = 0
    for position, digit in enumerate(reversed(s)):
        total += int(digit) * 2 ** position
    return total


def fraction_to_binary(x, places=8):
    """Fractional part (0 <= x < 1) -> binary digits by repeated doubling."""
    out = []
    for _ in range(places):
        x *= 2
        bit = int(x)
        out.append(str(bit))
        x -= bit
    return "0." + "".join(out)


# 1. Decimal to binary, checked against Python's built-in
for n in [85, 156, 200, 255, 256, 1000]:
    mine = to_binary(n)
    assert mine == bin(n)[2:]
    print(f"{n:5d} -> {mine:>11s}  (needs {len(mine)} bits)")

# 2. Binary to decimal
for s in ["1011001", "110101", "10011100"]:
    print(f"{s:>9s} -> {from_binary(s)}")

# 3. Range of an n-bit unsigned integer
for n in [8, 12, 16, 32]:
    print(f"{n:2d} bits: 0 .. {2**n - 1:,}")

# 4. Fractions
print(fraction_to_binary(0.625, 3), fraction_to_binary(0.375, 3))
print("0.1 ->", fraction_to_binary(0.1, 16))

# 5. Binary addition check: 1011 + 0110
a, b = from_binary("1011"), from_binary("0110")
print(f"1011 + 0110 = {to_binary(a + b)}  ({a} + {b} = {a + b})")
