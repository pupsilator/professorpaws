"""Generate a simple Professor Paws icon (.ico) for the desktop shortcut."""
from PIL import Image, ImageDraw

S = 256
img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
d = ImageDraw.Draw(img)

# rounded background with gradient-ish fill
for y in range(S):
    t = y / S
    r = int(99 + (79 - 99) * t)
    g = int(102 + (70 - 102) * t)
    b = int(241 + (229 - 241) * t)
    d.line([(0, y), (S, y)], fill=(r, g, b, 255))

# mask rounded corners
mask = Image.new("L", (S, S), 0)
md = ImageDraw.Draw(mask)
md.rounded_rectangle([0, 0, S - 1, S - 1], radius=56, fill=255)
img.putalpha(mask)

d = ImageDraw.Draw(img)

# ears
d.polygon([(58, 92), (92, 40), (120, 96)], fill=(203, 213, 225, 255))
d.polygon([(198, 92), (164, 40), (136, 96)], fill=(203, 213, 225, 255))
d.polygon([(70, 88), (92, 58), (108, 96)], fill=(248, 113, 113, 255))
d.polygon([(186, 88), (164, 58), (148, 96)], fill=(248, 113, 113, 255))

# head
d.ellipse([48, 72, 208, 220], fill=(226, 232, 240, 255))

# cheeks / fur shading
d.ellipse([70, 150, 130, 205], fill=(241, 245, 249, 255))
d.ellipse([126, 150, 186, 205], fill=(241, 245, 249, 255))

# glasses
d.ellipse([72, 112, 120, 158], outline=(15, 23, 42, 255), width=6)
d.ellipse([136, 112, 184, 158], outline=(15, 23, 42, 255), width=6)
d.line([(120, 132), (136, 132)], fill=(15, 23, 42, 255), width=6)

# eyes
d.ellipse([88, 126, 106, 144], fill=(15, 23, 42, 255))
d.ellipse([150, 126, 168, 144], fill=(15, 23, 42, 255))

# nose
d.polygon([(122, 166), (134, 166), (128, 176)], fill=(244, 114, 182, 255))
# smile
d.arc([108, 168, 128, 190], 20, 160, fill=(15, 23, 42, 255), width=4)
d.arc([128, 168, 148, 190], 20, 160, fill=(15, 23, 42, 255), width=4)

img.save("paw.ico", sizes=[(256, 256), (128, 128), (64, 64), (48, 48), (32, 32), (16, 16)])
print("paw.ico saved")
