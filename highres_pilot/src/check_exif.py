import os

from PIL import Image
import glob, json
Image.MAX_IMAGE_PIXELS=None
for f in sorted(glob.glob(os.environ.get('VOYNICH_SCANS_DIR', os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/images/*_full.jpg')):
    im=Image.open(f)
    ex=im.getexif()
    print(f, im.size, 'dpi', im.info.get('dpi'), 'jfif_density', im.info.get('jfif_density'), 'exif', {k:ex.get(k) for k in (282,283,296,271,272,306) if k in ex})
