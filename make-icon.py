#!/usr/bin/env python3
"""《第七病房》app icon — hand-drawn with PIL.
Dark-green hospital corridor, ward door No.7 at the end, head-nurse
silhouette in the frosted door window, huge blood-red 7.
Rendered at 4x then downscaled for clean edges."""
import random
from PIL import Image, ImageDraw, ImageFilter, ImageFont

S = 4                      # supersample
W = 1024 * S
random.seed(7)

def C(hexs, a=255):
    h = hexs.lstrip('#')
    return tuple(int(h[i:i+2], 16) for i in (0, 2, 4)) + (a,)

def P(*pts):
    return [(x * S, y * S) for x, y in pts]

img = Image.new('RGBA', (W, W), C('#04100b'))
d = ImageDraw.Draw(img, 'RGBA')

# ---- corridor shell -------------------------------------------------------
# back wall
d.rectangle(P((292, 168), (732, 872)), fill=C('#16281f'))
# ceiling / floor / side walls
d.polygon(P((0, 0), (1024, 0), (732, 168), (292, 168)), fill=C('#0a1712'))
d.polygon(P((0, 1024), (292, 872), (732, 872), (1024, 1024)), fill=C('#07120d'))
d.polygon(P((0, 0), (292, 168), (292, 872), (0, 1024)), fill=C('#0e2018'))
d.polygon(P((1024, 0), (732, 168), (732, 872), (1024, 1024)), fill=C('#0c1c15'))

# wall grime bands (dirty lower wall, hospital two-tone)
d.polygon(P((0, 640), (292, 600), (292, 872), (0, 1024)), fill=C('#0a1a12'))
d.polygon(P((1024, 640), (732, 600), (732, 872), (1024, 1024)), fill=C('#091811'))
d.line(P((0, 640), (292, 600)), fill=C('#3d5a48', 160), width=5 * S)
d.line(P((1024, 640), (732, 600)), fill=C('#3d5a48', 160), width=5 * S)

# side doorways (dark, skewed by perspective)
d.polygon(P((58, 330), (196, 372), (196, 838), (58, 930)), fill=C('#030a07'))
d.polygon(P((58, 330), (196, 372), (196, 838), (58, 930)), outline=C('#2c4638', 200), width=6 * S)
d.polygon(P((966, 330), (828, 372), (828, 838), (966, 930)), fill=C('#030a07'))
d.polygon(P((966, 330), (828, 372), (828, 838), (966, 930)), outline=C('#2c4638', 200), width=6 * S)

d.polygon(P((84, 372), (172, 402), (172, 800), (84, 872)), outline=C('#1c3226'), width=5 * S)
d.polygon(P((940, 372), (852, 402), (852, 800), (940, 872)), outline=C('#1c3226'), width=5 * S)
d.polygon(P((112, 430), (146, 442), (146, 560), (112, 576)), fill=C('#12241b'))
d.polygon(P((912, 430), (878, 442), (878, 560), (912, 576)), fill=C('#12241b'))

# faded red cross sign on left wall
cx, cy, r, t = 128, 252, 46, 17
d.ellipse(P((cx - r, cy - r), (cx + r, cy + r)), fill=C('#66766a'))
d.rectangle(P((cx - t, cy - r + 12), (cx + t, cy + r - 12)), fill=C('#8e1420'))
d.rectangle(P((cx - r + 12, cy - t), (cx + r - 12, cy + t)), fill=C('#8e1420'))

for _ in range(26):
    x = random.uniform(310, 714); y = random.uniform(180, 420); ln = random.uniform(120, 420)
    d.line(P((x, y), (x + random.uniform(-8, 8), y + ln)), fill=C('#0d1f16'), width=random.randint(3, 9) * S)
for _ in range(16):
    x = random.choice([random.uniform(10, 280), random.uniform(744, 1014)])
    y = random.uniform(60, 500); ln = random.uniform(100, 340)
    d.line(P((x, y), (x + random.uniform(-10, 10), y + ln)), fill=C('#081711'), width=random.randint(3, 8) * S)

# ---- fluorescent tube on ceiling ------------------------------------------
glow = Image.new('RGBA', (W, W), (0, 0, 0, 0))
gd = ImageDraw.Draw(glow)
gd.polygon(P((330, 92), (694, 92), (660, 140), (364, 140)), fill=C('#bfe8d2', 120))
glow = glow.filter(ImageFilter.GaussianBlur(38 * S))
img.alpha_composite(glow)
d = ImageDraw.Draw(img, 'RGBA')
d.polygon(P((352, 98), (672, 98), (648, 132), (376, 132)), fill=C('#dff5e6'))
d.polygon(P((352, 98), (672, 98), (648, 132), (376, 132)), outline=C('#5d7a68'), width=4 * S)
# cold light spill down the corridor
spill = Image.new('RGBA', (W, W), (0, 0, 0, 0))
sd = ImageDraw.Draw(spill)
sd.polygon(P((376, 132), (648, 132), (760, 900), (264, 900)), fill=C('#9fd8bb', 34))
spill = spill.filter(ImageFilter.GaussianBlur(60 * S))
img.alpha_composite(spill)
d = ImageDraw.Draw(img, 'RGBA')

# ---- ward door No.7 --------------------------------------------------------
# frame
d.rectangle(P((376, 236), (648, 884)), fill=C('#55685a'))
d.rectangle(P((388, 248), (636, 884)), fill=C('#3c4f42'))
# door leaf
d.rectangle(P((400, 260), (624, 884)), fill=C('#10231a'))
# door panels
d.rectangle(P((424, 560), (600, 700)), outline=C('#1e3a2b'), width=7 * S)
d.rectangle(P((424, 724), (600, 856)), outline=C('#1e3a2b'), width=7 * S)
# handle
d.ellipse(P((584, 596), (610, 622)), fill=C('#7d8b7a'))
d.rectangle(P((592, 604), (624, 614)), fill=C('#7d8b7a'))

