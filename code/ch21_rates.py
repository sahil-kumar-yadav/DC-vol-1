"""Chapter 21 lab: bit rate, symbol rate and data rate.

Run:  python3 ch21_rates.py
"""
import math

# 1. Bits per symbol and bit rate at 1 Msymbol/s
print("  M   bits/symbol   bit rate at 1 Msym/s (Mbit/s)")
for M in (2, 4, 8, 16, 64, 256):
    k = int(math.log2(M))
    print(f"{M:3d}   {k:7d}       {k * 1.0:8.1f}")

# 2. 4-level PAM with a Gray code: two bits per symbol
gray = {"00": -3, "01": -1, "11": +1, "10": +3}
inverse = {v: k for k, v in gray.items()}
bits = "0110001110"
pairs = [bits[i:i + 2] for i in range(0, len(bits), 2)]
levels = [gray[p] for p in pairs]
print()
print("bits   :", bits)
print("pairs  :", pairs)
print("levels :", levels)
print(f"{len(bits)} bits sent in {len(levels)} symbols")
print("decoded:", "".join(inverse[v] for v in levels))
print("level step between neighbours differs in one bit:",
      all(sum(a != b for a, b in zip(gray_a, gray_b)) == 1
          for gray_a, gray_b in [("00", "01"), ("01", "11"), ("11", "10")]))

# 3. From gross rate to net rate
Rs = 10e6          # symbols per second
k = 6              # 64-QAM: 6 bits per symbol
gross = Rs * k
after_code = gross * 3 / 4
net = after_code * 0.90
print()
print(f"symbol rate {Rs / 1e6:.0f} Msym/s, 64-QAM, code rate 3/4, 10% overhead")
print(f"gross bit rate  : {gross / 1e6:.1f} Mbit/s")
print(f"after coding    : {after_code / 1e6:.1f} Mbit/s")
print(f"net data rate   : {net / 1e6:.1f} Mbit/s")

# 4. Bandwidth and spectral efficiency
B = 20e6
alpha = 0.25
Rs = B / (1 + alpha)
Rb = Rs * 6
print()
print(f"B = {B / 1e6:.0f} MHz, roll-off {alpha}: Rs = {Rs / 1e6:.1f} Msym/s")
print(f"64-QAM bit rate = {Rb / 1e6:.1f} Mbit/s, efficiency = {Rb / B:.2f} bit/s/Hz")

# 5. Time per bit and per symbol
for name, rate in (("1 Mbit/s", 1e6), ("100 Mbit/s", 1e8), ("1 Gbit/s", 1e9)):
    print(f"{name:>10}: Tb = {1e6 / rate:.3f} us")
