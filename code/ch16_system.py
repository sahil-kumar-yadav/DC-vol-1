"""Chapter 16 lab: a complete toy communication system over a noisy binary channel.

Run:  python3 ch16_system.py
"""
import random

rng = random.Random(2026)


def text_to_bits(text):
    return [int(b) for ch in text for b in format(ord(ch), "08b")]


def bits_to_text(bits):
    return "".join(chr(int("".join(map(str, bits[i:i + 8])), 2)) for i in range(0, len(bits), 8))


def channel(bits, p):
    """Binary symmetric channel: each bit is flipped independently with probability p."""
    return [b ^ (rng.random() < p) for b in bits]


def encode_rep3(bits):
    return [b for b in bits for _ in range(3)]


def decode_rep3(bits):
    return [1 if sum(bits[i:i + 3]) >= 2 else 0 for i in range(0, len(bits), 3)]


# 1. Source -> bits -> channel -> bits -> destination
msg = "HI"
tx = text_to_bits(msg)
print("message:", msg, "-> bits:", "".join(map(str, tx)))
rx = channel(tx, 0.0)
print("noiseless channel ->", bits_to_text(rx))

# 2. Uncoded versus repetition code on a channel with p = 0.1
p = 0.1
N = 100_000
data = [rng.getrandbits(1) for _ in range(N)]
rx_plain = channel(data, p)
err_plain = sum(a != b for a, b in zip(data, rx_plain))
rx_coded = decode_rep3(channel(encode_rep3(data), p))
err_coded = sum(a != b for a, b in zip(data, rx_coded))
print(f"\nchannel flip probability p = {p}, {N} data bits")
print(f"uncoded : {err_plain} errors, bit error rate = {err_plain / N:.4f}")
print(f"repeat-3: {err_coded} errors, bit error rate = {err_coded / N:.4f}")
print(f"theory  : uncoded {p:.4f}, repeat-3 {3 * p ** 2 - 2 * p ** 3:.4f}, cost: 3 channel bits per data bit")

# 3. Theory for several p
print("\n    p   repeat-3 error  (3p^2 - 2p^3)")
for p in (0.2, 0.1, 0.01, 0.001):
    print(f"{p:6.3f}   {3 * p ** 2 - 2 * p ** 3:.6f}")
