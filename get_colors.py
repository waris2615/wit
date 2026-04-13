import sys
from collections import Counter
try:
    from PIL import Image
except ImportError:
    import os
    os.system('pip install Pillow')
    from PIL import Image

def get_dominant_colors(image_path, num_colors=5):
    img = Image.open(image_path)
    img = img.convert('RGB')
    img = img.resize((150, 150))
    pixels = list(img.getdata())

    # Simple quantization
    pixels = [(r//10*10, g//10*10, b//10*10) for r, g, b in pixels]
    counts = Counter(pixels)
    return counts.most_common(num_colors)

if __name__ == '__main__':
    for img_path in sys.argv[1:]:
        print(f"Colors for {img_path}:")
        colors = get_dominant_colors(img_path)
        for color, count in colors:
            print(f"  #{color[0]:02x}{color[1]:02x}{color[2]:02x} (Count: {count})")
