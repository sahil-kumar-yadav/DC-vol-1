"""Chapter 19 lab: topologies, header overhead and store-and-forward delay.

Run:  python3 ch19_architectures.py
"""

# 1. Number of links needed to connect n nodes
print("  n   full mesh n(n-1)/2   star n   ring n   bus")
for n in (3, 5, 10, 50, 100):
    print(f"{n:3d}   {n * (n - 1) // 2:16d}   {n:6d}   {n:6d}   1 shared")

# 2. Header overhead for one full-size Ethernet frame carrying TCP over IPv4
payload = 1460       # bytes of application data
tcp, ip = 20, 20     # minimum header sizes in bytes
eth_header, fcs = 14, 4
frame = payload + tcp + ip + eth_header + fcs
wire = frame + 8 + 12   # plus preamble (8) and inter-frame gap (12)
print(f"\nframe = {payload} + {tcp} + {ip} + {eth_header} + {fcs} = {frame} bytes")
print(f"efficiency of the frame      = {payload / frame * 100:.1f} %")
print(f"efficiency with preamble+gap = {payload / wire * 100:.1f} % (on the wire: {wire} bytes)")
for size in (64, 200, 1460):
    print(f"payload {size:5d} bytes: efficiency {size / (size + tcp + ip + eth_header + fcs + 20) * 100:5.1f} %")

# 3. Serialisation (transmission) time of a packet
L = 1500 * 8
for R, name in [(1e6, "1 Mbit/s"), (100e6, "100 Mbit/s"), (1e9, "1 Gbit/s")]:
    print(f"{name:11s}: {L / R * 1e6:10.1f} microseconds for 1500 bytes")

# 4. Store and forward: the whole packet must arrive before it is sent on
R = 100e6
for hops in (1, 2, 3, 5):
    print(f"{hops} link(s) at 100 Mbit/s: {hops * L / R * 1e6:6.0f} microseconds (no propagation, no queueing)")

# 5. Circuit versus packet: a 64 kbit/s call, 20 ms of speech per packet
rate, ms = 64000, 20
bytes_per_packet = rate * ms // 1000 // 8
print(f"\n{ms} ms of 64 kbit/s speech = {bytes_per_packet} bytes; with 40 header bytes "
      f"the stream needs {(bytes_per_packet + 40) * 8 * 1000 // ms} bit/s")
