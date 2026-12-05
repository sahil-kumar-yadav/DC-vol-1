"""Chapter 3 lab: self-information and entropy.

Run:  python3 ch03_information.py
"""
import math


def self_information(p):
    """Self-information of an outcome with probability p, in bits."""
    if not 0 < p <= 1:
        raise ValueError("p must satisfy 0 < p <= 1")
    return -math.log2(p)


def entropy(probs):
    """Entropy (bits per symbol) of a discrete distribution."""
    if abs(sum(probs) - 1.0) > 1e-9:
        raise ValueError("probabilities must sum to 1")
    return sum(p * self_information(p) for p in probs if p > 0)


# 1. Self-information of some everyday events
for name, p in [("fair coin face", 1 / 2),
                ("one face of a fair die", 1 / 6),
                ("one card from a 52-card deck", 1 / 52),
                ("likely event (p = 0.9)", 0.9),
                ("rare event (p = 0.1)", 0.1)]:
    print(f"{name:32s} p = {p:.4f}  I = {self_information(p):.4f} bits")

# 2. Entropy of a biased coin for several biases
print()
for p in [0.5, 0.1, 0.01]:
    print(f"biased coin, P(heads) = {p:<5}  H = {entropy([p, 1 - p]):.4f} bits")

# 3. The four-weather example: entropy equals the average code length
weather = {"sunny": 1 / 2, "cloudy": 1 / 4, "rainy": 1 / 8, "stormy": 1 / 8}
code = {"sunny": "0", "cloudy": "10", "rainy": "110", "stormy": "111"}
H = entropy(list(weather.values()))
avg_len = sum(weather[w] * len(code[w]) for w in weather)
print(f"\nweather: H = {H:.4f} bits, average code length = {avg_len:.4f} bits")

# 4. Additivity check: two independent fair coin flips
print(f"\nI(1/4) = {self_information(1/4):.1f} bits = "
      f"{self_information(1/2):.1f} + {self_information(1/2):.1f}")
