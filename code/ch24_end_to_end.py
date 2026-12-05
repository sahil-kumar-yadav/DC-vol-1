"""Chapter 24 lab: a complete little communication system.

Text -> bits -> repetition code -> polar signal -> noise -> decision -> decode.

Run:  python3 ch24_end_to_end.py
"""
import math
import random

rng = random.Random(24)


def gauss():
    u1, u2 = 1.0 - rng.random(), rng.random()
    return math.sqrt(-2.0 * math.log(u1)) * math.cos(2.0 * math.pi * u2)


def text_to_bits(text):
    return [int(b) for ch in text for b in format(ord(ch), "08b")]


def bits_to_text(bits):
    return "".join(chr(int("".join(map(str, bits[i:i + 8])), 2)) for i in range(0, len(bits), 8))


def encode(bits, n):
    return [b for b in bits for _ in range(n)]


def decode(bits, n):
    return [1 if sum(bits[i:i + n]) * 2 > n else 0 for i in range(0, len(bits), n)]


def transmit(bits, sigma):
    out = []
    for b in bits:
        r = (1.0 if b else -1.0) + sigma * gauss()
        out.append(1 if r > 0 else 0)
    return out


message = "Hello, 6G!" * 100
data = text_to_bits(message)
print(f"message: {len(message)} characters = {len(data)} bits")
print()
print("sigma   A/sigma   uncoded BER   repeat-3 BER   repeat-5 BER   text ok (repeat-5)")
for sigma in (1.0, 0.8, 0.6, 0.5):
    u = transmit(data, sigma)
    ber_u = sum(a != b for a, b in zip(data, u)) / len(data)
    r3 = decode(transmit(encode(data, 3), sigma), 3)
    ber3 = sum(a != b for a, b in zip(data, r3)) / len(data)
    r5 = decode(transmit(encode(data, 5), sigma), 5)
    ber5 = sum(a != b for a, b in zip(data, r5)) / len(data)
    ok = bits_to_text(r5) == message
    print(f"{sigma:5.2f}   {1 / sigma:6.2f}   {ber_u:10.5f}   {ber3:11.5f}   {ber5:11.5f}   {ok}")

# Cost: rate and time
for n in (1, 3, 5):
    print(f"repetition-{n}: code rate {1 / n:.3f}, sends {n} channel bits per data bit")

# Theory for the repetition codes and a look at the Shannon limit
def Q(x):
    return 0.5 * math.erfc(x / math.sqrt(2.0))


print()
print("A/sigma   theory uncoded   theory repeat-3   theory repeat-5")
for A in (1.0, 1.25, 1 / 0.6, 2.0):
    p = Q(A)
    r3 = 3 * p * p - 2 * p ** 3
    r5 = 10 * p ** 3 * (1 - p) ** 2 + 5 * p ** 4 * (1 - p) + p ** 5
    print(f"{A:6.2f}   {p:13.5f}   {r3:15.5f}   {r5:15.5f}")

B = 20e6
snr = 10 ** (25 / 10)
C = B * math.log2(1 + snr)
print()
print(f"B = 20 MHz, SNR = 25 dB (ratio {snr:.1f}):")
print(f"Shannon limit C = {C / 1e6:.1f} Mbit/s = {C / B:.2f} bit/s/Hz")
print(f"64-QAM at 16 Msym/s sends 96.0 Mbit/s = {96e6 / B:.2f} bit/s/Hz")

# Delay and download time
v = 299792458.0 / 1.47
rtt = 2 * 2 * 1000e3 / v
print()
print(f"2000 km of fibre: one-way {2000e3 / v * 1e3:.2f} ms, round trip {rtt * 1e3:.2f} ms")
for rate in (40.5e6, 100e6):
    print(f"10 MB file at {rate / 1e6:.1f} Mbit/s: {80e6 / rate:.3f} s")
