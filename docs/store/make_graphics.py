"""Draws the Google Play icon and feature graphic.

    python docs/store/make_graphics.py [path/to/Roboto-Regular.ttf]

Writes icon-512.png and feature-graphic.png next to this file. Needs Pillow. The icon is the
launcher icon (res/drawable/ic_launcher_foreground.xml on res/values/colors.xml's background),
so redraw it here if that changes. The text uses Roboto, the variable font Android Studio ships
for layout previews; pass its path if Android Studio is installed somewhere else.
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

OUT = Path(__file__).resolve().parent
K = 4  # Draw everything K times larger, then shrink, so edges come out smooth.

# Colours from ui/Theme.kt and res/values/colors.xml.
ICON_BACKGROUND = "#12131A"
BACKGROUND = "#101318"
CYAN = "#7AD9FF"
PEACH = "#FFB8A8"
TEXT = "#E2E6EC"
TEXT_DIM = "#BFC6D0"

ROBOTO = "plugins/design-tools/resources/layoutlib/data/fonts/Roboto-Regular.ttf"
FONT_CANDIDATES = [
    Path(r"C:\Program Files\Android\Android Studio") / ROBOTO,
    Path("/Applications/Android Studio.app/Contents") / ROBOTO,
    Path("/opt/android-studio") / ROBOTO,
]


def draw_launcher_foreground(d, x0, y0, s):
    """ic_launcher_foreground.xml (a 108-unit viewport) with its origin at (x0, y0), s px per unit."""

    def p(x, y):
        return x0 + x * s, y0 + y * s

    # The video, with its play mark cut out.
    d.rounded_rectangle([*p(42, 30), *p(66, 46)], radius=4 * s, fill=CYAN)
    d.polygon([p(51.5, 34.5), p(51.5, 43.5), p(59.5, 39)], fill=ICON_BACKGROUND)
    # The 2.4-unit stroke "M39.5,57 V51.5 H68.5 V57 M54,46 V51.5", as rectangles.
    half = 1.2
    d.rectangle([*p(54 - half, 46), *p(54 + half, 51.5)], fill=CYAN)
    d.rectangle([*p(39.5 - half, 51.5 - half), *p(68.5 + half, 51.5 + half)], fill=CYAN)
    d.rectangle([*p(39.5 - half, 51.5), *p(39.5 + half, 57)], fill=CYAN)
    d.rectangle([*p(68.5 - half, 51.5), *p(68.5 + half, 57)], fill=CYAN)
    for cx in (39.5, 68.5):
        headphones(d, x0 + cx * s, y0 + 56.5 * s, 1.1 * s, PEACH)


def make_icon():
    size = 512 * K
    img = Image.new("RGBA", (size, size), ICON_BACKGROUND)
    # Launchers show the middle 72 units of the 108-unit adaptive icon; Play masks the corners itself.
    s = size / 72
    draw_launcher_foreground(ImageDraw.Draw(img), -18 * s, -18 * s, s)
    img.resize((512, 512), Image.LANCZOS).save(OUT / "icon-512.png", optimize=True)


def font(path, px, weight):
    f = ImageFont.truetype(str(path), px * K)
    axes = f.get_variation_axes()
    f.set_variation_by_axes([weight if a["name"] == b"Weight" else a["default"] for a in axes])
    return f


def glow(img, centre, radius, colour, strength):
    mask = Image.new("L", img.size, 0)
    cx, cy = centre
    ImageDraw.Draw(mask).ellipse([cx - radius, cy - radius, cx + radius, cy + radius], fill=round(255 * strength))
    img.paste(colour, mask=mask.filter(ImageFilter.GaussianBlur(radius * 0.6)))


def headphones(d, centre_x, top, s, fill):
    """The Material headset of res/drawable/ic_headphones.xml (a 24-unit viewport), s px per unit."""
    ox, oy = centre_x - 12 * s, top - 1 * s

    def p(x, y):
        return ox + x * s, oy + y * s

    d.arc([*p(3, 1), *p(21, 19)], 180, 360, fill=fill, width=round(2 * s))
    d.rectangle([*p(3, 10), *p(5, 12)], fill=fill)
    d.rectangle([*p(19, 10), *p(21, 12)], fill=fill)
    d.rounded_rectangle([*p(3, 12), *p(9, 20)], radius=3 * s, fill=fill, corners=(False, False, False, True))
    d.rounded_rectangle([*p(15, 12), *p(21, 20)], radius=3 * s, fill=fill, corners=(False, False, True, False))


def make_feature_graphic(font_path):
    w, h = 1024, 500
    bg = Image.new("RGB", (w, h), BACKGROUND)
    glow(bg, (790, 250), 250, CYAN, 0.14)
    glow(bg, (170, 430), 220, PEACH, 0.05)

    art = Image.new("RGBA", (w * K, h * K), (0, 0, 0, 0))
    d = ImageDraw.Draw(art)

    def k(*xy):
        return [v * K for v in xy]

    # Left: the name and what it does.
    x = 80
    title = font(font_path, 96, 700)
    d.text(k(x, 226), "Audio", font=title, fill=TEXT, anchor="ls")
    d.text((x * K + d.textlength("Audio", font=title), 226 * K), "Split", font=title, fill=CYAN, anchor="ls")
    d.text(k(x, 292), "One video. Two headphones.", font=font(font_path, 38, 500), fill=TEXT, anchor="ls")
    d.text(k(x, 340), "Wired and Bluetooth at once, in sync.", font=font(font_path, 26, 400), fill=TEXT_DIM, anchor="ls")

    # Right: the launcher icon's idea, one source split to two headphones, in the same colours.
    cx, half, stroke = 790, 125, 7
    d.rounded_rectangle(k(cx - 76, 70, cx + 76, 174), radius=22 * K, fill=CYAN)
    d.polygon([tuple(k(cx - 14, 96)), tuple(k(cx - 14, 148)), tuple(k(cx + 30, 122))], fill=BACKGROUND)
    d.rectangle(k(cx - stroke, 174, cx + stroke, 226 + stroke), fill=CYAN)
    d.rectangle(k(cx - half - stroke, 226 - stroke, cx + half + stroke, 226 + stroke), fill=CYAN)
    label = font(font_path, 24, 500)
    for hx, name in ((cx - half, "Wired"), (cx + half, "Bluetooth")):
        d.rectangle(k(hx - stroke, 226, hx + stroke, 263), fill=CYAN)
        headphones(d, hx * K, 262 * K, 7 * K, PEACH)
        d.text(k(hx, 436), name, font=label, fill=TEXT_DIM, anchor="ms")

    out = bg.convert("RGBA")
    out.alpha_composite(art.resize((w, h), Image.LANCZOS))
    # Play wants a 24-bit PNG (no alpha) or a JPEG.
    out.convert("RGB").save(OUT / "feature-graphic.png", optimize=True)


def main():
    candidates = [Path(sys.argv[1])] if len(sys.argv) > 1 else FONT_CANDIDATES
    font_path = next((p for p in candidates if p.is_file()), None)
    if font_path is None:
        sys.exit("Roboto not found; pass the path to Roboto-Regular.ttf (the variable font).")
    make_icon()
    make_feature_graphic(font_path)
    print("Wrote", OUT / "icon-512.png", "and", OUT / "feature-graphic.png")


if __name__ == "__main__":
    main()
