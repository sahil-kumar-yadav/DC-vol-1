"""Chapter 11 lab: images as numbers.

Run:  python3 ch11_images.py
"""

# 1. An 8 x 8 black-and-white bitmap: one bit per pixel, one byte per row
rows = [0x18, 0x24, 0x42, 0x42, 0x7E, 0x42, 0x42, 0x00]
print("Bitmap of the letter A (1 = black):")
for r in rows:
    print("  " + format(r, "08b").replace("0", ".").replace("1", "#"), f"  0x{r:02X}")
print("size:", len(rows), "bytes =", 8 * len(rows), "bits")
black = [(x, y) for y, r in enumerate(rows) for x in range(8) if (r >> (7 - x)) & 1]
print("black pixels:", len(black))

# 2. Raw image sizes: width x height x bits per pixel / 8
for name, w, h, bpp in [("8x8 1-bit", 8, 8, 1),
                        ("1920x1080 grey 8-bit", 1920, 1080, 8),
                        ("1920x1080 RGB 24-bit", 1920, 1080, 24),
                        ("4000x3000 RGB 24-bit", 4000, 3000, 24)]:
    size = w * h * bpp // 8
    print(f"{name:22s} pixels = {w * h:>10,d}  bytes = {size:>11,d}  MiB = {size / 2**20:8.2f}")

# 3. Colours and levels
print("24-bit colours:", 2 ** 24, "  grey levels at 8 bits:", 2 ** 8)

# 4. A pixel as three bytes, and its hex form
r, g, b = 255, 128, 0
print(f"RGB ({r},{g},{b}) -> #{r:02X}{g:02X}{b:02X}")

# 5. Grey level from colour (ITU-R BT.601 luma weights)
y = 0.299 * r + 0.587 * g + 0.114 * b
print(f"grey = {y:.3f} -> {round(y)}")

# 6. Reducing bit depth: keep only the top k bits of an 8-bit grey value
v = 200
for k in (8, 4, 2, 1):
    code = v >> (8 - k)
    back = code * 255 // (2 ** k - 1)
    print(f"{k} bit(s): code {code:>3d} of {2 ** k - 1:>3d}, rebuilt grey {back:>3d}, error {abs(v - back):>3d}")

# 7. Palette image: 256 colours need one byte per pixel
w, h = 1920, 1080
print("palette image bytes (plus 768-byte palette):", w * h + 3 * 256)
