import os

import numpy as np, json, sys, re
from PIL import Image, ImageDraw
from scipy import ndimage as ndi
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scancommon import *
RES = os.environ.get('VOYNICH_RESULTS_DIR', os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'results')) + '/'
D=json.load(open(RES + 'detected_lines.json'))
THR=D['thr']
# curated usable text lines (indices into detected_lines.json), from visual inspection of stacks
USE = {
 'f1r':  [1,2,3,4,5,7,8,9,10,11,12,13,14,15,17,18,19,20,21],
 'f56v': [4,5,6,7,8,9,10,11,12],
 'f75r': list(range(5,15))+list(range(15,26))+[27]+list(range(29,42))+[44]+[45,46,47,48]+list(range(49,58))+[58,59,60,61],
 'f75v': list(range(0,19))+list(range(25,38)),
 'f103r':[i for i in range(51) if i not in (2,10)],
 'f1v':  [],
}
def runs_of_zero(col):
    gaps=[]; s=None
    for i,v in enumerate(col):
        if not v and s is None: s=i
        if v and s is not None:
            if s>0: gaps.append((s,i))  # ignore leading
            s=None
    return gaps
res={}
allgaps={}
for n, idx in USE.items():
    if not idx: continue
    rgb=load(n); lum,bg,dark,paint=ink_maps(rgb)
    m_all = clean((dark>THR[n]) & (~paint), 8)
    G=[]; per_line=[]
    for i in idx:
        l=D['lines'][n][i]
        pad=14
        y0=max(0,l['y0']-pad); y1=min(m_all.shape[0], l['y1']+pad)
        sub=m_all[y0:y1, l['x0']:l['x1']]
        col=sub.sum(axis=0)>0
        nz=np.nonzero(col)[0]
        if len(nz)<10: continue
        col=col[nz[0]:nz[-1]+1]
        gaps=[b-a for a,b in runs_of_zero(col)]
        G+=gaps
        per_line.append(dict(i=i, n_gaps=len(gaps), width=int(len(col))))
    g=np.array(G)
    allgaps[n]=g.tolist()
    qs=np.percentile(g,[10,25,50,75,90,95,99]).round(1)
    hist=np.bincount(np.clip(g,0,80), minlength=81)
    res[n]=dict(lines=len(per_line), gaps=int(len(g)), pct=qs.tolist(), hist=hist.tolist(), per_line=per_line)
    print(n, 'lines',len(per_line),'gaps',len(g),'pct',qs.tolist())
    print('  hist(1..60):', hist[1:61].tolist())
json.dump(dict(use=USE, summary=res, gaps=allgaps), open(RES + 'checkA_gaps.json','w'), indent=1)
