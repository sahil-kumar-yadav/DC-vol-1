"""Chapter 18 lab: how loss grows with distance on a cable and in free space.

Run:  python3 ch18_wired_wireless.py
"""
import math

c = 299_792_458.0
f = 2.4e9
lam = c / f

# 1. Fibre at 0.2 dB/km versus free space at 2.4 GHz
alpha = 0.2
print("distance    fibre loss (dB)   free-space loss (dB)")
for d_km in (0.01, 0.1, 1, 10, 100):
    d = d_km * 1000
    fs = 20 * math.log10(4 * math.pi * d / lam)
    print(f"{d_km:8.2f} km  {alpha * d_km:12.3f}   {fs:16.2f}")

# 2. Loss for a path-loss exponent n: L(d) = L(1 m) + 10 n log10(d / 1 m)
l1 = 20 * math.log10(4 * math.pi / lam)
print(f"\nfree-space loss at 1 m, 2.4 GHz: {l1:.2f} dB")
print("   n   10 m   100 m  extra dB per decade")
for n in (2.0, 3.0, 4.0):
    row = [l1 + 10 * n * math.log10(d) for d in (10, 100)]
    print(f"{n:4.1f}  {row[0]:6.1f}  {row[1]:6.1f}  {10 * n:6.0f}")

# 3. A shared radio channel: capacity divided between N users
C = 100.0  # Mbit/s total, illustration
for N in (1, 4, 10, 50):
    print(f"{N:3d} users share {C:.0f} Mbit/s -> {C / N:6.2f} Mbit/s each")

# 4. Doubling the distance
print(f"\ndoubling distance: free space +{20 * math.log10(2):.2f} dB, "
      f"fibre +{alpha:.1f} dB per extra km only")
