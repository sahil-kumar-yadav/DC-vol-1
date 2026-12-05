"""Chapter 23 lab: noise, interference and distortion.

Run:  python3 ch23_impairments.py
"""
import math
import random

rng = random.Random(11)


def gauss():
    u1, u2 = 1.0 - rng.random(), rng.random()
    return math.sqrt(-2.0 * math.log(u1)) * math.cos(2.0 * math.pi * u2)


def db(x):
    return 10 * math.log10(x)


def undb(x):
    return 10 ** (x / 10)


# 1. SNR and SINR
S = -70.0                 # dBm
N = -95.0
I = -85.0
mw = lambda dbm: 10 ** (dbm / 10)
print(f"signal {S} dBm, noise {N} dBm, interference {I} dBm")
print(f"SNR  = {S - N:.2f} dB")
print(f"SINR = {db(mw(S) / (mw(N) + mw(I))):.2f} dB")

# 2. Cascade of amplifier stages (Friis noise formula)
stages = [("LNA", 20.0, 1.5), ("mixer", -6.0, 8.0), ("IF amp", 30.0, 4.0)]
F_tot, G_run = 0.0, 1.0
for i, (name, g_db, nf_db) in enumerate(stages):
    F = undb(nf_db)
    F_tot = F if i == 0 else F_tot + (F - 1) / G_run
    G_run *= undb(g_db)
print()
print(f"cascade noise figure = {db(F_tot):.2f} dB, total gain = {db(G_run):.1f} dB")
bad = [stages[1], stages[0], stages[2]]
F_tot, G_run = 0.0, 1.0
for i, (name, g_db, nf_db) in enumerate(bad):
    F = undb(nf_db)
    F_tot = F if i == 0 else F_tot + (F - 1) / G_run
    G_run *= undb(g_db)
print(f"mixer first          = {db(F_tot):.2f} dB")

# 3. Intersymbol interference from an echo: r[n] = x[n] + a*x[n-1] + noise
def ber(a, sigma, nbits=200000):
    errors = 0
    prev = 1.0
    for _ in range(nbits):
        x = 1.0 if rng.random() < 0.5 else -1.0
        r = x + a * prev + sigma * gauss()
        errors += (r > 0) != (x > 0)
        prev = x
    return errors / nbits

print()
print("echo a   BER (sigma = 0.3)")
for a in (0.0, 0.3, 0.5, 0.7):
    print(f"{a:6.1f}   {ber(a, 0.3):.5f}")

# 4. Rayleigh fading: fraction of time the power is 10 dB below the mean
n = 200000
below = 0
for _ in range(n):
    h2 = (gauss() ** 2 + gauss() ** 2) / 2.0   # mean power 1
    below += h2 < 0.1
print()
print(f"simulated fraction of time 10 dB below mean: {below / n:.4f}")
print(f"theory 1 - exp(-0.1)                       : {1 - math.exp(-0.1):.4f}")

# 5. Delay spread and symbol time
spread = 1e-6
print()
print(f"delay spread {spread * 1e6:.0f} us:")
for Rs in (1e4, 1e5, 1e6, 1e7):
    Ts = 1 / Rs
    print(f"  Rs = {Rs / 1e3:7.0f} ksym/s  Ts = {Ts * 1e6:8.2f} us  Ts/spread = {Ts / spread:8.2f}")
