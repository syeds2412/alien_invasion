"""
Generates spaceship.bmp for Pygame Alien Invasion.
Saves to images/spaceship.bmp (relative to this script).
Run this once before launching the game.

Requirements: pip install pillow
"""

import os
from PIL import Image, ImageDraw, ImageFilter

def draw_spaceship(size=80):
    """Draw a detailed player spaceship on a black background."""
    W, H = size, size
    SS = 3  # supersample factor for smoother edges
    w, h = W * SS, H * SS
    img = Image.new("RGB", (w, h), (0, 0, 0))
    draw = ImageDraw.Draw(img)

    cx = w // 2

    # --- Exhaust glow (drawn first, behind everything) ---
    glow = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse([cx - w//6, h - h//5, cx + w//6, h + h//12], fill=(255, 140, 0, 90))
    glow = glow.filter(ImageFilter.GaussianBlur(radius=SS * 4))
    img.paste(Image.new("RGB", (w, h), (0, 0, 0)), (0, 0),
              Image.new("L", (w, h), 0))
    base = img.convert("RGBA")
    base = Image.alpha_composite(base, glow)
    img = base.convert("RGB")
    draw = ImageDraw.Draw(img)

    # --- Thruster flames ---
    flame_l = [(cx - w//7, h - h//8), (cx - w//12, h - h//4), (cx - w//4, h)]
    flame_r = [(cx + w//7, h - h//8), (cx + w//12, h - h//4), (cx + w//4, h)]
    draw.polygon(flame_l, fill=(255, 200, 60))
    draw.polygon(flame_r, fill=(255, 200, 60))
    inner_l = [(cx - w//9, h - h//7), (cx - w//14, h - h//4), (cx - w//6, h - h//20)]
    inner_r = [(cx + w//9, h - h//7), (cx + w//14, h - h//4), (cx + w//6, h - h//20)]
    draw.polygon(inner_l, fill=(255, 255, 180))
    draw.polygon(inner_r, fill=(255, 255, 180))

    # --- Main body (silver-blue fuselage) ---
    body = [
        (cx, h//10),           # nose tip
        (cx + w//5, h//3),     # upper right shoulder
        (cx + w//4, h*2//3),   # lower right body
        (cx + w//8, h*3//4),   # right engine base
        (cx - w//8, h*3//4),   # left engine base
        (cx - w//4, h*2//3),   # lower left body
        (cx - w//5, h//3),     # upper left shoulder
    ]
    draw.polygon(body, fill=(160, 185, 210))

    # Body highlight (lighter centre stripe)
    stripe = [
        (cx, h//9),
        (cx + w//10, h//3),
        (cx + w//12, h*2//3),
        (cx - w//12, h*2//3),
        (cx - w//10, h//3),
    ]
    draw.polygon(stripe, fill=(210, 230, 250))

    # --- Wings ---
    wing_l = [
        (cx - w//5, h//3),
        (cx - w//2 + w//16, h*2//3),
        (cx - w//4, h*2//3),
    ]
    wing_r = [
        (cx + w//5, h//3),
        (cx + w//2 - w//16, h*2//3),
        (cx + w//4, h*2//3),
    ]
    draw.polygon(wing_l, fill=(80, 110, 160))
    draw.polygon(wing_r, fill=(80, 110, 160))
    # Wing edge accent
    draw.line([wing_l[0], wing_l[1]], fill=(180, 210, 255), width=SS)
    draw.line([wing_r[0], wing_r[1]], fill=(180, 210, 255), width=SS)

    # --- Cockpit (glowing cyan dome) ---
    cp_r = w // 9
    cp_cx, cp_cy = cx, h // 3
    draw.ellipse([cp_cx - cp_r, cp_cy - cp_r, cp_cx + cp_r, cp_cy + cp_r],
                 fill=(0, 220, 240), outline=(180, 255, 255), width=SS)
    # Cockpit shine
    shine_r = cp_r // 3
    draw.ellipse([cp_cx - cp_r//2, cp_cy - cp_r*2//3,
                  cp_cx - cp_r//2 + shine_r, cp_cy - cp_r*2//3 + shine_r],
                 fill=(255, 255, 255))

    # --- Engine pods ---
    pod_w, pod_h = w // 7, h // 5
    for sign in (-1, 1):
        px = cx + sign * w // 8 - pod_w // 2
        py = h * 3 // 5
        draw.rectangle([px, py, px + pod_w, py + pod_h], fill=(60, 80, 120))
        draw.rectangle([px + pod_w//5, py + pod_h*3//4,
                        px + pod_w*4//5, py + pod_h],
                       fill=(255, 180, 60))

    # Downsample for anti-aliasing
    img = img.resize((W, H), resample=Image.LANCZOS)
    return img


if __name__ == "__main__":
    ship = draw_spaceship(size=80)
    ship.save("spaceship.bmp", format="BMP")
    kb = os.path.getsize("spaceship.bmp") / 1024
    print(f"Saved images/spaceship.bmp  ({kb:.1f} KB,  80x80 px)")
