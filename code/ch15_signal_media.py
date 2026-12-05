"""Chapter 15 lab: wavelength, frequency, delay and loss for electrical, optical and radio signals.

Run:  python3 ch15_signal_media.py
"""
import math

c = 299_792_458.0     # speed of light in vacuum, m/s (exact by definition)

# 1. Wavelength = c / f
print("lambda = c / f")
for name, f in [("AM radio 1 MHz", 1e6), ("Wi-Fi 2.4 GHz", 2.4e9), ("mid-band 3.5 GHz", 3.5e9),
                ("mm-wave 28 GHz", 28e9), ("100 GHz", 100e9)]:
    print(f"{name:18s} {c / f:12.5f} m")
print(f"quarter wavelength at 2.4 GHz = {c / 2.4e9 / 4 * 100:.2f} cm")

# 2. Optical: frequency = c / wavelength
print()
for name, lam in [("fibre 1550 nm", 1550e-9), ("red 700 nm", 700e-9), ("violet 400 nm", 400e-9)]:
    print(f"{name:14s} f = {c / lam / 1e12:7.2f} THz")

# 3. Propagation delay per kilometre and over 1000 km
n = 1.47
v = c / n
print(f"\nvacuum : {1000 / c * 1e6:.2f} microseconds per km")
print(f"fibre  : {1000 / v * 1e6:.2f} microseconds per km (n = {n}), 1000 km -> {1e6 / v * 1e3:.2f} ms")

# 4. Fibre loss in dB
alpha = 0.2
for L in (10, 50, 100):
    loss = alpha * L
    print(f"{L:3d} km at {alpha} dB/km: loss {loss:4.1f} dB, power left {10 ** (-loss / 10) * 100:6.2f} %")

# 5. Absorbance and dB: A = -log10(T), loss = 10 A dB
for A in (0.5, 1.0, 2.0):
    T = 10 ** (-A)
    print(f"absorbance {A}: transmittance {T:.4f}, loss {-10 * math.log10(T):.1f} dB")
