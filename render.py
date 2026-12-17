"""Render the Night Shift Operator mission patch (build-time only, uses Pillow).

Design: a bold circular sleeve patch. A cream helmeted operator head with a
dark visor and one glowing eye-slit sits in front of a big orange crescent;
a tilted orbit ring with a satellite node crosses the emblem. Five flat
colours, two lines of straight capital lettering, readable at sleeve size.
"""
import math
from PIL import Image, ImageDraw, ImageFont

S = 4                      # supersample factor
W = 1024 * S
NAVY = (13, 32, 54)
CREAM = (243, 231, 201)
ORANGE = (232, 106, 44)
TEAL = (53, 196, 181)
MUSTARD = (242, 177, 52)
FONT = "/usr/share/fonts/truetype/noto/NotoSans-Black.ttf"


def sc(v):
    return int(round(v * S))


def box(cx, cy, rx, ry):
    return [sc(cx - rx), sc(cy - ry), sc(cx + rx), sc(cy + ry)]


def star4(d, cx, cy, r, fill):
    pts = []
    for i in range(8):
        ang = math.pi / 2 * (i // 2) + (math.pi / 4 if i % 2 else 0)
        rad = r if i % 2 == 0 else r * 0.22
        pts.append((sc(cx + rad * math.cos(ang - math.pi / 2)),
                    sc(cy + rad * math.sin(ang - math.pi / 2))))
    d.polygon(pts, fill=fill)


def tracked_text(d, cx, cy, text, size, fill, tracking):
    font = ImageFont.truetype(FONT, sc(size))
    widths = [d.textlength(ch, font=font) for ch in text]
    total = sum(widths) + sc(tracking) * (len(text) - 1)
    x = sc(cx) - total / 2
    for ch, w in zip(text, widths):
        d.text((x, sc(cy)), ch, font=font, fill=fill, anchor="lm")
        x += w + sc(tracking)


def main():
    img = Image.new("RGB", (W, W), NAVY)
    d = ImageDraw.Draw(img)

    # --- patch body: cream rim, navy field, dashed stitch ring ---
    d.ellipse(box(512, 512, 478, 478), fill=CREAM)
    d.ellipse(box(512, 512, 448, 448), fill=ORANGE)
    d.ellipse(box(512, 512, 424, 424), fill=NAVY)
    for i in range(72):
        a0 = i * 5
        d.arc(box(512, 512, 436, 436), a0, a0 + 2.4, fill=CREAM, width=sc(5))

    # --- crescent moon behind the head (orange disc, navy bite) ---
    d.ellipse(box(428, 470, 252, 252), fill=ORANGE)
    d.ellipse(box(512, 418, 228, 228), fill=NAVY)

    # --- stars ---
    star4(d, 252, 330, 34, CREAM)
    star4(d, 782, 300, 26, CREAM)
    star4(d, 806, 640, 30, MUSTARD)
    d.ellipse(box(716, 432, 9, 9), fill=CREAM)
    d.ellipse(box(238, 560, 8, 8), fill=TEAL)

    # --- operator head: helmet dome + jaw block ---
    # neck / collar
    d.polygon([(sc(442), sc(716)), (sc(582), sc(716)),
               (sc(626), sc(782)), (sc(398), sc(782))], fill=TEAL)
    # head
    d.rounded_rectangle([sc(378), sc(330), sc(646), sc(728)],
                        radius=sc(128), fill=CREAM)
    # helmet stripe over the dome
    d.pieslice(box(512, 470, 134, 150), 180, 360, fill=ORANGE)
    d.rounded_rectangle([sc(378), sc(452), sc(646), sc(478)],
                        radius=sc(10), fill=ORANGE)
    # ear discs (headset)
    for cx in (366, 658):
        d.ellipse(box(cx, 560, 46, 46), fill=ORANGE)
        d.ellipse(box(cx, 560, 22, 22), fill=NAVY)
        d.ellipse(box(cx, 560, 9, 9), fill=TEAL)
    # antenna with star tip
    d.line([(sc(512), sc(332)), (sc(512), sc(262))], fill=CREAM, width=sc(14))
    star4(d, 512, 238, 34, MUSTARD)
    # visor
    d.rounded_rectangle([sc(416), sc(500), sc(608), sc(612)],
                        radius=sc(52), fill=NAVY)
    # glowing eye-slit + pupil dot
    d.rounded_rectangle([sc(448), sc(544), sc(576), sc(568)],
                        radius=sc(12), fill=TEAL)
    d.ellipse(box(512, 556, 13, 13), fill=CREAM)
    # mouth grille
    for i, x in enumerate((472, 500, 528, 552)):
        d.rounded_rectangle([sc(x), sc(646), sc(x + 12), sc(686)],
                            radius=sc(6), fill=NAVY)

    # --- orbit ring (tilted ellipse on its own layer) + satellite node ---
    layer = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    ld.ellipse(box(512, 512, 392, 138), outline=TEAL + (255,), width=sc(13))
    layer = layer.rotate(18, resample=Image.BICUBIC, center=(sc(512), sc(512)))
    img.paste(Image.alpha_composite(img.convert("RGBA"), layer).convert("RGB"),
              (0, 0))
    d = ImageDraw.Draw(img)
    # satellite node on the ring, lower right, with a tiny panel
    ang = math.radians(38)
    nx = 512 + 392 * math.cos(ang) * math.cos(math.radians(-18)) \
        - 138 * math.sin(ang) * math.sin(math.radians(-18))
    ny = 512 + 392 * math.cos(ang) * math.sin(math.radians(-18)) \
        + 138 * math.sin(ang) * math.cos(math.radians(-18))
    d.rounded_rectangle([sc(nx - 58), sc(ny - 16), sc(nx + 58), sc(ny + 16)],
                        radius=sc(8), fill=MUSTARD)
    d.ellipse(box(nx, ny, 30, 30), fill=CREAM)
    d.ellipse(box(nx, ny, 14, 14), fill=ORANGE)

    # --- lettering: two straight capital lines, exact spelling ---
    tracked_text(d, 512, 172, "NIGHT SHIFT", 66, CREAM, 5)
    tracked_text(d, 512, 850, "OPERATOR", 66, CREAM, 16)

    out = img.resize((1024, 1024), Image.LANCZOS)
    out.save("entry.png", optimize=True)
    print("entry.png written", out.size)


if __name__ == "__main__":
    main()
