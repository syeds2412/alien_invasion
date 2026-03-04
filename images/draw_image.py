from PIL import Image, ImageDraw

# Larger canvas for more detail
img = Image.new("RGB", (96, 96), "black")
draw = ImageDraw.Draw(img)

# Main body
draw.polygon([(48, 10), (30, 40), (66, 40)], fill="silver")   # Nose cone
draw.rectangle([34, 40, 62, 70], fill="white")                # Central body

# Cockpit with glow
draw.ellipse([38, 20, 58, 35], fill="cyan", outline="blue")   # Cockpit window

# Wings with accents
draw.polygon([(20, 45), (34, 50), (34, 70)], fill="red")      # Left wing
draw.polygon([(62, 50), (76, 45), (62, 70)], fill="red")      # Right wing
draw.line([(20, 45), (34, 50)], fill="yellow", width=2)       # Left accent
draw.line([(62, 50), (76, 45)], fill="yellow", width=2)       # Right accent

# Thrusters
draw.rectangle([40, 70, 44, 80], fill="orange")               # Left thruster
draw.rectangle([52, 70, 56, 80], fill="orange")               # Right thruster

# Exhaust flames with gradient effect
draw.polygon([(40, 80), (44, 96), (36, 96)], fill="yellow")   # Left flame
draw.polygon([(52, 80), (56, 96), (60, 96)], fill="yellow")   # Right flame
draw.polygon([(38, 85), (42, 96), (34, 96)], fill="red")      # Inner left flame
draw.polygon([(54, 85), (58, 96), (62, 96)], fill="red")      # Inner right flame

# Save as BMP
img.save("spaceship.bmp", format="BMP")