import os

from PIL import Image, ImageDraw
Image.MAX_IMAGE_PIXELS=None
for n in ['f1r','f1v','f56v','f75r','f75v','f103r']:
    im=Image.open(os.environ.get('VOYNICH_SCANS_DIR', os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/images/%s_full.jpg'%n).convert('RGB')
    s=4
    sm=im.resize((im.width//s, im.height//s))
    d=ImageDraw.Draw(sm)
    for x in range(0, im.width, 200):
        d.line([(x//s,0),(x//s,sm.height)], fill=(255,0,0) if x%1000==0 else (255,160,160))
        if x%400==0: d.text((x//s+2,2), str(x), fill=(255,0,0))
    for y in range(0, im.height, 200):
        d.line([(0,y//s),(sm.width,y//s)], fill=(0,0,255) if y%1000==0 else (160,160,255))
        if y%400==0: d.text((2,y//s+2), str(y), fill=(0,0,255))
    sm.save(os.environ.get('VOYNICH_SCANS_DIR', os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/results/crops/grid_%s.jpg'%n, quality=80)
    print(n, sm.size)
