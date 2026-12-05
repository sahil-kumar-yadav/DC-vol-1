"""Chapter 8 lab: binary arithmetic and logic.

Run:  python3 ch08_logic.py
"""
from itertools import product


def AND(a, b): return a & b
def OR(a, b): return a | b
def XOR(a, b): return a ^ b
def NOT(a): return 1 - a
def NAND(a, b): return NOT(AND(a, b))


# 1. Truth tables
print(" a b | AND OR XOR NAND")
for a, b in product((0, 1), repeat=2):
    print(f" {a} {b} |  {AND(a, b)}   {OR(a, b)}   {XOR(a, b)}    {NAND(a, b)}")


# 2. Half adder and full adder built from gates
def half_adder(a, b):
    return XOR(a, b), AND(a, b)            # (sum, carry)


def full_adder(a, b, cin):
    s1, c1 = half_adder(a, b)
    s, c2 = half_adder(s1, cin)
    return s, OR(c1, c2)


print("\n a b cin | sum cout")
for a, b, c in product((0, 1), repeat=3):
    s, cout = full_adder(a, b, c)
    assert 2 * cout + s == a + b + c        # arithmetic check
    print(f" {a} {b}  {c}  |  {s}    {cout}")


# 3. Ripple-carry addition of two 8-bit numbers
def add8(x, y):
    carry, out = 0, 0
    for i in range(8):
        s, carry = full_adder((x >> i) & 1, (y >> i) & 1, carry)
        out |= s << i
    return out, carry


for x, y in [(0b1011, 0b0110), (200, 100)]:
    s, carry = add8(x, y)
    print(f"\n{x} + {y}: result byte {s:08b} = {s}, carry out = {carry}, true sum = {x + y}")

# 4. Subtraction check and shifts
print("\n1101 - 0110 =", format(0b1101 - 0b0110, "04b"))
n = 21
print(f"{n} = {n:08b};  <<1 = {(n << 1):08b} = {n << 1};  >>1 = {(n >> 1):08b} = {n >> 1}")

# 5. Multiplication by shift and add: 13 x 11
a, b, total = 13, 11, 0
for i in range(4):
    if (b >> i) & 1:
        total += a << i
        print(f"  bit {i} of {b} is 1 -> add {a} << {i} = {a << i}")
print("13 x 11 =", total)

# 6. Bitwise operations and masks
x, mask = 0xA5, 0x0F
print(f"\n{x:08b} AND {mask:08b} = {x & mask:08b} ({x & mask:#04x})")
print(f"{x:08b} OR  {mask:08b} = {x | mask:08b} ({x | mask:#04x})")
print(f"{x:08b} XOR {mask:08b} = {x ^ mask:08b} ({x ^ mask:#04x})")


# 7. Even parity of ASCII characters
def parity_bit(byte7):
    return bin(byte7).count("1") % 2        # makes the total number of ones even


for ch in "HIh":
    code = ord(ch)
    print(f"'{ch}' = {code:07b}  ones = {bin(code).count('1')}  even-parity bit = {parity_bit(code)}")
