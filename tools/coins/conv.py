"""1) Převod skenů (PDF/TIF) na PNG + DPI.
Použití: python conv.py CESTA_KE_SLOZCE_SE_SKENY [--include-albania]
Složka má podsložky podle zemí (albanie, argentina, …) se soubory *.pdf / *.tif.
Výstup: work/raw/<klic>.png a doplnění data/info.json. Klíč = <zem>__<nazev-souboru> (ASCII, malými).
Potřebuje: pdfimages (poppler-utils), Pillow.
"""
import os, sys, re, subprocess, unicodedata, tempfile
from PIL import Image
from common import RAW, load, save
Image.MAX_IMAGE_PIXELS = None

def slug(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+', '-', s).strip('-')

def main():
    src = sys.argv[1]; with_alb = '--include-albania' in sys.argv
    os.makedirs(RAW, exist_ok=True)
    info = load('info.json', {})
    tmp = tempfile.mkdtemp()
    for d in sorted(os.listdir(src)):
        if not os.path.isdir(os.path.join(src, d)) or (d == 'albanie' and not with_alb):
            continue
        for f in sorted(os.listdir(os.path.join(src, d))):
            p = os.path.join(src, d, f)
            base = re.sub(r'(\.tif)+$|\.pdf$', '', f, flags=re.I)
            key = slug(d) + '__' + slug(base)
            if f.lower().endswith('.pdf'):
                subprocess.run(['pdfimages', '-png', p, os.path.join(tmp, 'pi')], check=True)
                im = Image.open(os.path.join(tmp, 'pi-000.png'))
                row = subprocess.run(['pdfimages', '-list', p], capture_output=True, text=True).stdout.splitlines()[2].split()
                dpi = float(row[12])
            elif f.lower().endswith(('.tif', '.tiff')):
                im = Image.open(p); dpi = float(im.info.get('dpi', (0, 0))[0])
            else:
                continue
            im = im.convert('RGB'); im.save(os.path.join(RAW, key + '.png'))
            info[key] = dict(country=d, file=f, dpi=dpi, size=list(im.size))
            print(key, dpi, im.size)
    save('info.json', info, indent=0)

if __name__ == '__main__':
    main()
