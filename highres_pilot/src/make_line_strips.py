import os

import numpy as np, json, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scancommon import *
RES = os.environ.get('VOYNICH_RESULTS_DIR', os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'results')) + '/'
D=json.load(open(RES + 'detected_lines.json'))
strips={}
for n,L in D['lines'].items():
    S=[]
    for i,l in enumerate(L):
        same=[(j,o) for j,o in enumerate(L) if o['roi']==l['roi']]
        above=[o['yc'] for j,o in same if o['yc']<l['yc']]
        below=[o['yc'] for j,o in same if o['yc']>l['yc']]
        # typical pitch within roi
        ys=sorted(o['yc'] for j,o in same)
        diffs=np.diff(ys) if len(ys)>1 else np.array([70])
        pitch=float(np.median(diffs)) if len(diffs) else 70.0
        top = (max(above)+l['yc'])/2 if above else l['yc']-pitch/2
        bot = (min(below)+l['yc'])/2 if below else l['yc']+pitch/2
        # cap to +-0.75 pitch to avoid swallowing blank areas
        top=max(top, l['yc']-0.8*pitch); bot=min(bot, l['yc']+0.8*pitch)
        S.append(dict(l, sy0=int(round(top)), sy1=int(round(bot)), pitch=round(pitch,1)))
    strips[n]=S
json.dump(dict(thr=D['thr'], strips=strips), open(RES + 'line_strips.json','w'), indent=1)
for n,S in strips.items():
    print(n, [(k,s['sy0'],s['yc'],s['sy1'],s['pitch']) for k,s in enumerate(S)][:60])
