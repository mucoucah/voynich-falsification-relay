import os

import numpy as np, json, sys
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scancommon import *
RES = os.environ.get('VOYNICH_RESULTS_DIR', os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'results')) + '/'
D=json.load(open(RES + 'detected_lines.json'))
for n in ['f1r','f1v','f56v','f75r','f75v','f103r']:
    im=Image.open(BASE+'images/%s_full.jpg'%n).convert('RGB')
    L=D['lines'][n]
    print(n, len(L))
    strips=[]
    for i,l in enumerate(L):
        pad=18
        c=im.crop((max(0,l['x0']-10), max(0,l['y0']-pad), min(im.width,l['x1']+10), min(im.height,l['y1']+pad)))
        strips.append((i,l,c))
    # stack, scaled to width 900
    sc=900/max(c.width for _,_,c in strips)
    ims=[(i,l,c.resize((int(c.width*sc), int(c.height*sc)))) for i,l,c in strips]
    H=sum(c.height+14 for _,_,c in ims)
    out=Image.new('RGB',(960,H),'white')
    from PIL import ImageDraw
    dr=ImageDraw.Draw(out); y=0
    for i,l,c in ims:
        out.paste(c,(50,y+12)); dr.text((4,y+12), str(i), fill=(255,0,0))
        dr.text((4,y+24), 'r%d'%l['roi'], fill=(0,0,255))
        y+=c.height+14
    out.save(BASE+'results/crops/stack_%s.jpg'%n, quality=82)
    print(' saved', out.size)
