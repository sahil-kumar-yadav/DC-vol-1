"""Chapter 13 lab: quantisation, and analog versus regenerated digital links.

Run:  python3 ch13_analog_digital.py
"""
import math

# 1. Quantiser for 0..100 degC: n bits, 2^n levels, step = range / (2^n - 1)
rng = 100.0
print(" n  levels      step  max error")
for n in (4, 8, 10, 12):
    step = rng / (2 ** n - 1)
    print(f"{n:2d}  {2 ** n:6d}  {step:8.4f}  {step / 2:9.4f}")

# 2. Quantise 37.3 degC with 8 bits
n, x = 8, 37.3
code = round(x / rng * (2 ** n - 1))
back = code * rng / (2 ** n - 1)
print(f"\n37.3 degC -> code {code} ({code:08b}) -> {back:.3f} degC, error {abs(x - back):.3f}")

# 3. Analog chain: noise powers add, so SNR falls by 10 log10 k dB
snr0 = 40.0
for k in (1, 2, 10, 100):
    print(f"k = {k:3d} amplifiers: SNR = {snr0 - 10 * math.log10(k):5.1f} dB")

# 4. Digital chain with regeneration: bit wrong after k hops iff an odd number of flips
p = 1e-6
print()
for k in (1, 10, 100):
    pk = (1 - (1 - 2 * p) ** k) / 2
    print(f"k = {k:3d} hops: bit error probability = {pk:.3e}")

# 5. Check the recursion q_{k+1} = q_k (1-p) + (1-q_k) p against the closed form
q = 0.0
for k in range(1, 101):
    q = q * (1 - p) + (1 - q) * p
print(f"recursion after 100 hops: {q:.3e}")
