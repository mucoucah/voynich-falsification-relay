import os

import numpy as np, json, sys
from PIL import Image
from scipy import ndimage as ndi
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scancommon import *
RES = os.environ.get('VOYNICH_RESULTS_DIR', os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'results')) + '/'
D=json.load(open(RES + 'detected_lines.json'))
THR=D['thr']
tiles=[]
for n,i in [('f56v',11),('f56v',12),('f103r',21),('f1r',1),('f75r',7)]:
    rgb=load(n); lum,bg,dark,paint=ink_maps(rgb)
    m=clean((dark>THR[n])&(~paint),8)
    l=D['lines'][n][i]
    y0=max(0,l['y0']-20); y1=l['y1']+20; x0=l['x0']; x1=min(l['x1'], x0+900)
    c=rgb[y0:y1,x0:x1]
    mk=np.where(m[y0:y1,x0:x1,None], np.array([0,0,0]), np.array([255,255,255])).astype(np.uint8)
    t=np.concatenate([c, mk], axis=0)
    tiles.append(t)
    print(n,i,l)
    np.save(BASE+'results/crops/tmp_%s_%d_dark.npy'%(n,i), dark[y0:y1,x0:x1])
W=max(t.shape[1] for t in tiles); H=sum(t.shape[0]+8 for t in tiles)
out=np.full((H,W,3),255,np.uint8); y=0
for t in tiles:
    out[y:y+t.shape[0], :t.shape[1]]=t; y+=t.shape[0]+8
Image.fromarray(out).save(BASE+'results/crops/native_line_crops_checkA.png')
print(out.shape)
