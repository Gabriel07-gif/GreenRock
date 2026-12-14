"""Generate responsive image assets. Maintenance only: pip install Pillow."""
from pathlib import Path
from shutil import copy2
from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / 'dist' / 'assets'
SOURCE = ROOT / 'source-assets' / 'images'
SOURCE.mkdir(parents=True, exist_ok=True)
(ASSETS / 'images').mkdir(exist_ok=True)

for name in ('chapada', 'agua', 'rochas'):
    original = SOURCE / f'{name}.webp'
    if not original.exists():
        copy2(ASSETS / original.name, original)
    with Image.open(original) as raw:
        image = ImageOps.exif_transpose(raw).convert('RGB')
        for width in (480, 800, 1200, 1600):
            height = round(image.height * width / image.width)
            resized = image.resize((width, height), Image.Resampling.LANCZOS)
            target = ASSETS / f'{name}.webp' if width == 800 else ASSETS / 'images' / f'{name}-{width}.webp'
            resized.save(target, 'WEBP', quality=78, method=6)

# Retain original portrait pixels and dimensions with lossless WebP compression.
portrait_source = SOURCE / 'consultores'
portrait_source.mkdir(exist_ok=True)
for original in (ASSETS / 'consultores').glob('*.png'):
    if not (portrait_source / original.name).exists():
        copy2(original, portrait_source / original.name)
for original in portrait_source.glob('*.png'):
    with Image.open(original) as image:
        target = ASSETS / 'consultores' / (original.stem + '.webp')
        image.save(target, 'WEBP', lossless=True, method=6)
        with Image.open(target) as optimized:
            assert optimized.convert('RGBA').tobytes() == image.convert('RGBA').tobytes()

print('Responsive landscapes and eight lossless portraits prepared.')
