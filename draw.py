"""Draw the sleepy owl barista pouring a crooked latte heart (1024x1024)."""
import math
from PIL import Image, ImageDraw, ImageFont

S = 1024
WALL = (250, 226, 190)
WOOD = (146, 90, 52)
WOOD_D = (112, 66, 38)
BROWN = (122, 79, 48)
BROWN_D = (92, 57, 34)
CREAM = (252, 240, 216)
TEAL = (43, 138, 140)
TEAL_D = (31, 104, 108)
ORANGE = (238, 140, 44)
COFFEE = (94, 52, 28)
MILK = (255, 248, 232)
INK = (52, 36, 26)
PINK = (244, 164, 150)

img = Image.new("RGB", (S, S), WALL)
d = ImageDraw.Draw(img)

# cafe backdrop: window with morning sun, hanging lamp, menu board
d.rounded_rectangle([650, 60, 965, 400], radius=28, fill=(255, 244, 205), outline=WOOD, width=14)
d.ellipse([790, 105, 905, 220], fill=(250, 197, 66))
d.line([807, 60, 807, 400], fill=WOOD, width=10)
d.line([650, 230, 965, 230], fill=WOOD, width=10)
d.rounded_rectangle([55, 60, 330, 300], radius=20, fill=(58, 66, 62), outline=WOOD, width=12)
bold = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
f = ImageFont.truetype(bold, 44)
d.text((105, 92), "MENU", font=f, fill=CREAM)
for i, w in enumerate([180, 140, 165]):
    d.line([95, 175 + i * 42, 95 + w, 175 + i * 42], fill=(210, 220, 205), width=9)
d.line([512, 0, 512, 92], fill=INK, width=8)
d.polygon([(452, 160), (572, 160), (532, 92), (492, 92)], fill=ORANGE, outline=INK)
d.ellipse([492, 148, 532, 188], fill=(255, 232, 160))

# counter
d.rectangle([0, 760, S, S], fill=WOOD)
d.rectangle([0, 760, S, 800], fill=WOOD_D)
for x in range(60, S, 150):
    d.line([x, 820, x + 90, 820], fill=WOOD_D, width=7)

# owl body (left, behind counter) with ruffled feather tufts
d.ellipse([150, 330, 560, 810], fill=BROWN)
for (x, y, r) in [(205, 345, 42), (270, 312, 48), (355, 300, 52), (445, 318, 46), (505, 355, 40)]:
    d.ellipse([x - r, y - r, x + r, y + r], fill=BROWN)
d.ellipse([225, 520, 485, 800], fill=CREAM)                      # belly
for yy in (585, 645, 705):                                       # belly scallops
    for xx in (285, 355, 425):
        d.arc([xx - 32, yy - 22, xx + 32, yy + 26], 15, 165, fill=(222, 198, 160), width=7)
# face disc, one eye shut (sleepy), one half-open
d.ellipse([215, 345, 495, 585], fill=CREAM)
d.arc([255, 420, 335, 485], 20, 160, fill=INK, width=13)         # closed eye, curved down
d.ellipse([385, 415, 455, 490], fill=INK)                        # open eye
d.ellipse([408, 428, 432, 452], fill=(255, 255, 255))
d.rectangle([378, 400, 462, 440], fill=CREAM)                    # heavy eyelid
d.line([378, 440, 462, 440], fill=INK, width=9)
d.polygon([(330, 495), (382, 495), (356, 535)], fill=ORANGE, outline=INK)  # beak
d.ellipse([238, 490, 292, 528], fill=PINK)                       # blush
d.ellipse([422, 490, 476, 528], fill=PINK)
# sleepy Zzz
for (x, y, s) in [(545, 300, 54), (600, 235, 72), (672, 155, 92)]:
    d.text((x, y), "Z", font=ImageFont.truetype(bold, s), fill=TEAL_D,
           stroke_width=3, stroke_fill=CREAM)
# apron
d.polygon([(255, 600), (460, 600), (495, 810), (220, 810)], fill=TEAL)
d.line([255, 600, 300, 520], fill=TEAL_D, width=16)
d.line([460, 600, 415, 520], fill=TEAL_D, width=16)
d.rounded_rectangle([310, 700, 405, 775], radius=14, outline=CREAM, width=8)
d.ellipse([338, 655, 378, 695], fill=ORANGE, outline=CREAM, width=6)  # apron badge

# wing reaching right, holding the milk pitcher
d.polygon([(455, 600), (660, 520), (700, 585), (500, 700)], fill=BROWN_D)
d.ellipse([620, 500, 715, 600], fill=BROWN_D)
# pitcher, tilted
d.polygon([(655, 455), (800, 410), (835, 545), (700, 600)], fill=(205, 212, 218), outline=INK)
d.polygon([(655, 455), (800, 410), (812, 455), (668, 500)], fill=MILK, outline=INK)
d.arc([790, 430, 880, 545], -70, 95, fill=INK, width=15)         # handle
d.polygon([(655, 455), (610, 490), (668, 500)], fill=(205, 212, 218), outline=INK)  # spout

# milk stream down into the mug
for i in range(26):
    t = i / 25
    x = 625 - 55 * t + 10 * math.sin(t * 5)
    y = 492 + 185 * t
    r = 9 - 3 * t
    d.ellipse([x - r, y - r, x + r, y + r], fill=MILK)

# big mug on the counter, front right
d.ellipse([800, 715, 975, 910], outline=(196, 64, 54), width=46)
d.rounded_rectangle([430, 665, 855, 960], radius=55, fill=(196, 64, 54), outline=INK, width=10)
d.ellipse([430, 635, 855, 725], fill=COFFEE, outline=INK, width=9)   # coffee surface
# hilariously crooked latte heart: lopsided, tilted, one lobe huge
heart = []
for i in range(80):
    t = 2 * math.pi * i / 80
    x = 16 * math.sin(t) ** 3
    y = 13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)
    heart.append((x, y))
pts = []
for x, y in heart:
    sx = x * (6.4 if x > 0 else 4.6)          # right lobe much bigger
    sy = -y * 2.9
    a = math.radians(-16)                      # tilted
    pts.append((640 + sx * math.cos(a) - sy * math.sin(a),
                682 + sx * math.sin(a) + sy * math.cos(a)))
d.polygon(pts, fill=MILK)
d.ellipse([520, 655, 565, 678], fill=MILK)     # stray milk blobs
d.ellipse([745, 690, 782, 708], fill=MILK)
# saucer + spoon
d.ellipse([400, 935, 890, 992], fill=CREAM, outline=INK, width=7)

img.save("art.png")
print("art.png", img.size)
