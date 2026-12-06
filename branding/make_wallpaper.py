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
    
    output_path = os.path.join(SCRIPT_DIR, output_filename)
    img.save(output_path)
    print(f"Created wallpaper: {output_path}")

if __name__ == "__main__":
    create_wallpaper()
