"""Crée 10 images de lettres arabes au même format que le dataset AHCD :
32x32 pixels, niveaux de gris (mode 'L'), lettre blanche sur fond noir.
Usage : python creer_images.py [dossier_sortie] [police.ttf]
"""
import sys, os, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont

# index AHCD (label 1..28) -> lettre
LETTRES = ['ا', 'ب', 'ت', 'ث', 'ج', 'ح', 'خ', 'د', 'ذ', 'ر', 'ز', 'س', 'ش', 'ص',
           'ض', 'ط', 'ظ', 'ع', 'غ', 'ف', 'ق', 'ك', 'ل', 'م', 'ن', 'ه', 'و', 'ي']
NOMS = ['alef', 'beh', 'teh', 'theh', 'jeem', 'hah', 'khah', 'dal', 'thal', 'reh',
        'zain', 'seen', 'sheen', 'sad', 'dad', 'tah', 'zah', 'ain', 'ghain', 'feh',
        'qaf', 'kaf', 'lam', 'meem', 'noon', 'heh', 'waw', 'yeh']

CHOIX = [1, 2, 5, 8, 10, 12, 18, 20, 24, 27]   # 10 lettres différentes (labels AHCD)

def dessiner(lettre, police, angle=0.0):
    font = ImageFont.truetype(police, 120)
    grand = Image.new('L', (256, 256), 0)                     # fond noir
    ImageDraw.Draw(grand).text((128, 128), lettre, fill=255, font=font, anchor='mm')
    grand = grand.rotate(angle, fillcolor=0)
    box = grand.getbbox()
    lettre_img = grand.crop(box)
    w, h = lettre_img.size
    s = 24 / max(w, h)                                         # la lettre occupe ~24 px sur 32
    lettre_img = lettre_img.resize((max(1, round(w * s)), max(1, round(h * s))), Image.LANCZOS)
    img = Image.new('L', (32, 32), 0)
    img.paste(lettre_img, ((32 - lettre_img.width) // 2, (32 - lettre_img.height) // 2))
    # les images AHCD sont binaires (0 ou 255)
    return Image.fromarray(np.where(np.array(img) > 100, 255, 0).astype('uint8'), 'L')

if __name__ == '__main__':
    sortie = sys.argv[1] if len(sys.argv) > 1 else 'mes_images'
    # police contenant les lettres arabes (Windows : arial.ttf ; Linux : DejaVuSans.ttf)
    candidates = [sys.argv[2]] if len(sys.argv) > 2 else ['arial.ttf', 'DejaVuSans.ttf',
                  '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', '/Library/Fonts/Arial Unicode.ttf']
    police = None
    for c in candidates:
        try:
            ImageFont.truetype(c, 10); police = c; break
        except OSError:
            pass
    if police is None:
        sys.exit("Aucune police arabe trouvée : python creer_images.py dossier chemin/vers/police.ttf")
    os.makedirs(sortie, exist_ok=True)
    random.seed(0)
    for i, label in enumerate(CHOIX, 1):
        img = dessiner(LETTRES[label - 1], police, random.uniform(-8, 8))
        img.save(os.path.join(sortie, f'{i:02d}_{NOMS[label - 1]}_label_{label}.png'))
    print('10 images créées dans', sortie)
