import subprocess
import os
from PIL import Image, ImageDraw, ImageFont

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))

# 1. Generate 512x512 logo PNG from logo.svg
subprocess.run(["rsvg-convert", "-w", "512", "-h", "512", os.path.join(SCRIPT_DIR, "logo.svg"), "-o", os.path.join(SCRIPT_DIR, "logo-512.png")], check=True)
subprocess.run(["rsvg-convert", "-w", "512", "-h", "512", os.path.join(SCRIPT_DIR, "logo-transparent.svg"), "-o", os.path.join(SCRIPT_DIR, "logo-transparent-512.png")], check=True)

# Helper to find a sans font
font_paths = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
    "/usr/share/fonts/truetype/freefont/FreeSansBold.ttf",
]
font_path = None
for fp in font_paths:
    if os.path.exists(fp):
        font_path = fp
        break

def create_boot_background(width, height, output_filename):
    # Background color #0F2A2E -> RGB(15, 42, 46)
    img = Image.new("RGB", (width, height), color=(15, 42, 46))
    draw = ImageDraw.Draw(img)
    
    # Render transparent logo to PNG at appropriate size
    logo_size = height // 3
    logo_png_path = f"/tmp/logo_temp_{width}x{height}.png"
    subprocess.run(["rsvg-convert", "-w", str(logo_size), "-h", str(logo_size), os.path.join(SCRIPT_DIR, "logo-transparent.svg"), "-o", logo_png_path], check=True)
    
    logo_img = Image.open(logo_png_path).convert("RGBA")
    logo_w, logo_h = logo_img.size
    
    x = (width - logo_w) // 2
    y = (height - logo_h) // 2 - 40
    
    img.paste(logo_img, (x, y), logo_img)
    
    # Draw text "Juke OS" below logo in cream #F5E9D3 -> RGB(245, 233, 211)
    text = "Juke OS"
    font_size = height // 12
    if font_path:
        font = ImageFont.truetype(font_path, font_size)
    else:
        font = ImageFont.load_default()
        
    bbox = draw.textbbox((0, 0), text, font=font)
    tw = bbox[2] - bbox[0]
    
    tx = (width - tw) // 2
    ty = y + logo_h + 30
    
    draw.text((tx, ty), text, fill=(245, 233, 211), font=font)
    
    output_path = os.path.join(SCRIPT_DIR, output_filename)
    img.save(output_path)
    print(f"Created background: {output_path}")

def create_wallpaper(width, height, output_filename):
    c1 = (15, 42, 46)    # #0F2A2E
    c2 = (21, 59, 65)    # #153B41
    
    max_d = (width - 1) + (height - 1)
    data = [
        tuple(int(c1[i] + (c2[i] - c1[i]) * ((x + y) / max_d)) for i in range(3))
        for y in range(height)
        for x in range(width)
    ]
    img = Image.new("RGB", (width, height))
    img.putdata(data)
    
    logo_size = int(height * 0.14)
    logo_png_path = os.path.join(SCRIPT_DIR, f"logo_temp_wallpaper_{width}x{height}.png")
    subprocess.run(["rsvg-convert", "-w", str(logo_size), "-h", str(logo_size), os.path.join(SCRIPT_DIR, "logo-transparent.svg"), "-o", logo_png_path], check=True)
    
    logo_img = Image.open(logo_png_path).convert("RGBA")
    r, g, b, alpha = logo_img.split()
    alpha = alpha.point(lambda p: int(p * 0.35))
    logo_img = Image.merge("RGBA", (r, g, b, alpha))
    
    logo_w, logo_h = logo_img.size
    x = (width - logo_w) // 2
    y = (height - logo_h) // 2
    
    img = img.convert("RGBA")
    img.paste(logo_img, (x, y), logo_img)
    img = img.convert("RGB")
    
    output_path = os.path.join(SCRIPT_DIR, output_filename)
    img.save(output_path)
    print(f"Created wallpaper: {output_path}")

create_boot_background(640, 480, "boot-640x480.png")
create_boot_background(640, 480, "boot-background-640x480.png")
create_boot_background(1920, 1080, "grub-1920x1080.png")
create_boot_background(1920, 1080, "grub-background-1920x1080.png")
create_wallpaper(1920, 1080, "wallpaper-1920x1080.png")
