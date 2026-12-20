import os

import numpy as np, json, sys, re
from PIL import Image
from scipy import ndimage as ndi, stats
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scancommon import *
RES = os.environ.get('VOYNICH_RESULTS_DIR', os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'results')) + '/'
S=json.load(open(RES + 'line_strips.json'))
THR=S['thr']
USE = {
 'f1r':  [1,2,3,4,5,7,8,9,10,11,12,13,14,15,17,18,19,20,21],
 'f56v': [4,5,6,7,8,9,10,11,12],
 'f75r': list(range(5,15))+list(range(15,26))+[27]+list(range(29,42))+[44]+[45,46,47,48]+list(range(49,58))+[58,59,60,61],
 'f75v': list(range(0,19))+list(range(25,38)),
 'f103r':[i for i in range(51) if i not in (2,10)],
}
# transcription paragraph starts
def tx_lines(folio):
    out=[]
    for ln in open(os.path.join(os.environ.get('VOYNICH_DATA_DIR', os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), '..', 'data')), 'ZL3b-n.txt'), encoding='utf-8'):
        m=re.match(r'^<(%s)\.(\d+),([^>]*)>\s*(.*)$'%folio, ln.rstrip('\n'))
        if m: out.append(dict(n=int(m.group(2)), loc=m.group(3), text=m.group(4).strip(), pstart='<%>' in m.group(4)))
    return out

def text_span_mask(sub):
    lab,k=ndi.label(sub, structure=np.ones((3,3)))
    if k==0: return [], sub
    sizes=ndi.sum(sub, lab, range(1,k+1))
    keep=np.concatenate([[False], sizes>=8])
    m=keep[lab]
    lab,k=ndi.label(m, structure=np.ones((3,3)))
    H=m.shape[0]
    for j,sl in enumerate(ndi.find_objects(lab)):
        h=sl[0].stop-sl[0].start; w=sl[1].stop-sl[1].start
        if sl[1].start <= 2 and h > 0.8*H and w < 25:
            m[lab==j+1]=False
    col=m.sum(axis=0)>0
    runs=[]; s=None
    for i,v in enumerate(list(col)+[False]):
        if v and s is None: s=i
        if (not v) and s is not None:
            runs.append([s,i]); s=None
    changed=True
    while changed and len(runs)>2:
        changed=False
        if runs[-1][1]-runs[-1][0] < 14 and runs[-1][0]-runs[-2][1] > 60:
            runs=runs[:-1]; changed=True
        if len(runs)>2 and runs[0][1]-runs[0][0] < 14 and runs[1][0]-runs[0][1] > 60:
            runs=runs[1:]; changed=True
    return runs, m

def stroke_width(cm):
    dt=ndi.distance_transform_edt(cm)
    mx=dt==ndi.maximum_filter(dt, size=3)
    ridge=dt[mx & cm & (dt>0)]
    return float(2*np.median(ridge)) if len(ridge) else np.nan

out={}; details={}
for n, idx in USE.items():
    rgb=load(n); lum,bg,dark,paint=ink_maps(rgb)
    mask=clean((dark>THR[n])&(~paint),8)
    lines=[]
    for i in idx:
        s=S['strips'][n][i]
        y0,y1=s['sy0'],s['sy1']
        xa=max(0,s['x0']-40); xb=min(mask.shape[1], s['x1']+40)
        sub=mask[y0:y1, xa:xb]
        runs,m=text_span_mask(sub)
        if len(runs)<4: continue
        clusters=[list(runs[0])]
        for j in range(1,len(runs)):
            if runs[j][0]-clusters[-1][1] < 6: clusters[-1][1]=runs[j][1]
            else: clusters.append(list(runs[j]))
        cl=[]
        for (a,b) in clusters:
            cm=m[:,a:b]
            dd=dark[y0:y1, xa+a:xa+b][cm]
            rows=np.nonzero(cm.sum(axis=1)>0)[0]
            cl.append(dict(w=int(b-a), h=int(rows[-1]-rows[0]+1), area=int(cm.sum()), dark=float(np.median(dd)), sw=stroke_width(cm)))
        # gaps between runs
        gaps=[runs[j+1][0]-runs[j][1] for j in range(len(runs)-1)]
        lines.append(dict(i=i, yc=s['yc'], clusters=cl, gaps=gaps, x_start=int(xa+runs[0][0])))
    lines.sort(key=lambda l:(l['yc']))
    # initial cluster stats
    comp={}
    for key in ['dark','sw','h','w','area']:
        first=np.array([l['clusters'][0][key] for l in lines])
        diffs=np.array([l['clusters'][0][key]-np.median([c[key] for c in l['clusters'][1:-1]]) for l in lines if len(l['clusters'])>3])
        rest=np.array([c[key] for l in lines for c in l['clusters'][1:-1]])
        w_=stats.wilcoxon(diffs)
        comp[key]=dict(first_median=round(float(np.median(first)),2), rest_median=round(float(np.median(rest)),2),
                       paired_median_diff=round(float(np.median(diffs)),2), frac_pos=round(float((diffs>0).mean()),3), wilcoxon_p=float(w_.pvalue), n=int(len(diffs)))
    out[n]=dict(lines=len(lines), initial_cluster_vs_rest=comp, first_cluster_widths=[l['clusters'][0]['w'] for l in lines])
    details[n]=lines
    print(n, len(lines), json.dumps(comp))
    print('   first widths', [l['clusters'][0]['w'] for l in lines])
    print('   yc', [l['yc'] for l in lines])
json.dump(dict(summary=out, lines=details), open(RES + 'checkA_initial_clusters.json','w'), indent=1)
