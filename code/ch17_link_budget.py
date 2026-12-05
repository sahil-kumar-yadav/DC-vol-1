"""Chapter 17 lab: free-space path loss, thermal noise and a simple link budget.

Run:  python3 ch17_link_budget.py
"""
import math

c = 299_792_458.0
k = 1.380649e-23          # Boltzmann constant, J/K (exact by definition)


def fspl_db(d, f):
    """Free-space path loss in dB: 20 log10(4 pi d / lambda)."""
    return 20 * math.log10(4 * math.pi * d * f / c)


# 1. Free-space path loss
print("Free-space path loss (dB)")
for f, name in [(2.4e9, "2.4 GHz"), (3.5e9, "3.5 GHz"), (28e9, "28 GHz")]:
    row = "  ".join(f"{fspl_db(d, f):7.2f}" for d in (1, 10, 100, 1000))
    print(f"{name:8s} d = 1, 10, 100, 1000 m: {row}")

# 2. Thermal noise power N = k T B
T = 290.0
print(f"\nnoise density kT = {10 * math.log10(k * T / 1e-3):.2f} dBm/Hz at {T:.0f} K")
for B in (1e3, 1e6, 20e6, 100e6):
    n = 10 * math.log10(k * T * B / 1e-3)
    print(f"B = {B / 1e6:9.3f} MHz: noise = {n:8.2f} dBm")

# 3. A Wi-Fi style link: 20 dBm transmitter, 2.4 GHz, 10 m, 20 MHz, receiver noise figure 6 dB
Pt, d, f, B, NF = 20.0, 10.0, 2.4e9, 20e6, 6.0
loss = fspl_db(d, f)
Pr = Pt - loss
noise = 10 * math.log10(k * T * B / 1e-3) + NF
snr_db = Pr - noise
print(f"\nPt = {Pt} dBm, loss = {loss:.2f} dB -> Pr = {Pr:.2f} dBm")
print(f"noise (with {NF} dB noise figure) = {noise:.2f} dBm -> SNR = {snr_db:.2f} dB")

# 4. Preview of Shannon's limit C = B log2(1 + SNR)
snr = 10 ** (snr_db / 10)
print(f"SNR as a ratio = {snr:,.0f}; C = {B * math.log2(1 + snr) / 1e6:.1f} Mbit/s (theoretical upper limit)")

# 5. Same link at 100 m: 20 dB more loss
loss2 = fspl_db(100.0, f)
snr2_db = Pt - loss2 - noise
print(f"at 100 m: loss = {loss2:.2f} dB, SNR = {snr2_db:.2f} dB, "
      f"C = {B * math.log2(1 + 10 ** (snr2_db / 10)) / 1e6:.1f} Mbit/s")
