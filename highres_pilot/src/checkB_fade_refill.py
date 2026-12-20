import os

import numpy as np, json, sys
from PIL import Image
from scipy import ndimage as ndi, stats
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scancommon import *
RES = os.environ.get('VOYNICH_RESULTS_DIR', os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'results')) + '/'
S=json.load(open(RES + 'line_strips.json'))
THR=S['thr']
USE = {
 'f1r':  [1,2,3,4,5,7,8,9,10,11,12,13,14,15,17,18,19,20,21],
 'f75r': list(range(5,15))+list(range(15,26))+[27]+list(range(29,42))+[44]+[45,46,47,48]+list(range(49,58))+[58,59,60,61],
 'f75v': list(range(0,19))+list(range(25,38)),
 'f103r':[i for i in range(51) if i not in (2,10)],
}
BIN=50
NPERM=2000
rng=np.random.default_rng(408)

def text_span(m):
    lab,k=ndi.label(m, structure=np.ones((3,3)))
    if k==0: return None, m
    sizes=ndi.sum(m, lab, range(1,k+1))
    keep=np.concatenate([[False], sizes>=8])
    m=keep[lab]
    # drop vertical gutter rules: components touching left strip edge and tall (>80% strip height) and narrow
    lab,k=ndi.label(m, structure=np.ones((3,3)))
    H=m.shape[0]
    for j,sl in enumerate(ndi.find_objects(lab)):
        if sl is None: continue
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
    if len(runs)<4: return None, m
    return (runs[0][0], runs[-1][1]), m

def bins_for_line(dark, m, y0, y1, x0, span):
    a,b=span
    xs=list(range(a, b, BIN))
    D=[]; M=[]
    for x in xs:
        xa=x; xb=min(x+BIN, b)
        mm=m[:, xa-x0:xb-x0]; dd=dark[y0:y1, xa:xb]
        if mm.sum() < 15:
            D.append(np.nan); M.append(float(mm.sum()))
        else:
            D.append(float(np.median(dd[mm]))); M.append(float(mm.sum()))
    return np.array(D), np.array(M)

out={}; lines_store={}
for n, idx in USE.items():
    rgb=load(n); lum,bg,dark,paint=ink_maps(rgb)
    mask=clean((dark>THR[n])&(~paint),8)
    L=[]
    for i in idx:
        s=S['strips'][n][i]
        y0,y1=s['sy0'],s['sy1']
        xa=max(0,s['x0']-40); xb=min(mask.shape[1], s['x1']+40)
        sub=mask[y0:y1, xa:xb]
        span,m=text_span(sub)
        if span is None: continue
        Db,Mb=bins_for_line(dark, m, y0, y1, xa, (xa+span[0], xa+span[1]))
        if np.isfinite(Db).sum() < 8: continue
        L.append(dict(i=i, D=Db, M=Mb))
    # left-right fade: Spearman rho of bin darkness vs bin index, per line
    rhos=[]; slopes=[]
    for l in L:
        ok=np.isfinite(l['D'])
        x=np.arange(len(l['D']))[ok]; y=l['D'][ok]
        rhos.append(stats.spearmanr(x,y)[0])
        slopes.append(np.polyfit(x,y,1)[0])
    rhos=np.array(rhos); slopes=np.array(slopes)
    w=stats.wilcoxon(rhos)
    # normalized position profile: average darkness by relative position (deciles), relative to line mean
    dec=[[] for _ in range(10)]
    for l in L:
        D=l['D']; ok=np.isfinite(D)
        if ok.sum()<8: continue
        mu=np.nanmean(D)
        pos=(np.arange(len(D))+0.5)/len(D)
        for p,d,o in zip(pos,D,ok):
            if o: dec[min(9,int(p*10))].append(d-mu)
    decprof=[round(float(np.mean(d)),2) if d else None for d in dec]
    # early vs late: first third vs last third darkness
    fl=[]
    for l in L:
        D=l['D']; k=len(D)
        a=D[:max(1,k//3)]; b=D[-max(1,k//3):]
        if np.isfinite(a).sum() and np.isfinite(b).sum():
            fl.append(np.nanmean(a)-np.nanmean(b))
    fl=np.array(fl); wfl=stats.wilcoxon(fl)
    fade=dict(n_lines=len(L), median_spearman_rho=round(float(np.median(rhos)),3), frac_lines_negative=round(float((rhos<0).mean()),3),
              wilcoxon_p=float(w.pvalue), median_slope_per_bin=round(float(np.median(slopes)),3),
              first_minus_last_third_median=round(float(np.median(fl)),2), first_minus_last_third_p=float(wfl.pvalue),
              decile_profile_minus_line_mean=decprof)
    # refill detection: jump d[j]-d[j-1] > max(8, 90th pct of positive jumps pooled)
    jumps=[]
    for l in L:
        D=l['D']
        for j in range(1,len(D)):
            if np.isfinite(D[j]) and np.isfinite(D[j-1]): jumps.append(D[j]-D[j-1])
    jumps=np.array(jumps)
    pos=jumps[jumps>0]
    thr=max(8.0, float(np.percentile(pos,90)))
    def lookahead_stat(lines, thr, shift_list=None):
        vals=[]
        for li,l in enumerate(lines):
            D=l['D'].copy(); M=l['M'].copy()
            if shift_list is not None:
                k=shift_list[li]
                D=np.roll(D,k); M=np.roll(M,k)
            n=len(D)
            for j in range(1,n):
                if not (np.isfinite(D[j]) and np.isfinite(D[j-1])): continue
                if D[j]-D[j-1] <= thr: continue
                after=M[j+1:j+1+8]; before=M[max(0,j-8):j-1] if j-1>0 else np.array([])
                if len(after)<3 or len(before)<3: continue
                ref=np.mean(np.concatenate([after,before]))
                if ref<=0: continue
                vals.append(np.mean(after)/ref - 1.0)
        return np.array(vals)
    obs=lookahead_stat(L, thr)
    null_means=[]
    for p in range(NPERM):
        shifts=[int(rng.integers(1, max(2,len(l['D'])))) for l in L]
        v=lookahead_stat(L, thr, shifts)
        null_means.append(np.mean(v) if len(v) else np.nan)
    null_means=np.array(null_means); null_means=null_means[np.isfinite(null_means)]
    obs_mean=float(np.mean(obs)) if len(obs) else np.nan
    p_ge=float((np.sum(null_means >= obs_mean)+1)/(len(null_means)+1)) if len(obs) else None
    z=float((obs_mean-null_means.mean())/null_means.std()) if len(obs) else None
    refill=dict(jump_threshold=round(thr,2), n_refill_candidates=int(len(obs)), obs_mean_lookahead_excess=round(obs_mean,4) if len(obs) else None,
                null_mean=round(float(null_means.mean()),4), null_sd=round(float(null_means.std()),4), z=round(z,2) if z is not None else None,
                perm_p_greater=p_ge, n_perm=int(len(null_means)),
                jumps_pct=np.percentile(jumps,[5,25,50,75,95]).round(2).tolist())
    out[n]=dict(fade=fade, refill=refill, bin_width_px=BIN)
    lines_store[n]=[dict(i=l['i'], D=[None if not np.isfinite(v) else round(float(v),2) for v in l['D']], M=[int(v) for v in l['M']]) for l in L]
    print(n, json.dumps(out[n]))
json.dump(out, open(RES + 'checkB_fade_refill.json','w'), indent=1)
json.dump(lines_store, open(RES + 'checkB_line_bins.json','w'))