# frosted window with the head nurse behind it
win = (446, 292, 578, 512)
d.rectangle(P((win[0] - 10, win[1] - 10), (win[2] + 10, win[3] + 10)), fill=C('#46584c'))
d.rectangle(P((win[0], win[1]), (win[2], win[3])), fill=C('#a8c4ae'))
# nurse silhouette: hair, head, shoulders, cap
sil = C('#0a1410', 235)
d.ellipse(P((464, 322), (560, 452)), fill=sil)                       # hair mass
d.polygon(P((452, 512), (466, 442), (558, 442), (572, 512)), fill=sil)  # shoulders
d.ellipse(P((486, 348), (538, 428)), fill=C('#16241d', 255))        # face shadow
# nurse cap
d.polygon(P((472, 350), (552, 350), (540, 308), (484, 308)), fill=C('#d4dccb', 245))
d.rectangle(P((506, 320), (518, 342)), fill=C('#a31621', 240))
d.rectangle(P((500, 326), (524, 336)), fill=C('#a31621', 240))
# frosted-glass streaks over her
for i in range(9):
    x = random.uniform(win[0], win[2])
    d.line(P((x, win[1]), (x + random.uniform(-14, 14), win[3])),
           fill=C('#7e9a86'), width=random.randint(1, 2) * S)

# ---- the huge blood-red 7 --------------------------------------------------
font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf', 415 * S)
seven = Image.new('RGBA', (W, W), (0, 0, 0, 0))
td = ImageDraw.Draw(seven)
bbox = td.textbbox((0, 0), '7', font=font)
tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
tx = (W - tw) // 2 - bbox[0]
ty = int(522 * S) - bbox[1]
# dark underpaint offset (painted-on look)
td.text((tx + 7 * S, ty + 9 * S), '7', font=font, fill=C('#3d0408', 220))
td.text((tx, ty), '7', font=font, fill=C('#c1121f'))
# drips from the top bar and the diagonal foot
for dx, ln, wd in [(398, 110, 12), (456, 66, 9), (588, 150, 13), (626, 84, 9), (500, 190, 10)]:
    td.rounded_rectangle(P((dx, 574), (dx + wd, 574 + ln)), radius=wd * S // 2, fill=C('#a50e1a'))
    td.ellipse(P((dx - 3, 574 + ln), (dx + wd + 3, 574 + ln + wd + 8)), fill=C('#a50e1a'))
# splatter
for _ in range(55):
    x, y = random.uniform(366, 668), random.uniform(540, 900)
    r = random.uniform(2, 9)
    td.ellipse(P((x - r, y - r), (x + r, y + r)), fill=C('#b0101d', random.randint(120, 235)))
# distress: scratch the paint back to door colour
for _ in range(30):
    x, y = random.uniform(386, 650), random.uniform(550, 880)
    ln, ang = random.uniform(18, 90), random.uniform(-0.6, 0.6)
    td.line(P((x, y), (x + ln, y + ln * ang)), fill=C('#10231a', random.randint(90, 200)),
            width=random.randint(2, 5) * S)
img.alpha_composite(seven)
d = ImageDraw.Draw(img, 'RGBA')

# ---- floor: light pool + red reflection ------------------------------------
pool = Image.new('RGBA', (W, W), (0, 0, 0, 0))
pd = ImageDraw.Draw(pool)
pd.ellipse(P((300, 856), (724, 992)), fill=C('#9fd8bb', 52))
pd.ellipse(P((420, 872), (604, 968)), fill=C('#c1121f', 66))
pool = pool.filter(ImageFilter.GaussianBlur(30 * S))
img.alpha_composite(pool)
d = ImageDraw.Draw(img, 'RGBA')
# floor tile perspective lines
for x0, x1 in [(120, 380), (330, 462), (512, 512), (694, 562), (904, 644)]:
    d.line(P((x0, 1024), (x1, 884)), fill=C('#1d3327', 170), width=5 * S)

# ---- grime, scratches, vignette --------------------------------------------
for _ in range(520):
    x, y = random.uniform(0, 1024), random.uniform(0, 1024)
    r = random.uniform(0.8, 2.2)
    col = C('#000000', random.randint(14, 44)) if random.random() < 0.82 else C('#cfe4d2', random.randint(6, 16))
    d.ellipse(P((x - r, y - r), (x + r, y + r)), fill=col)
for _ in range(20):
    x, y = random.uniform(0, 1024), random.uniform(0, 1024)
    ln = random.uniform(30, 200)
    d.line(P((x, y), (x + ln * random.uniform(-0.2, 0.2), y + ln)),
           fill=C('#000000', random.randint(30, 90)), width=random.randint(1, 3) * S)

vig = Image.new('L', (W, W), 0)
vd = ImageDraw.Draw(vig)
vd.ellipse(P((-300, -300), (1324, 1324)), fill=255)
vig = vig.filter(ImageFilter.GaussianBlur(190 * S))
black = Image.new('RGBA', (W, W), C('#000000'))
img = Image.composite(img, black, vig)

out = img.convert('RGB').resize((1024, 1024), Image.LANCZOS)
out.save('/tmp/icon-1024.png')
# small-size proof sheet: 192 / 96 / 48 on dark + light
sheet = Image.new('RGB', (760, 300), (24, 24, 24))
x = 20
for sz in (256, 192, 96, 48):
    sheet.paste(out.resize((sz, sz), Image.LANCZOS), (x, 20))
    x += sz + 18
sheet.save('/tmp/icon-proof.png')
print('done')
