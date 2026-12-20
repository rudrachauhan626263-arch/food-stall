"""
Make the printable QR poster and plain QR code for Diya Delights.

    python3 tools/make_qr_poster.py

Writes into marketing/:
    qr-code.png, qr-poster.png, qr-poster.pdf
Change URL below if the website address changes, then re-run and reprint.

Needs: pip install pillow opencv-python numpy
Fonts: Lora (Google Fonts) and Inter. Set the two font folders below to
where they are on your computer.
"""
import os
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

URL = "https://diyadelight.netlify.app"
BG = (23, 13, 28); CARD = (36, 21, 42); LINE = (58, 38, 64)
TEXT = (247, 235, 216); MUTED = (203, 184, 166); GOLD = (242, 168, 59)
BLUE = (157, 178, 255); GREEN = (141, 208, 160); CREAM = (251, 243, 230)
GF = os.environ.get("LORA_DIR", "/usr/share/fonts/truetype/google-fonts/")
INTER = os.environ.get("INTER_DIR", "/usr/share/fonts/opentype/inter/")

def lora(size, wght=600, italic=False):
    f = ImageFont.truetype(GF + ("Lora-Italic-Variable.ttf" if italic else "Lora-Variable.ttf"), size)
    try: f.set_variation_by_axes([wght])
    except Exception: pass
    return f
def inter(size, w="SemiBold"):
    return ImageFont.truetype(INTER + f"Inter-{w}.otf", size)

# ---- QR matrix (EC level H so it survives smudges) ----
p = cv2.QRCodeEncoder_Params(); p.correction_level = cv2.QRCodeEncoder_CORRECT_LEVEL_H
enc = cv2.QRCodeEncoder.create(p)
m = enc.encode(URL)            # 255 = light, 0 = dark, includes quiet zone
# strip the encoder's quiet zone, we draw our own
dark = (m == 0)
ys, xs = np.where(dark); dark = dark[ys.min():ys.max()+1, xs.min():xs.max()+1]
N = dark.shape[0]

def draw_qr(size, fg, bg, quiet=4):
    mod = size // (N + 2*quiet)
    img = Image.new("RGB", (mod*(N+2*quiet),)*2, bg)
    d = ImageDraw.Draw(img)
    for y in range(N):
        for x in range(N):
            if dark[y, x]:
                x0, y0 = (x+quiet)*mod, (y+quiet)*mod
                d.rectangle([x0, y0, x0+mod-1, y0+mod-1], fill=fg)
    return img

# plain QR
plain = draw_qr(1200, (23, 13, 28), (255, 255, 255))
OUTDIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "marketing")
os.makedirs(OUTDIR, exist_ok=True)
plain.save(os.path.join(OUTDIR, "qr-code.png"), dpi=(300, 300))

# ---- poster, A5 at 300 dpi ----
W, H = 1748, 2480
im = Image.new("RGB", (W, H), BG)

# soft glow behind diya
glow = Image.new("L", (W, H), 0)
ImageDraw.Draw(glow).ellipse([W/2-360, 120, W/2+360, 840], fill=150)
glow = glow.filter(ImageFilter.GaussianBlur(120))
im.paste(Image.new("RGB", (W, H), GOLD), (0, 0), glow.point(lambda v: int(v*0.55)))
d = ImageDraw.Draw(im)

def bez(p0, p1, p2, p3, n=40):
    return [tuple((1-t)**3*np.array(p0)+3*(1-t)**2*t*np.array(p1)+3*(1-t)*t**2*np.array(p2)+t**3*np.array(p3)) for t in np.linspace(0,1,n)]
def flame(cx, top, bot, w):
    right = bez((cx, top), (cx+w*0.6, top+(bot-top)*0.45), (cx+w, bot-(bot-top)*0.2), (cx, bot))
    left = bez((cx, bot), (cx-w, bot-(bot-top)*0.2), (cx-w*0.6, top+(bot-top)*0.45), (cx, top))
    return right + left

