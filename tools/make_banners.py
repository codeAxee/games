"""Code-drawn 1024x500 banners + icons for the older projects that have no clean store art.
Usage: python tools/make_banners.py <ricochet_menu> <ricochet_aim> <ricochet_flight> <sa_dir>"""
import sys, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = lambda w, s: ImageFont.truetype(os.path.join(ROOT, "fonts", f"Geist-{w}.ttf"), s)

def grad(w, h, c1, c2):
    im = Image.new("RGB", (w, h)); d = ImageDraw.Draw(im)
    for x in range(w):
        t = x / (w - 1); d.line([(x, 0), (x, h)], fill=tuple(int(c1[i] + (c2[i] - c1[i]) * t) for i in range(3)))
    return im

def rounded(im, r):
    m = Image.new("L", im.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, *im.size], r, fill=255)
    out = im.convert("RGBA"); out.putalpha(m); return out

def phone(shot, h):
    s = Image.open(shot).convert("RGB")
    w = int(h * 9 / 16); s = s.resize((w, h), Image.LANCZOS) if abs(s.width / s.height - 9 / 16) < .02 else s.crop(center_crop(s)).resize((w, h), Image.LANCZOS)
    frame = Image.new("RGBA", (w + 16, h + 16), (0, 0, 0, 0))
    ImageDraw.Draw(frame).rounded_rectangle([0, 0, w + 15, h + 15], 30, fill=(12, 12, 18, 255), outline=(255, 255, 255, 60), width=2)
    frame.alpha_composite(rounded(s, 22), (8, 8)); return frame

def center_crop(s):
    tw = s.height * 9 / 16
    if tw <= s.width: x = (s.width - tw) / 2; return (int(x), 0, int(x + tw), s.height)
    th = s.width * 16 / 9; y = (s.height - th) / 2; return (0, int(y), s.width, int(y + th))

def banner(out, c1, c2, accent, icon, title, sub, shots):
    im = grad(1024, 500, c1, c2).convert("RGBA")
    glow = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(glow).ellipse([560, -120, 1120, 440], fill=(*accent, 90))
    im.alpha_composite(glow.filter(ImageFilter.GaussianBlur(70)))
    d = ImageDraw.Draw(im)
    for i in range(70):  # star dust
        x, y = (i * 137) % 1024, (i * 89) % 500; d.ellipse([x, y, x + 2, y + 2], fill=(255, 255, 255, 70))
    ic = Image.open(icon).convert("RGBA").resize((112, 112), Image.LANCZOS); im.alpha_composite(rounded(ic, 26), (56, 96))
    d.text((56, 232), title, font=F("Bold", 58), fill="white")
    d.text((58, 306), sub, font=F("SemiBold", 24), fill=(*accent, 255))
    x = 600
    for k, s in enumerate(shots):
        p = phone(s, 400 if k == 0 else 360).rotate(-6 + 10 * k, expand=True, resample=Image.BICUBIC)
        sh = Image.new("RGBA", p.size, (0, 0, 0, 0)); sh.putalpha(p.getchannel("A").point(lambda a: a * .45))
        im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)), (x + 10, 60 - 20 * k + 18))
        im.alpha_composite(p, (x, 40 + 30 * k)); x += 170
    im.convert("RGB").save(out, "WEBP", quality=86, method=6); print("wrote", out)

def ricochet_icon(out):
    s = 512; im = Image.new("RGBA", (s, s)); d = ImageDraw.Draw(im)
    bg = grad(s, s, (20, 32, 70), (14, 18, 40)); im.paste(bg)
    d.rounded_rectangle([60, 60, 452, 452], 70, outline=(70, 210, 120), width=14)
    pts = [(130, 400), (380, 250), (150, 140)]
    for (a, b) in zip(pts, pts[1:]):
        for t in range(0, 101, 9):
            x = a[0] + (b[0] - a[0]) * t / 100; y = a[1] + (b[1] - a[1]) * t / 100; d.ellipse([x - 7, y - 7, x + 7, y + 7], fill=(255, 235, 200))
    d.ellipse([290, 110, 400, 220], fill=(64, 156, 255)); d.ellipse([318, 145, 340, 167], fill="white"); d.ellipse([350, 145, 372, 167], fill="white")
    d.ellipse([112, 382, 152, 422], fill=(255, 210, 160))
    im.convert("RGB").resize((256, 256), Image.LANCZOS).save(out, "WEBP", quality=90); print("wrote", out)

if __name__ == "__main__":
    menu, aim, flight, sa = sys.argv[1:5]
    I = lambda *p: os.path.join(ROOT, "img", *p)
    ricochet_icon(I("ricochet", "icon.webp"))
    banner(I("ricochet", "feature.webp"), (14, 22, 58), (24, 62, 92), (90, 220, 150), I("ricochet", "icon.webp"),
           "Ricochet", "One shot. Every angle.", [aim, menu])
    banner(I("survivor-arena", "feature.webp"), (8, 10, 24), (36, 16, 52), (255, 120, 120), os.path.join(sa, "store_icon-512.png"),
           "Survivor Arena", "Outlast the swarm.", [os.path.join(sa, "store_screenshots_01-action.png"), os.path.join(sa, "store_screenshots_03-swarm.png")])
    banner(I("block-bloom-web", "feature.webp"), (30, 16, 60), (14, 40, 70), (120, 220, 255), I("block-bloom-web", "icon.png"),
           "Block Bloom Web", "The block puzzle, in your browser.", [I("block-bloom-web", "s2.png"), I("block-bloom-web", "s1.png")])
