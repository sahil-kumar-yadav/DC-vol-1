"""Chapter 20 lab: following bits from sender to receiver.

Run:  python3 ch20_one_bit.py
"""
import math
import random

rng = random.Random(7)


def gauss():
    """Standard normal noise from two uniform numbers (Box-Muller)."""
    u1, u2 = 1.0 - rng.random(), rng.random()
    return math.sqrt(-2.0 * math.log(u1)) * math.cos(2.0 * math.pi * u2)


def Q(x):
    """Tail probability of the standard normal distribution."""
    return 0.5 * math.erfc(x / math.sqrt(2.0))


def text_to_bits(text):
    return [int(b) for ch in text for b in format(ord(ch), "08b")]


def bits_to_text(bits):
    return "".join(chr(int("".join(map(str, bits[i:i + 8])), 2)) for i in range(0, len(bits), 8))


# 1. Text -> bits -> even parity per byte -> waveform amplitudes (+1 V for 1, -1 V for 0)
msg = "HI"
bits = text_to_bits(msg)
framed = []
for i in range(0, len(bits), 8):
    byte = bits[i:i + 8]
    framed += byte + [sum(byte) % 2]
print("bits   :", "".join(map(str, bits)))
print("framed :", "".join(map(str, framed)), "(each byte followed by an even-parity bit)")
tx = [1.0 if b else -1.0 for b in framed]

# 2. Channel: add Gaussian noise of standard deviation sigma
sigma = 0.8
rx = [x + sigma * gauss() for x in tx]
print("\n n  sent   received  decision")
for n, (s, r) in enumerate(zip(tx, rx)):
    d = 1 if r > 0 else 0
    flag = "  <-- error" if d != framed[n] else ""
    print(f"{n:2d}  {s:+.0f}   {r:+8.3f}   {d}{flag}")

# 3. Receiver: decide, check parity, decode
dec = [1 if r > 0 else 0 for r in rx]
ok = all(sum(dec[i:i + 9]) % 2 == 0 for i in range(0, len(dec), 9))
data = [b for i in range(0, len(dec), 9) for b in dec[i:i + 8]]
print("\nparity check passes:", ok, "  decoded text:", repr(bits_to_text(data)))

# 4. Error probability: theory Q(A/sigma) and simulation
print("\nA/sigma   theory Q(A/sigma)   simulated (200,000 bits)")
N = 200_000
for ratio in (1.0, 1.25, 2.0, 3.0):
    sg = 1.0 / ratio
    errs = sum(((1.0 + sg * gauss()) < 0.0) for _ in range(N))
    print(f"{ratio:7.2f}   {Q(ratio):.6f}          {errs / N:.6f}")

# 5. Time budget: serialisation plus propagation
L, R = 1500 * 8, 100e6
d_km = 1000
v = 299_792_458.0 / 1.47
t_tx = L / R
t_prop = d_km * 1000 / v
print(f"\n1500-byte packet, 100 Mbit/s, {d_km} km of fibre:")
print(f"transmission {t_tx * 1e6:.1f} us + propagation {t_prop * 1e3:.3f} ms = {(t_tx + t_prop) * 1e3:.3f} ms")

# 6. Bit error rate against SNR for this signalling: Q(sqrt(SNR))
print("\nSNR (dB)   A/sigma   bit error rate")
for snr_db in (0, 4, 8, 10, 12):
    ratio = math.sqrt(10 ** (snr_db / 10))
    print(f"{snr_db:8d}   {ratio:7.3f}   {Q(ratio):.2e}")

# 7. Bits in flight: bandwidth-delay product of the 100 Mbit/s, 1000 km fibre link
bdp = R * t_prop
print(f"\nbits in flight on the link = {bdp:,.0f} bits = {bdp / 8 / 1000:.1f} kB")
print(f"1500 bytes at 1 Mbit/s over 100 m of copper: {L / 1e6 * 1e3:.1f} ms + {100 / 2e8 * 1e6:.2f} us")