cx = W/2
d.polygon(flame(cx, 190, 520, 125), fill=GOLD)
d.polygon(flame(cx, 340, 510, 55), fill=(255, 230, 174))
d.rounded_rectangle([cx-9, 505, cx+9, 555], 6, fill=(58, 34, 20))
# bowl
bowl = [(cx-340, 560)] + bez((cx-340, 560), (cx-230, 760), (cx+230, 760), (cx+340, 560)) + [(cx+340, 560)]
d.polygon(bowl, fill=(194, 98, 47))
d.ellipse([cx-345, 528, cx+345, 592], fill=(142, 62, 31))
d.ellipse([cx-290, 535, cx+290, 575], fill=(91, 36, 18))
for i, dx in enumerate([-160, -80, 0, 80, 160]):
    yy = 640 + (12 if abs(dx) < 100 else 0) + (6 if dx == 0 else 0)
    d.ellipse([cx+dx-14, yy-14, cx+dx+14, yy+14], fill=(242, 193, 78))
d.ellipse([cx-130, 712, cx+130, 742], fill=(142, 62, 31))
for (sx, sy, r) in [(cx-470, 300, 8), (cx+470, 230, 10), (cx+520, 470, 6), (cx-540, 520, 6), (cx-380, 160, 5), (cx+360, 120, 5)]:
    d.ellipse([sx-r, sy-r, sx+r, sy+r], fill=(242, 193, 78))

def ctext(y, s, font, fill):
    w = d.textlength(s, font=font); d.text(((W-w)/2, y), s, font=font, fill=fill)

# title: "Diya " regular + "Delights" italic gold
f1, f2 = lora(170, 650), lora(170, 450, italic=True)
a, b = "Diya ", "Delights"
wa, wb = d.textlength(a, font=f1), d.textlength(b, font=f2)
x0 = (W - wa - wb) / 2
d.text((x0, 800), a, font=f1, fill=TEXT); d.text((x0+wa, 800), b, font=f2, fill=GOLD)
ctext(1025, "Fresh bites  ·  VR thrills  ·  Handmade eco goodies", inter(46, "Medium"), MUTED)

# QR card
qs = 740
qr = draw_qr(qs, BG, CREAM, quiet=3)
qr = qr.resize((qs, qs), Image.NEAREST)
cardx0, cardy0 = (W-qs-80)//2, 1110
d.rounded_rectangle([cardx0, cardy0, cardx0+qs+80, cardy0+qs+80], 56, fill=CREAM)
im.paste(qr, (cardx0+40, cardy0+40))

# scan label
yy = cardy0 + qs + 80 + 45
ctext(yy, "Scan to order & book", lora(92, 600, italic=True), TEXT)

# three chips
labels = [("Food & Drinks", GOLD), ("VR Arena", BLUE), ("Eco Products", GREEN)]
fch = inter(40, "Bold")
pad, gap = 44, 26
widths = [d.textlength(t, font=fch) + 2*pad + 34 for t, _ in labels]
x = (W - sum(widths) - gap*2) / 2; cy = yy + 160
for (t, c), w in zip(labels, widths):
    d.rounded_rectangle([x, cy, x+w, cy+96], 48, fill=CARD, outline=LINE, width=3)
    d.ellipse([x+pad-4, cy+40, x+pad+14, cy+58], fill=c)
    d.text((x+pad+34, cy+24), t, font=fch, fill=TEXT)
    x += w + gap

# footer
fy = H - 190
d.line([(160, fy), (W-160, fy)], fill=LINE, width=3)
ctext(fy+35, "Order here · Pay by UPI · Pick up or get it delivered", inter(40, "Medium"), MUTED)
ctext(fy+95, "Instagram  @diya_delight_", inter(44, "Bold"), GOLD)

im.save(os.path.join(OUTDIR, "qr-poster.png"), dpi=(300, 300))
im.save(os.path.join(OUTDIR, "qr-poster.pdf"), resolution=300)

# ---- verify both decode ----
det = cv2.QRCodeDetector()
for f in [os.path.join(OUTDIR, "qr-code.png"), os.path.join(OUTDIR, "qr-poster.png")]:
    img = cv2.imread(f)
    val, *_ = det.detectAndDecode(img)
    small = cv2.resize(img, None, fx=0.35, fy=0.35)
    val2, *_ = det.detectAndDecode(small)
    print(f, "->", repr(val), "| small ->", repr(val2))
