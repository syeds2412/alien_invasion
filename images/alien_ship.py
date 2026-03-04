"""
Generate a cartoon-style alien ship as a 24-bit BMP and adjust resolution
to reach a target file size between min_kb and max_kb.

Requirements:
    pip install pillow

Usage:
    python generate_alien_ship_bmp.py
"""

import os
from PIL import Image, ImageDraw, ImageFilter

# --- Configuration ---
output_path = "alien_ship.bmp"
min_kb = 50
max_kb = 60
# Start resolution (square). The script will tweak this up/down to hit target size.
start_size = 136
# Maximum attempts to adjust resolution
max_attempts = 40
# Scale factor for drawing at higher resolution then downsample for smoother edges
supersample = 2

# --- Drawing function ---
def draw_alien_ship(px_size):
    """Return a PIL.Image (RGB) of a cartoon alien ship at px_size x px_size."""
    W = px_size * supersample
    H = W
    img = Image.new("RGB", (W, H), (18, 18, 24))  # dark background
    draw = ImageDraw.Draw(img)

    # Helper coordinates
    cx, cy = W // 2, H // 2
    ship_w = int(W * 0.7)
    ship_h = int(H * 0.36)
    dome_h = int(ship_h * 0.7)

    # Body (main saucer) - gradient-ish by drawing layered ellipses
    for i, color in enumerate([(60, 160, 140), (48, 130, 115), (36, 100, 90)]):
        bbox = [
            cx - ship_w//2 + i* (ship_w//40),
            cy - ship_h//2 + i* (ship_h//40),
            cx + ship_w//2 - i* (ship_w//40),
            cy + ship_h//2 - i* (ship_h//40),
        ]
        draw.ellipse(bbox, fill=color)

    # Underside shadow
    shadow_bbox = [cx - ship_w//2, cy - ship_h//2 + ship_h//6, cx + ship_w//2, cy + ship_h//2 + ship_h//6]
    draw.ellipse(shadow_bbox, fill=(20, 40, 40))

    # Dome (cockpit)
    dome_bbox = [cx - ship_w//6, cy - ship_h//2 - dome_h//2, cx + ship_w//6, cy - ship_h//2 + dome_h//2]
    draw.ellipse(dome_bbox, fill=(200, 220, 240))
    # Dome highlight
    highlight = [dome_bbox[0] + W//40, dome_bbox[1] + H//60, dome_bbox[2] - W//80, dome_bbox[3] - H//80]
    draw.ellipse(highlight, fill=(255, 255, 255, 120))

    # Windows / portholes - three circular windows with glow
    window_r = ship_h // 8
    offsets = [-ship_w//6, 0, ship_w//6]
    for i, ox in enumerate(offsets):
        wx = cx + ox
        wy = cy - ship_h//8
        # glow
        glow = Image.new("RGBA", (W, H), (0,0,0,0))
        gdraw = ImageDraw.Draw(glow)
        gdraw.ellipse([wx-window_r*1.6, wy-window_r*1.6, wx+window_r*1.6, wy+window_r*1.6], fill=(255, 200, 80, 40))
        glow = glow.filter(ImageFilter.GaussianBlur(radius=window_r/2))
        img.paste(glow, (0,0), glow)
        # window
        draw.ellipse([wx-window_r, wy-window_r, wx+window_r, wy+window_r], fill=(30, 30, 40))
        # inner shine
        draw.ellipse([wx-window_r//2, wy-window_r//2, wx+window_r//2, wy+window_r//2], fill=(120, 200, 255))

    # Antenna / small details
    ant_x = cx + ship_w//3
    ant_y1 = cy - ship_h//2
    ant_y2 = ant_y1 - ship_h//6
    draw.line([(ant_x, ant_y1), (ant_x, ant_y2)], fill=(200, 200, 220), width=max(1, supersample))
    draw.ellipse([ant_x-3*supersample, ant_y2-3*supersample, ant_x+3*supersample, ant_y2+3*supersample], fill=(255, 180, 60))

    # Landing lights (small dots along underside)
    n_lights = 6
    for i in range(n_lights):
        lx = cx - ship_w//2 + (i+0.5) * (ship_w / n_lights)
        ly = cy + ship_h//3
        draw.ellipse([lx-3*supersample, ly-3*supersample, lx+3*supersample, ly+3*supersample], fill=(255, 220, 120))

    # Subtle rim highlight on top edge
    rim = Image.new("RGBA", (W, H), (0,0,0,0))
    rdraw = ImageDraw.Draw(rim)
    rdraw.ellipse([cx-ship_w//2, cy-ship_h//2 - ship_h//8, cx+ship_w//2, cy+ship_h//2 - ship_h//8], outline=(220,240,255,80), width=int(2*supersample))
    rim = rim.filter(ImageFilter.GaussianBlur(radius=2*supersample))
    img.paste(rim, (0,0), rim)

    # Downsample to target px_size for smoother edges
    if supersample > 1:
        img = img.resize((px_size, px_size), resample=Image.LANCZOS)

    # Ensure RGB (24-bit) mode
    if img.mode != "RGB":
        img = img.convert("RGB")

    return img

# --- Size adjustment loop ---
def find_and_save_bmp():
    size = start_size
    attempt = 0
    direction = 1  # 1 = increase, -1 = decrease; will alternate if needed

    while attempt < max_attempts:
        attempt += 1
        img = draw_alien_ship(size)
        # Save temporarily
        tmp_path = f"tmp_alien_{size}.bmp"
        img.save(tmp_path, format="BMP")
        file_kb = os.path.getsize(tmp_path) / 1024.0

        print(f"Attempt {attempt}: {size}x{size} -> {file_kb:.2f} KB")

        if min_kb <= file_kb <= max_kb:
            # Move to final output
            if os.path.exists(output_path):
                os.remove(output_path)
            os.replace(tmp_path, output_path)
            print(f"Saved {output_path} at {file_kb:.2f} KB (resolution {size}x{size}).")
            return True, size, file_kb
        else:
            # Remove temp file and adjust size
            os.remove(tmp_path)
            # Adjust strategy:
            # If file too small, increase size; if too large, decrease size.
            if file_kb < min_kb:
                size += max(1, int( (min_kb - file_kb) / 2 ))  # step proportional to deficit
                direction = 1
            else:
                size -= max(1, int( (file_kb - max_kb) / 2 ))  # step proportional to excess
                direction = -1

            # Clamp size to reasonable bounds
            if size < 32:
                size = 32
            if size > 1024:
                size = 1024

    # If we exit loop without success, create final image at last tried size
    img = draw_alien_ship(size)
    img.save(output_path, format="BMP")
    final_kb = os.path.getsize(output_path) / 1024.0
    print(f"Max attempts reached. Saved {output_path} at {final_kb:.2f} KB (resolution {size}x{size}).")
    return False, size, final_kb

if __name__ == "__main__":
    success, final_size, final_kb = find_and_save_bmp()
    if success:
        print("Done.")
    else:
        print("Done, but target size not reached. You can tweak start_size, supersample, or min/max KB and re-run.")