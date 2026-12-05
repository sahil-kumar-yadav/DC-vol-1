"""Chapter 5 lab: how many bits, unit prefixes, and regeneration of a noisy bit stream.

Run:  python3 ch05_bits.py
"""
import math


def bits_to_label(m):
    """Smallest number of bits that can give each of m items its own label."""
    return math.ceil(math.log2(m))


# 1. Bits needed to label M items
for m in [2, 26, 300, 1000]:
    print(f"M = {m:5d}  log2 M = {math.log2(m):7.3f}  bits needed = {bits_to_label(m)}")

# 2. Time to transfer a file: decimal (MB) versus binary (MiB) megabytes
rate = 100e6  # 100 Mbit/s
for name, size_bytes in [("100 MB ", 100e6), ("100 MiB", 100 * 2**20)]:
    t = size_bytes * 8 / rate
    print(f"{name}: {size_bytes * 8:,.0f} bits -> {t:.3f} s at 100 Mbit/s")

# 3. Regeneration: threshold detection of noisy received voltages
levels = {0: 0.0, 1: 5.0}      # volts sent for bit 0 and bit 1
threshold = 2.5
received = [0.4, 4.6, 4.1, 0.9, 3.8, 0.2, 4.4, 1.1]
decided = [1 if v > threshold else 0 for v in received]
regenerated = [levels[b] for b in decided]
print("received    :", received)
print("decided bits:", decided)
print("regenerated :", regenerated)

# 4. Error accumulation over N regenerative hops, small error probability p per hop
p, n = 1e-9, 100
exact = 1 - (1 - p) ** n
print(f"p = {p:g}, N = {n}: exact = {exact:.3e}, N*p = {n * p:.3e}")
