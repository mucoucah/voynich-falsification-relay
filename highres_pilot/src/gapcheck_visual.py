import os

import numpy as np, json, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scancommon import *
RES = os.environ.get('VOYNICH_RESULTS_DIR', os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'results')) + '/'
D=json.load(open(RES + 'detected_lines.json'))
G=json.load(open(RES + 'checkA_gaps.json'))
THR=D['thr']
n='f103r'
rgb=load(n); lum,bg,dark,paint=ink_maps(rgb)
m_all=clean((dark>THR[n])&(~paint),8)
tiles=[]
for i in [13,21,30,37]:
    l=D['lines'][n][i]; pad=14
    y0=max(0,l['y0']-pad); y1=min(m_all.shape[0], l['y1']+pad)
    x0=l['x0']; x1=l['x1']
    crop=Image.fromarray(rgb[y0:y1,x0:x1]).convert('RGB')
    sub=m_all[y0:y1,x0:x1]
    mk=Image.fromarray(np.where(sub,0,255).astype(np.uint8)).convert('RGB')
    dr=ImageDraw.Draw(mk)
    col=sub.sum(axis=0)>0
    # mark gaps with width label
    s=None
    for x,v in enumerate(list(col)+[True]):
        if not v and s is None: s=x
        if v and s is not None:
            w=x-s
            if s>0:
                color=(255,0,0) if w>=10 else (0,0,255)
                dr.rectangle([s,0,x-1,6], fill=color)
                if w>=4: dr.text((s,8),str(w),fill=color)
            s=None
    t=Image.new('RGB',(crop.width, crop.height*2+4),'white')
    t.paste(crop,(0,0)); t.paste(mk,(0,crop.height+4))
    tiles.append(t)
W=max(t.width for t in tiles); H=sum(t.height+10 for t in tiles)
out=Image.new('RGB',(W,H),'white'); y=0
for t in tiles: out.paste(t,(0,y)); y+=t.height+10
out.save(BASE+'results/crops/gapcheck_f103r.png')
print(out.size)
# gap width tail
for k,g in G['gaps'].items():
    g=np.array(g); print(k, 'gaps>60:', sorted(g[g>60].tolist()))
