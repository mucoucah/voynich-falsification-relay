import os

import numpy as np, json, sys
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scancommon import *
RES = os.environ.get('VOYNICH_RESULTS_DIR', os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'results')) + '/'
S=json.load(open(RES + 'line_strips.json'))
THR=S['thr']
tiles=[]
for n,i in [('f75v',0),('f75v',1),('f75v',26),('f103r',21),('f56v',11),('f56v',12),('f1r',1)]:
    rgb=load(n); lum,bg,dark,paint=ink_maps(rgb)
    m=clean((dark>THR[n])&(~paint),8)
    s=S['strips'][n][i]
    y0,y1=s['sy0'],s['sy1']; x0=max(0,s['x0']-40); x1=min(rgb.shape[1], s['x0']+800)
    c=rgb[y0:y1,x0:x1]
    mk=np.where(m[y0:y1,x0:x1,None], np.array([0,0,0]), np.array([255,255,255])).astype(np.uint8)
    tiles.append(np.concatenate([c, mk], axis=0))
    print(n,i,s)
W=max(t.shape[1] for t in tiles); H=sum(t.shape[0]+8 for t in tiles)
out=np.full((H,W,3),255,np.uint8); y=0
for t in tiles:
    out[y:y+t.shape[0], :t.shape[1]]=t; y+=t.shape[0]+8
Image.fromarray(out).save(BASE+'results/crops/native_strip_check.png')
print(out.shape)
