"""Generate the Google Forms header banner for the AI coaching intake form.

Produces assets/images/wolfpack-intake-header.png at 1600x400 (Google Forms
displays it at 800x200; the 2x source keeps it crisp on retina screens).

Brand values are the real ones from wolfstrategyllc.com, read out of the site's
theme variables — see planning/intake-form-plan.md section 6:

    navy #000B29 · coral #F95954 · light grey #BFC2CA · Roboto Bold / Montserrat

Source art in assets/images/brand/ is the site's own: the constellation wolf mark
and the particle-wave hero.

    pip install pillow
    python tools/make-intake-banner.py
"""
import urllib.request
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent.parent
BRAND = ROOT / "assets" / "images" / "brand"
OUT = ROOT / "assets" / "images" / "wolfpack-intake-header.png"
FONTS = Path(__file__).parent / ".fonts"

W, H = 1600, 400
NAVY = (0, 11, 41)
CORAL = (249, 89, 84)
GREY = (191, 194, 202)
WHITE = (255, 255, 255)

# Static instances pinned from the Google Fonts API. Their filenames as served are
# unreliable, so the weight each URL actually carries is noted here.
FONT_URLS = {
    "roboto-bold.ttf": "https://fonts.gstatic.com/s/roboto/v51/KFOMCnqEu92Fr1ME7kSn66aGLdTylUAMQXC89YmC2DPNWuYjalmUiA8.ttf",
    "montserrat-medium.ttf": "https://fonts.gstatic.com/s/montserrat/v31/JTUHjIg1_i6t8kCHKm4532VJOt5-QNFgpCtZ6Hw5aX8.ttf",
}


def font(name: str, size: int) -> ImageFont.FreeTypeFont:
    FONTS.mkdir(exist_ok=True)
    path = FONTS / name
    if not path.exists():
        urllib.request.urlretrieve(FONT_URLS[name], path)
    return ImageFont.truetype(str(path), size)


def tracked(draw: ImageDraw.ImageDraw, xy, text, fnt, fill, track=0.0) -> None:
    """Draw text with letter-spacing, which PIL has no native setting for."""
    x, y = xy
    for ch in text:
        draw.text((x, y), ch, font=fnt, fill=fill)
        x += draw.textlength(ch, font=fnt) + track


banner = Image.new("RGB", (W, H), NAVY)

# Particle-wave hero, screened onto the navy so only its bright points survive,
# then faded out toward the left so it never fights the mark or the type.
hero = Image.open(BRAND / "hero-wave.jpg").convert("RGB")
band = hero.crop((0, 900, hero.width, 900 + hero.width * H // W)).resize((W, H), Image.LANCZOS)
screened = ImageChops.screen(banner, band)

ramp = Image.new("L", (W, 1))
for x in range(W):
    t = max(0.0, (x / (W - 1) - 0.34) / 0.66)  # hold it back for the first third
    ramp.putpixel((x, 0), int(255 * (t**1.6) * 0.92))
banner = Image.composite(screened, banner, ramp.resize((W, H)))

# Constellation wolf, luminance-keyed off its flat navy plate so it composites
# cleanly onto the banner instead of arriving as a navy box.
wolf = Image.open(BRAND / "wolf-mark.png").convert("RGB")
PLATE = 30  # the plate's own luminance
alpha = wolf.convert("L").point(
    lambda p: 0 if p <= PLATE else min(255, int((p - PLATE) * 255 / (255 - PLATE)))
)
wolf.putalpha(alpha.filter(ImageFilter.GaussianBlur(0.4)))

MARK = 300
mark_x, mark_y = 96, (H - MARK) // 2
banner = banner.convert("RGBA")
banner.alpha_composite(wolf.resize((MARK, MARK), Image.LANCZOS), (mark_x, mark_y))

draw = ImageDraw.Draw(banner)
tx = mark_x + MARK + 64
word_y = 132

tracked(draw, (tx, word_y), "WOLFPACK DATA & STRATEGY", font("roboto-bold.ttf", 54), WHITE, 1.5)

# The coral rule is the only coral on the banner — the site rations this accent,
# and so does this.
rule_y = word_y + 78
draw.rectangle([tx, rule_y, tx + 96, rule_y + 5], fill=CORAL)

draw.text((tx, rule_y + 30), "AI Coaching", font=font("montserrat-medium.ttf", 30), fill=GREY)

banner.convert("RGB").save(OUT, "PNG", optimize=True)
print(f"wrote {OUT.relative_to(ROOT)} ({W}x{H})")
