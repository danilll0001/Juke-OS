import os
import subprocess
import sys

try:
    from PIL import Image
except ImportError:
    subprocess.check_call([sys.executable, "-m", "pip", "install", "pillow"])
    from PIL import Image

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))

def create_wallpaper(width=1920, height=1080, output_filename="wallpaper-1920x1080.png"):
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
    
    logo_svg_path = os.path.join(SCRIPT_DIR, "logo-transparent.svg")
    logo_png_path = os.path.join(SCRIPT_DIR, "logo_temp_wallpaper.png")
    
    try:
        subprocess.run(["rsvg-convert", "-w", "151", "-h", "151", logo_svg_path, "-o", logo_png_path], check=True)
    except (FileNotFoundError, subprocess.CalledProcessError):
        try:
            subprocess.run(["sudo", "apt-get", "update"], check=False)
            subprocess.run(["sudo", "apt-get", "install", "-y", "librsvg2-bin"], check=True)
            subprocess.run(["rsvg-convert", "-w", "151", "-h", "151", logo_svg_path, "-o", logo_png_path], check=True)
        except Exception as e:
            print(f"Error rendering SVG with rsvg-convert: {e}")
            raise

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
    
    if os.path.exists(logo_png_path):
        os.remove(logo_png_path)
    
    output_path = os.path.join(SCRIPT_DIR, output_filename)
    img.save(output_path)
    print(f"Created wallpaper with logo: {output_path}")

if __name__ == "__main__":
    create_wallpaper()
