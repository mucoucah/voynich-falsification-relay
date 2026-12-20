import os

import numpy as np, json
from PIL import Image, ImageDraw
G=json.load(open(os.environ.get('VOYNICH_SCANS_DIR', os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/results/checkA_gaps_v2.json'))['summary']
names=list(G.keys())
Wp,Hp=520,300
out=Image.new('RGB',(Wp*len(names),Hp),'white'); dr=ImageDraw.Draw(out)
for j,n in enumerate(names):
    h=G[n]['hist_1_60']; mx=max(h)
    ox=j*Wp+40; oy=Hp-40
    bw=(Wp-60)/60
    for i,v in enumerate(h):
        x=ox+i*bw; hh=(Hp-80)*v/mx
        dr.rectangle([x,oy-hh,x+bw-1,oy], fill=(70,110,180))
    for t in range(0,61,10):
        x=ox+t*bw; dr.line([x,oy,x,oy+5],fill=(0,0,0)); dr.text((x-5,oy+8),str(t),fill=(0,0,0))
    dr.text((ox,10),'%s gaps n=%d'%(n,G[n]['n_gaps']),fill=(0,0,0))
    dr.text((ox,24),'BC(lin<=60)=%.3f'%G[n]['bimodality_coef_lin60'],fill=(0,0,0))
out.save(os.environ.get('VOYNICH_SCANS_DIR', os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/results/gap_histograms.png')
print(out.size)
