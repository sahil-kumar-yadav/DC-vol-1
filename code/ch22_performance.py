"""Chapter 22 lab: bandwidth, latency, throughput and reliability.

Run:  python3 ch22_performance.py
"""
import math

c = 299792458.0
v = c / 1.47
L = 12000.0            # packet length in bits (1500 bytes)
R = 100e6              # link rate in bit/s
d = 1000e3             # 1000 km of fibre

t_tx = L / R
t_p = d / v
print(f"transmission {t_tx * 1e6:.1f} us, propagation {t_p * 1e3:.3f} ms")

# 1. Stop-and-wait: send one packet, wait for the acknowledgement
cycle = t_tx + 2 * t_p
util = t_tx / cycle
print()
print(f"stop-and-wait cycle = {cycle * 1e3:.3f} ms")
print(f"utilisation = {util * 100:.3f} %, throughput = {util * R / 1e6:.3f} Mbit/s")
W = math.ceil(cycle / t_tx)
print(f"packets needed in flight to fill the link: {W}")
print(f"window of {W} packets = {W * L / 8 / 1e6:.2f} MB")

# 2. Packet success probability from the bit error rate
print()
print("   BER     P(packet ok)   P(packet lost)")
for p in (1e-3, 1e-4, 1e-5, 1e-6, 1e-7):
    ok = (1 - p) ** L
    print(f"{p:7.0e}   {ok:10.6f}     {1 - ok:10.6f}")

# 3. Retransmission: expected transmissions per packet = 1/(1 - loss)
print()
print("loss probability  expected sends  goodput (Mbit/s) of a 100 Mbit/s link")
for loss in (0.0, 0.01, 0.1, 0.5):
    sends = 1 / (1 - loss)
    print(f"{loss:10.2f}        {sends:8.3f}        {R * (1 - loss) / 1e6:8.1f}")

# 4. Queueing delay of a simple queue, mean time = 1/(mu - lambda)
mu = R / L
print()
print(f"service rate mu = {mu:.0f} packets/s")
print(" load   waiting+service time (us)")
for rho in (0.5, 0.8, 0.9, 0.99):
    lam = rho * mu
    print(f"{rho:5.2f}   {1e6 / (mu - lam):10.0f}")

# 5. Availability
print()
print("availability   downtime per year")
for a in (0.99, 0.999, 0.9999, 0.99999):
    mins = (1 - a) * 365 * 24 * 60
    if mins >= 60:
        print(f"{a * 100:10.3f} %   {mins / 60:8.2f} hours")
    else:
        print(f"{a * 100:10.3f} %   {mins:8.2f} minutes")
