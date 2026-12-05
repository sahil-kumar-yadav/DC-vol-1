"""Chapter 12 lab: sampling a tone, and raw data rates of audio and video.

Run:  python3 ch12_audio_video.py
"""
import math

# 1. Sample a 1 kHz tone at 8 kHz and quantise to 3 bits (8 levels)
fs, f0, nbits = 8000, 1000, 3
levels = 2 ** nbits
print(f"{fs // f0} samples per period, {levels} levels")
print(" n   t (ms)   x(t)     code  binary")
for n in range(8):
    t = n / fs
    x = math.sin(2 * math.pi * f0 * t)
    code = round((x + 1) / 2 * (levels - 1))
    print(f"{n:2d}  {t * 1000:6.3f}  {x:7.4f}  {code:4d}  {code:03b}")

# 2. Raw audio data rates: sample rate x bits per sample x channels
for name, rate, bits, ch in [("telephone", 8000, 8, 1), ("CD stereo", 44100, 16, 2)]:
    bps = rate * bits * ch
    print(f"{name:10s} {bps:>10,d} bit/s   per minute {bps * 60 // 8:>12,d} bytes")

# 3. Raw video data rates: pixels x bits per pixel x frames per second
for name, w, h, bpp, fps in [("1080p30", 1920, 1080, 24, 30), ("2160p60", 3840, 2160, 24, 60)]:
    bps = w * h * bpp * fps
    print(f"{name:8s} {bps:>15,d} bit/s = {bps / 1e9:6.3f} Gbit/s")

# 4. Compression ratio needed to stream 1080p30 at 5 Mbit/s (illustration)
raw = 1920 * 1080 * 24 * 30
print(f"ratio to reach 5 Mbit/s: {raw / 5e6:.1f} : 1")
