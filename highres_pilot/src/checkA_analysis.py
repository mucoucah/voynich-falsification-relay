import os

import numpy as np, json, sys
from PIL import Image, ImageDraw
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

def runs_from_mask(m):
    """connected components -> ink runs along x; returns list of runs (x0,x1) and cleaned mask"""
    lab,k=ndi.label(m, structure=np.ones((3,3)))
    if k==0: return [], m
    sizes=ndi.sum(m, lab, range(1,k+1))
    keep=np.concatenate([[False], sizes>=8])
    m=keep[lab]
    col=m.sum(axis=0)>0
    runs=[]; s=None
    for i,v in enumerate(list(col)+[False]):
        if v and s is None: s=i
        if (not v) and s is not None:
            runs.append([s,i]); s=None
    # trim isolated margin specks at ends
    changed=True
    while changed and len(runs)>2:
        changed=False
        if runs[-1][1]-runs[-1][0] < 14 and runs[-1][0]-runs[-2][1] > 60:
            runs=runs[:-1]; changed=True
        if len(runs)>2 and runs[0][1]-runs[0][0] < 14 and runs[1][0]-runs[0][1] > 60:
            runs=runs[1:]; changed=True
    return runs, m

def gmm_bic(x, K, restarts=5):
    x=np.asarray(x,float); n=len(x); best=None
    rng=np.random.default_rng(1)
    for r in range(restarts):
        if K==1:
            mu=np.array([x.mean()]); sd=np.array([x.std()+1e-6]); w=np.array([1.0])
        else:
            mu=np.percentile(x, np.linspace(15,85,K)) + rng.normal(0, 0.05*x.std(), K)
            sd=np.full(K, x.std()/np.sqrt(K)+1e-3); w=np.full(K,1.0/K)
        ll_old=-np.inf; ll=ll_old
        for it in range(1000):
            logp=np.log(w+1e-300)[None,:]+stats.norm.logpdf(x[:,None], mu[None,:], sd[None,:])
            mx=logp.max(axis=1); lse=mx+np.log(np.exp(logp-mx[:,None]).sum(axis=1))
            ll=lse.sum(); rr=np.exp(logp-lse[:,None])
            Nk=rr.sum(axis=0)+1e-9
            w=Nk/n; mu=(rr*x[:,None]).sum(axis=0)/Nk
            sd=np.sqrt((rr*(x[:,None]-mu[None,:])**2).sum(axis=0)/Nk)+1e-3
            if abs(ll-ll_old)<1e-8: break
            ll_old=ll
        if best is None or ll>best[0]: best=(ll, w.copy(), mu.copy(), sd.copy())
    ll,w,mu,sd=best
    order=np.argsort(mu)
    return dict(ll=float(ll), bic=float((3*K-1)*np.log(n)-2*ll), w=w[order].tolist(), mu=mu[order].tolist(), sd=sd[order].tolist())

def bc(g):
    g=np.asarray(g,float); n=len(g)
    sk=stats.skew(g); ku=stats.kurtosis(g, fisher=False)
    return float((sk**2+1)/(ku + 3*(n-1)**2/((n-2)*(n-3))))

def stroke_width(cm):
    dt=ndi.distance_transform_edt(cm)
    mx=dt==ndi.maximum_filter(dt, size=3)
    ridge=dt[mx & cm & (dt>0)]
    return float(2*np.median(ridge)) if len(ridge) else np.nan

