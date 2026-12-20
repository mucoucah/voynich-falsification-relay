import os

import numpy as np, json, sys
from PIL import Image, ImageDraw
from scipy import ndimage as ndi, stats
from scipy.optimize import minimize
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scancommon import *
RES = os.environ.get('VOYNICH_RESULTS_DIR', os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'results')) + '/'
D=json.load(open(RES + 'detected_lines.json'))
G0=json.load(open(RES + 'checkA_gaps.json'))
USE=G0['use']; THR=D['thr']

def gap_list(sub):
    """sub: boolean ink mask of a line strip. Returns gaps between ink runs, excluding
    gaps adjacent to margin specks (components touching strip edge or separated by >70px)."""
    lab,k = ndi.label(sub, structure=np.ones((3,3)))
    if k==0: return [], None
    objs = ndi.find_objects(lab)
    sizes = ndi.sum(sub, lab, range(1,k+1))
    W=sub.shape[1]
    keep=np.zeros(k+1,bool)
    for j,sl in enumerate(objs):
        if sizes[j] >= 8: keep[j+1]=True
    m = keep[lab]
    col = m.sum(axis=0)>0
    nz=np.nonzero(col)[0]
    if len(nz)<10: return [], None
    a0,a1=nz[0],nz[-1]
    # trim trailing/leading isolated specks: if an end run is short (<12 px) and separated by >60 from rest
    runs=[]; s=None
    for i in range(a0,a1+2):
        v = col[i] if i<=a1 else False
        if v and s is None: s=i
        if (not v) and s is not None:
            runs.append((s,i)); s=None
    changed=True
    while changed and len(runs)>2:
        changed=False
        if runs[-1][1]-runs[-1][0] < 14 and runs[-1][0]-runs[-2][1] > 60:
            runs=runs[:-1]; changed=True
        if len(runs)>2 and runs[0][1]-runs[0][0] < 14 and runs[1][0]-runs[0][1] > 60:
            runs=runs[1:]; changed=True
    gaps=[runs[i+1][0]-runs[i][1] for i in range(len(runs)-1)]
    return gaps, m

def gmm_fit(x, K, seed=0, iters=500):
    rng=np.random.default_rng(seed)
    x=np.asarray(x,float); n=len(x)
    if K==1:
        mu=np.array([x.mean()]); sd=np.array([x.std()+1e-6]); w=np.array([1.0])
    else:
        qs=np.percentile(x, np.linspace(20,80,K)); mu=qs.copy(); sd=np.full(K, x.std()/K+1e-3); w=np.full(K,1/K)
    ll_old=-np.inf
    for it in range(iters):
        logp = np.log(w+1e-300)[None,:] + stats.norm.logpdf(x[:,None], mu[None,:], sd[None,:])
        mx=logp.max(axis=1); lse=mx+np.log(np.exp(logp-mx[:,None]).sum(axis=1))
        ll=lse.sum()
        r=np.exp(logp-lse[:,None])
        Nk=r.sum(axis=0)+1e-9
        w=Nk/n; mu=(r*x[:,None]).sum(axis=0)/Nk
        sd=np.sqrt((r*(x[:,None]-mu[None,:])**2).sum(axis=0)/Nk)+1e-3
        if abs(ll-ll_old)<1e-7: break
        ll_old=ll
    p = 3*K-1
    return dict(ll=float(ll), bic=float(p*np.log(n)-2*ll), w=w.tolist(), mu=mu.tolist(), sd=sd.tolist())

def best_gmm(x,K):
    best=None
    for seed in range(3):
        f=gmm_fit(x,K,seed)
        if best is None or f['ll']>best['ll']: best=f
    return best

def dip_proxy(g):
    # bimodality coefficient: (skew^2+1)/kurtosis ; >0.555 suggests bimodality
    g=np.asarray(g,float)
    sk=stats.skew(g); ku=stats.kurtosis(g, fisher=False)
    n=len(g)
    bc=(sk**2+1)/(ku + 3*(n-1)**2/((n-2)*(n-3)))
    return float(bc)

out={}
gaps_store={}
crops_saved=[]
for n, idx in USE.items():
    if not idx: continue
    rgb=load(n); lum,bg,dark,paint=ink_maps(rgb)
    m_all=clean((dark>THR[n])&(~paint),8)
    gall=[]; per=[]
    for i in idx:
        l=D['lines'][n][i]; pad=14
        y0=max(0,l['y0']-pad); y1=min(m_all.shape[0], l['y1']+pad)
        sub=m_all[y0:y1, l['x0']:l['x1']]
        gaps,_=gap_list(sub)
        gall += gaps
        per.append(dict(i=i, gaps=gaps))
    g=np.array(gall)
    gaps_store[n]=per
    lg=np.log(g)
    f1=best_gmm(lg,1); f2=best_gmm(lg,2); f3=best_gmm(lg,3)
    # also linear-scale GMM on gaps <= 60
    g60=g[g<=60].astype(float)
    h1=best_gmm(g60,1); h2=best_gmm(g60,2)
    hist=np.bincount(np.clip(g,0,80),minlength=81)
    # smoothed histogram modes
    hs=ndi.gaussian_filter1d(hist.astype(float),1.5)
    modes=[int(k) for k in range(2,60) if hs[k]>hs[k-1] and hs[k]>=hs[k+1] and hs[k]>0.02*hs[1:60].max()]
    res=dict(lines=len(per), n_gaps=int(len(g)), pct=np.percentile(g,[10,25,50,75,90,95,99]).round(1).tolist(),
             max=int(g.max()), hist_1_60=hist[1:61].tolist(), smoothed_modes_px=modes,
             log_gmm1_bic=round(f1['bic'],1), log_gmm2_bic=round(f2['bic'],1), log_gmm3_bic=round(f3['bic'],1),
             log_gmm2=dict(w=[round(v,3) for v in f2['w']], mu_px=[round(float(np.exp(v)),2) for v in f2['mu']], sd_log=[round(v,3) for v in f2['sd']]),
             lin60_gmm1_bic=round(h1['bic'],1), lin60_gmm2_bic=round(h2['bic'],1),
             lin60_gmm2=dict(w=[round(v,3) for v in h2['w']], mu=[round(v,2) for v in h2['mu']], sd=[round(v,2) for v in h2['sd']]),
             bimodality_coef_log=round(dip_proxy(lg),3), bimodality_coef_lin60=round(dip_proxy(g60),3))
    out[n]=res
    print(n, json.dumps(res))
json.dump(dict(summary=out, per_line=gaps_store, use=USE), open(RES + 'checkA_gaps_v2.json','w'), indent=1)
