"""
Generates alien_ship.bmp for Pygame Alien Invasion.
Saves to images/alien_ship.bmp (relative to this script).
Run this once before launching the game.

Requirements: pip install pillow
"""

import os
from PIL import Image, ImageDraw, ImageFilter


def draw_alien_ship(size=60):
    """Draw a cartoon UFO-style alien ship on a black background."""
    W, H = size, size
    SS = 3  # supersample for smooth edges
    w, h = W * SS, H * SS
    img = Image.new("RGB", (w, h), (0, 0, 0))
    draw = ImageDraw.Draw(img)

    cx, cy = w // 2, h // 2

    # --- Green glow aura (behind everything) ---
    aura = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ad = ImageDraw.Draw(aura)
    ad.ellipse([cx - w//3, cy - h//4, cx + w//3, cy + h//4], fill=(50, 255, 80, 60))
    aura = aura.filter(ImageFilter.GaussianBlur(radius=SS * 5))
    base = img.convert("RGBA")
    base = Image.alpha_composite(base, aura)
    img = base.convert("RGB")
    draw = ImageDraw.Draw(img)

    # --- Bottom saucer rim shadow ---
    rim_y = cy + h // 10
    draw.ellipse([cx - w*2//5, rim_y - h//10,
                  cx + w*2//5, rim_y + h//8],
                 fill=(20, 60, 30))

    # --- Main saucer body ---
    body_bbox = [cx - w*2//5, cy - h//8,
                 cx + w*2//5, cy + h//5]
    draw.ellipse(body_bbox, fill=(50, 160, 70))

    # Saucer highlight (top lighter band)
    hi_bbox = [cx - w*2//5 + SS, cy - h//8,
               cx + w*2//5 - SS, cy + h//16]
    draw.ellipse(hi_bbox, fill=(80, 200, 100))

    # Saucer rim edge line
    draw.ellipse(body_bbox, outline=(150, 255, 150), width=SS)

    # --- Dome (top) ---
    dome_rx, dome_ry = w // 7, h // 5
    dome_cx, dome_cy = cx, cy - h // 9
    draw.ellipse([dome_cx - dome_rx, dome_cy - dome_ry,
                  dome_cx + dome_rx, dome_cy + dome_ry],
                 fill=(160, 220, 200))
    # Dome glass tint
    draw.ellipse([dome_cx - dome_rx + SS*2, dome_cy - dome_ry + SS*2,
                  dome_cx + dome_rx - SS*2, dome_cy + dome_ry - SS*2],
                 fill=(100, 180, 160))
    # Dome shine
    draw.ellipse([dome_cx - dome_rx//2, dome_cy - dome_ry*2//3,
                  dome_cx,              dome_cy - dome_ry//5],
                 fill=(220, 255, 245))

    # --- Alien eyes inside dome (two small red eyes) ---
    eye_r = max(1, SS)
    draw.ellipse([dome_cx - dome_rx//3 - eye_r, dome_cy - eye_r,
                  dome_cx - dome_rx//3 + eye_r, dome_cy + eye_r],
                 fill=(255, 60, 60))
    draw.ellipse([dome_cx + dome_rx//3 - eye_r, dome_cy - eye_r,
                  dome_cx + dome_rx//3 + eye_r, dome_cy + eye_r],
                 fill=(255, 60, 60))

    # --- Underside lights (5 glowing dots) ---
    n = 5
    light_y = cy + h // 7
    light_r = max(2, SS + 1)
    for i in range(n):
        lx = cx - w//3 + i * (w*2//3 // (n - 1))
        color = (255, 220, 60) if i % 2 == 0 else (60, 255, 180)
        draw.ellipse([lx - light_r, light_y - light_r,
                      lx + light_r, light_y + light_r],
                     fill=color)

    # --- Antenna ---
    ant_base_x = cx + w // 6
    ant_base_y = cy - h // 8
    ant_tip_y  = cy - h * 2 // 5
    draw.line([(ant_base_x, ant_base_y), (ant_base_x, ant_tip_y)],
              fill=(180, 220, 180), width=max(1, SS))
    ball_r = max(2, SS + 1)
    draw.ellipse([ant_base_x - ball_r, ant_tip_y - ball_r,
                  ant_base_x + ball_r, ant_tip_y + ball_r],
                 fill=(255, 255, 80))

    # Downsample
    img = img.resize((W, H), resample=Image.LANCZOS)
    return img


if __name__ == "__main__":
    alien = draw_alien_ship(size=60)
    alien.save("alien_ship.bmp", format="BMP")
    kb = os.path.getsize("alien_ship.bmp") / 1024
    print(f"Saved images/alien_ship.bmp  ({kb:.1f} KB,  60x60 px)")
