"""Chapter 14 lab: sinusoids, power, RMS and decibels.

Run:  python3 ch14_signals.py
"""
import math

# 1. A 50 Hz sinusoid of amplitude 5 V
A, f = 5.0, 50.0
T = 1 / f
omega = 2 * math.pi * f
print(f"T = {T * 1000:.1f} ms, omega = {omega:.2f} rad/s")

# 2. Average power into 1 ohm over one period, by numerical averaging
N = 100000
p = sum((A * math.cos(omega * (k / N) * T)) ** 2 for k in range(N)) / N
print(f"average power = {p:.4f} W   (A^2/2 = {A ** 2 / 2:.4f})")
print(f"RMS = {math.sqrt(p):.4f} V   (A/sqrt(2) = {A / math.sqrt(2):.4f})")

# 3. Mains: 230 V RMS has what peak value?
print(f"peak of 230 V RMS = {230 * math.sqrt(2):.2f} V")

# 4. Delay and phase: a 1 ms delay of a 50 Hz tone
tau = 1e-3
print(f"phase shift = {2 * math.pi * f * tau:.4f} rad = {360 * f * tau:.1f} degrees")

# 5. Decibels
for name, ratio, kind in [("power x2", 2, 10), ("power x10", 10, 10), ("power x100", 100, 10),
                          ("power x0.5", 0.5, 10), ("voltage x2", 2, 20), ("voltage x10", 10, 20)]:
    print(f"{name:12s} -> {kind * math.log10(ratio):7.2f} dB")
for watts in (0.001, 1.0):
    print(f"{watts} W = {10 * math.log10(watts / 0.001):.0f} dBm")

# 6. A preview of Fourier series: odd harmonics build a square wave
print()
for terms in (1, 2, 3, 10, 100):
    s = 4 / math.pi * sum((-1) ** k / (2 * k + 1) for k in range(terms))
    print(f"{terms:3d} term(s): value at the middle of the high part = {s:.4f}")
