import os

import numpy as np, json, sys
from PIL import Image
from scipy import ndimage as ndi, stats
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scancommon import *
RES = os.environ.get('VOYNICH_RESULTS_DIR', os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'results')) + '/'
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'checkA_initial_clusters.py')).read()
cut=src.index('out={}; details={}')
exec(src[:cut])

def clean_runs(sub):
    lab,k=ndi.label(sub, structure=np.ones((3,3)))
    if k==0: return [], sub
    sizes=ndi.sum(sub, lab, range(1,k+1))
    keep=np.concatenate([[False], sizes>=8])
    m=keep[lab]
    col=m.sum(axis=0)>0
    runs=[]; s=None
    for i,v in enumerate(list(col)+[False]):
        if v and s is None: s=i
        if (not v) and s is not None:
            runs.append([s,i]); s=None
    # iteratively drop marginal runs separated from the text body by a gap > 60 px
    # if they are small (width < 30) -- margin specks / gutter marks
    changed=True
    while changed and len(runs)>2:
        changed=False
        if (runs[-1][1]-runs[-1][0]) < 30 and runs[-1][0]-runs[-2][1] > 60:
            runs=runs[:-1]; changed=True
    # leading margin specks: if a gap > 60px occurs within the first 260 px of the strip
    # and every run before it is narrow (<30px), drop that prefix (gutter marks / specks)
    for j in range(len(runs)-1):
        if runs[j+1][0]-runs[j][1] > 60:
            if runs[j][1]-runs[0][0] < 260 and all((runs[t][1]-runs[t][0]) < 30 for t in range(j+1)):
                runs=runs[j+1:]
            break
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
        ll_old=-np.inf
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
    ll,w,mu,sd=best; order=np.argsort(mu)
    return dict(ll=float(ll), bic=float((3*K-1)*np.log(n)-2*ll), w=w[order].tolist(), mu=mu[order].tolist(), sd=sd[order].tolist())

def bc(g):
    g=np.asarray(g,float); n=len(g)
    sk=stats.skew(g); ku=stats.kurtosis(g, fisher=False)
    return float((sk**2+1)/(ku + 3*(n-1)**2/((n-2)*(n-3))))

res={}; store={}
for n, idx in USE.items():
    rgb=load(n); lum,bg,dark,paint=ink_maps(rgb)
    mask=clean((dark>THR[n])&(~paint),8)
    allgaps=[]; lines=[]
    for i in idx:
        s=S['strips'][n][i]
        y0,y1=s['sy0'],s['sy1']
        xa=max(0,s['x0']-40); xb=min(mask.shape[1], s['x1']+40)
        runs,m=clean_runs(mask[y0:y1, xa:xb])
        if len(runs)<4: continue
        gaps=[runs[j+1][0]-runs[j][1] for j in range(len(runs)-1)]
        allgaps+=gaps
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
        lines.append(dict(i=i, yc=s['yc'], roi=s['roi'], clusters=cl, gaps=gaps))
    g=np.array(allgaps); lg=np.log(g)
    f1,f2,f3=gmm_bic(lg,1),gmm_bic(lg,2),gmm_bic(lg,3)
    hist=np.bincount(np.clip(g,0,200),minlength=201)
    hs=ndi.gaussian_filter1d(hist.astype(float),1.5)
    modes=[int(k) for k in range(2,80) if hs[k]>hs[k-1] and hs[k]>=hs[k+1] and hs[k]>0.03*hs[1:80].max()]
    comp={}
    for key in ['dark','sw','h','w','area']:
        diffs=np.array([l['clusters'][0][key]-np.median([c[key] for c in l['clusters'][1:-1]]) for l in lines if len(l['clusters'])>3])
        first=np.array([l['clusters'][0][key] for l in lines]); rest=np.array([c[key] for l in lines for c in l['clusters'][1:-1]])
        w_=stats.wilcoxon(diffs)
        comp[key]=dict(first_median=round(float(np.median(first)),2), rest_median=round(float(np.median(rest)),2), paired_median_diff=round(float(np.median(diffs)),2), frac_pos=round(float((diffs>0).mean()),3), wilcoxon_p=float(w_.pvalue), n=int(len(diffs)))
    res[n]=dict(lines=len(lines), n_gaps=int(len(g)), pct=np.percentile(g,[10,25,50,75,90,95,99]).round(1).tolist(), max=int(g.max()),
                hist_1_80=hist[1:81].tolist(), smoothed_modes_px=modes,
                lognormal_mixture_bic=dict(K1=round(f1['bic'],1),K2=round(f2['bic'],1),K3=round(f3['bic'],1)),
                K2=dict(w=[round(v,3) for v in f2['w']], mu_px=[round(float(np.exp(v)),2) for v in f2['mu']]),
                K3=dict(w=[round(v,3) for v in f3['w']], mu_px=[round(float(np.exp(v)),2) for v in f3['mu']]),
                bimodality_coef_linear_le60=round(bc(g[g<=60]),3), bimodality_coef_log=round(bc(lg),3),
                initial_cluster_vs_rest=comp, median_clusters_per_line=float(np.median([len(l['clusters']) for l in lines])),
                median_stroke_width_px=round(float(np.median([c['sw'] for l in lines for c in l['clusters']])),2),
                first_cluster_widths=[l['clusters'][0]['w'] for l in lines])
    store[n]=lines
    print(n, json.dumps(res[n]))
json.dump(res, open(RES + 'checkA_final.json','w'), indent=1)
json.dump(store, open(RES + 'checkA_final_lines.json','w'))
