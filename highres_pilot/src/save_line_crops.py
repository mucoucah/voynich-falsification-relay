import os

import numpy as np, json, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scancommon import *
RES = os.environ.get('VOYNICH_RESULTS_DIR', os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'results')) + '/'
S=json.load(open(RES + 'line_strips.json'))
items=[('f56v',10,'f56v_ZLline14'),('f56v',11,'f56v_ZLline15_otchol_chol_chol_daiin'),('f56v',12,'f56v_ZLline16_s_o_kchol_chol_chol_daiin'),
       ('f1r',1,'f1r_top_line2'),('f1r',2,'f1r_top_line3'),
       ('f103r',5,'f103r_upper'),('f103r',21,'f103r_middle'),('f103r',40,'f103r_lower'),
       ('f75r',7,'f75r_right_column'),('f75v',26,'f75v_middle')]
for n,i,name in items:
    rgb=load(n)
    s=S['strips'][n][i]
    y0=max(0,s['sy0']-6); y1=min(rgb.shape[0], s['sy1']+6)
    x0=max(0,s['x0']-60); x1=min(rgb.shape[1], s['x1']+60)
    Image.fromarray(rgb[y0:y1,x0:x1]).save(BASE+'results/crops/%s.png'%name)
    print(name, (x1-x0, y1-y0), s)
# f56v bottom block full
rgb=load('f56v')
Image.fromarray(rgb[2080:2960, 700:2100]).save(BASE+'results/crops/f56v_lower_block.png')
# f103r disagreement spots: line with '?' e.g. ZL f103r.2 ok?? and f103r.6