results={}; profiles={}
gap_tiles=[]
for n, idx in USE.items():
    rgb=load(n); lum,bg,dark,paint=ink_maps(rgb)
    mask=clean((dark>THR[n])&(~paint),8)
    allgaps=[]; per_line=[]; init=[]; 
    line_prof=[]
    for i in idx:
        s=S['strips'][n][i]
        y0,y1=s['sy0'],s['sy1']
        x0,x1=s['x0'],s['x1']
        sub=mask[y0:y1, x0:x1]
        runs,m=runs_from_mask(sub)
        if len(runs)<4: continue
        gaps=[runs[j+1][0]-runs[j][1] for j in range(len(runs)-1)]
        allgaps += gaps
        W=runs[-1][1]-runs[0][0]
        # clusters: merge runs separated by gaps < 6 px (pen lifts / broken joins inside glyphs)
        clusters=[list(runs[0])]
        for j in range(1,len(runs)):
            if runs[j][0]-clusters[-1][1] < 6: clusters[-1][1]=runs[j][1]
            else: clusters.append(list(runs[j]))
        cl=[]
        for (a,b) in clusters:
            cm=m[:,a:b]
            dd=dark[y0:y1, x0+a:x0+b][cm]
            rows=np.nonzero(cm.sum(axis=1)>0)[0]
            cl.append(dict(a=int(a), b=int(b), w=int(b-a), h=int(rows[-1]-rows[0]+1) if len(rows) else 0,
                           area=int(cm.sum()), dark=float(np.median(dd)) if dd.size else np.nan,
                           dark_p90=float(np.percentile(dd,90)) if dd.size else np.nan,
                           sw=stroke_width(cm), mass=float(dd.sum()), xrel=float((a-runs[0][0])/max(W,1))))
        per_line.append(dict(i=i, n_runs=len(runs), n_clusters=len(cl), gaps=gaps, clusters=cl, width=int(W)))
    g=np.array(allgaps)
    lg=np.log(g)
    f1,f2,f3=gmm_bic(lg,1),gmm_bic(lg,2),gmm_bic(lg,3)
    hist=np.bincount(np.clip(g,0,120),minlength=121)
    hs=ndi.gaussian_filter1d(hist.astype(float),1.5)
    modes=[int(k) for k in range(2,80) if hs[k]>hs[k-1] and hs[k]>=hs[k+1] and hs[k]>0.03*hs[1:80].max()]
    # expected word gaps from transcription: count '.' and ',' separators
    gapres=dict(lines=len(per_line), n_gaps=int(len(g)), pct=np.percentile(g,[10,25,50,75,90,95,99]).round(1).tolist(),
                hist_1_80=hist[1:81].tolist(), smoothed_modes_px=modes,
                lognormal_mixture_bic=dict(K1=round(f1['bic'],1), K2=round(f2['bic'],1), K3=round(f3['bic'],1)),
                K2=dict(w=[round(v,3) for v in f2['w']], mu_px=[round(float(np.exp(v)),2) for v in f2['mu']], sd_log=[round(v,3) for v in f2['sd']]),
                K3=dict(w=[round(v,3) for v in f3['w']], mu_px=[round(float(np.exp(v)),2) for v in f3['mu']]),
                bimodality_coef_linear=round(bc(g[g<=60]),3), bimodality_coef_log=round(bc(lg),3))
    # clusters per line vs...
    # line-initial cluster vs other clusters
    comp={}
    for key in ['dark','dark_p90','sw','h','area','w']:
        first=np.array([p['clusters'][0][key] for p in per_line if np.isfinite(p['clusters'][0][key])])
        rest=np.array([c[key] for p in per_line for c in p['clusters'][1:-1] if np.isfinite(c[key])])
        diffs=np.array([p['clusters'][0][key]-np.median([c[key] for c in p['clusters'][1:-1]]) for p in per_line if len(p['clusters'])>3])
        u=stats.mannwhitneyu(first, rest); w_=stats.wilcoxon(diffs)
        comp[key]=dict(first_median=round(float(np.median(first)),2), rest_median=round(float(np.median(rest)),2), n_first=int(len(first)), n_rest=int(len(rest)),
                       mwu_p=float(u.pvalue), paired_median_diff=round(float(np.median(diffs)),2), paired_frac_positive=round(float((diffs>0).mean()),3), wilcoxon_p=float(w_.pvalue))
    results[n]=dict(gaps=gapres, initial_cluster_vs_rest=comp,
                    median_clusters_per_line=float(np.median([p['n_clusters'] for p in per_line])),
                    median_stroke_width_px=round(float(np.median([c['sw'] for p in per_line for c in p['clusters'] if np.isfinite(c['sw'])])),2))
    profiles[n]=per_line
    print(n, json.dumps(results[n]))
json.dump(results, open(RES + 'checkA_results.json','w'), indent=1)
json.dump(profiles, open(RES + 'checkA_line_profiles.json','w'))
