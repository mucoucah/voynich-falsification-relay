import os

import numpy as np, json, sys
from PIL import Image
from scipy import ndimage as ndi, stats
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scancommon import *
RES = os.environ.get('VOYNICH_RESULTS_DIR', os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'results')) + '/'
D=json.load(open(RES + 'detected_lines.json'))
G0=json.load(open(RES + 'checkA_gaps.json'))
USE=G0['use']; THR=D['thr']
rng=np.random.default_rng(20261220)

def comps(sub):
    lab,k=ndi.label(sub, structure=np.ones((3,3)))
    res=[]
    if k==0: return res, lab
    objs=ndi.find_objects(lab)
    for j,sl in enumerate(objs):
        cm=(lab[sl]==j+1)
        area=int(cm.sum())
        if area<8: continue
        res.append(dict(x0=sl[1].start, x1=sl[1].stop, y0=sl[0].start, y1=sl[0].stop, area=area, lab=j+1))
    res.sort(key=lambda c:c['x0'])
    return res, lab

def stroke_width(cm):
    dt=ndi.distance_transform_edt(cm)
    # ridge = local maxima of distance transform
    mx = dt==ndi.maximum_filter(dt, size=3)
    ridge=dt[mx & cm & (dt>0)]
    if len(ridge)==0: return np.nan
    return float(2*np.median(ridge))

out={}
for n, idx in USE.items():
    if not idx: continue
    rgb=load(n); lum,bg,dark,paint=ink_maps(rgb)
    m_all=clean((dark>THR[n])&(~paint),8)
    rows=[]
    for pos,i in enumerate(idx):
        l=D['lines'][n][i]; pad=14
        y0=max(0,l['y0']-pad); y1=min(m_all.shape[0], l['y1']+pad)
        sub=m_all[y0:y1, l['x0']:l['x1']]
        dsub=dark[y0:y1, l['x0']:l['x1']]
        cs,lab=comps(sub)
        if len(cs)<4: continue
        # drop margin specks at right end
        while len(cs)>4 and (cs[-1]['x1']-cs[-1]['x0'])<14 and cs[-1]['x0']-cs[-2]['x1']>60:
            cs=cs[:-1]
        W=sub.shape[1]
        for k,c in enumerate(cs):
            cm=(lab[c['y0']:c['y1'], c['x0']:c['x1']]==c['lab'])
            dd=dsub[c['y0']:c['y1'], c['x0']:c['x1']][cm]
            c['dark_med']=float(np.median(dd)); c['dark_p90']=float(np.percentile(dd,90))
            c['sw']=stroke_width(cm); c['h']=c['y1']-c['y0']; c['w']=c['x1']-c['x0']
            c['first']=(k==0); c['last']=(k==len(cs)-1)
            c['xrel']=c['x0']/max(W,1)
        rows.append(dict(i=i, comps=cs))
    # line-initial component vs others (exclude line-final)
    def collect(key, sel):
        return np.array([c[key] for r in rows for c in r['comps'] if sel(c) and np.isfinite(c[key])])
    stats_n={}
    for key in ['dark_med','dark_p90','sw','h','area','w']:
        first=collect(key, lambda c:c['first'])
        rest=collect(key, lambda c:(not c['first']) and (not c['last']))
        last=collect(key, lambda c:c['last'] and (not c['first']))
        u=stats.mannwhitneyu(first, rest, alternative='two-sided')
        # paired per line: first minus median of rest
        diffs=[]
        for r in rows:
            o=[c[key] for c in r['comps'][1:-1] if np.isfinite(c[key])]
            if o and np.isfinite(r['comps'][0][key]): diffs.append(r['comps'][0][key]-np.median(o))
        diffs=np.array(diffs)
        try: w=stats.wilcoxon(diffs)
        except Exception as e: w=None
        stats_n[key]=dict(first_median=round(float(np.median(first)),2), rest_median=round(float(np.median(rest)),2), last_median=round(float(np.median(last)),2),
                          n_first=int(len(first)), n_rest=int(len(rest)), mwu_p=float(u.pvalue),
                          paired_median_diff=round(float(np.median(diffs)),2), paired_frac_positive=round(float((diffs>0).mean()),3),
                          wilcoxon_p=(float(w.pvalue) if w is not None else None), n_pairs=int(len(diffs)))
    # within-line left-to-right trend of darkness and stroke width (Spearman vs xrel), per line, then sign test
    trend={}
    for key in ['dark_med','sw']:
        rhos=[]
        for r in rows:
            xs=[c['xrel'] for c in r['comps'] if np.isfinite(c[key])]
            ys=[c[key] for c in r['comps'] if np.isfinite(c[key])]
            if len(xs)>=6: rhos.append(stats.spearmanr(xs,ys)[0])
        rhos=np.array(rhos)
        w=stats.wilcoxon(rhos)
        trend[key]=dict(n_lines=int(len(rhos)), median_rho=round(float(np.median(rhos)),3), frac_negative=round(float((rhos<0).mean()),3), wilcoxon_p=float(w.pvalue))
    out[n]=dict(lines=len(rows), components=int(sum(len(r['comps']) for r in rows)), initial_vs_rest=stats_n, lr_trend=trend,
                median_stroke_width_px=round(float(np.median(collect('sw', lambda c:True))),2),
                median_ink_darkness=round(float(np.median(collect('dark_med', lambda c:True))),2))
    print(n, json.dumps(out[n]))
json.dump(out, open(RES + 'checkA_ink_strokes.json','w'), indent=1)
