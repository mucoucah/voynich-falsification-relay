import os
# Verification of selected Codex audit claims. Reads pilot files only; writes audit_verify_codex_claims.json here.
import numpy as np, json, sys, itertools
from scipy import stats, ndimage as ndi
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'src'))
from scancommon import *
RES = os.environ.get('VOYNICH_RESULTS_DIR', os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'results')) + '/'
out = {}
# 1. BC of monotone (deliberately unimodal, decreasing) rearrangements of the final gap histograms, gaps<=60
F = json.load(open(RES + 'checkA_final.json'))
L = json.load(open(RES + 'checkA_final_lines.json'))
def bc_corr(g):
    g = np.asarray(g, float); n = len(g)
    sk = stats.skew(g, bias=False); k = stats.kurtosis(g, fisher=True, bias=False)
    return float((sk**2 + 1) / (k + 3*(n-1)**2/((n-2)*(n-3))))
mono = {}
for n, lines in L.items():
    g = np.concatenate([np.array(l['gaps']) for l in lines]) if len(lines) else np.array([])
    g60 = g[g <= 60]
    h = np.bincount(g60.astype(int), minlength=61)[1:61]
    hs = np.sort(h)[::-1]
    gm = np.concatenate([np.full(c, i+1) for i, c in enumerate(hs)])
    mono[n] = dict(corrected_BC=round(bc_corr(g60), 3), monotone_rearranged_corrected_BC=round(bc_corr(gm), 3))
out['bc_monotone_control'] = mono
# 2. fraction of 1-px gaps and K=3 first component
gmm = {}
for n, v in F.items():
    lines = L[n]
    g = np.concatenate([np.array(l['gaps']) for l in lines])
    k3 = v.get('K3')
    gmm[n] = dict(frac_gaps_1px=round(float((g == 1).mean()), 3), K3=k3)
out['one_px_atom'] = gmm
# 3. ghost alignment search boundary
G = json.load(open(RES + 'checkB_ghost_ink.json'))
gb = {}
for k, v in G.items():
    dy0 = v['bbox_recto'][2] - v['bbox_verso_flipped'][2]
    dx0 = v['bbox_recto'][0] - v['bbox_verso_flipped'][0]
    gb[k] = dict(start_dx=dx0, start_dy=dy0, best_dx=v['dx'], best_dy=v['dy'],
                 search_dx=[dx0-40, dx0+40], search_dy=[dy0-40, dy0+40],
                 on_boundary=bool(v['dx'] in (dx0-40, dx0+40) or v['dy'] in (dy0-40, dy0+40)))
out['ghost_search_boundary'] = gb
# 4. f75r strip 44 content: colour of retained pixels
S = json.load(open(RES + 'line_strips.json'))
rgb = load('f75r'); lum, bg, dark, paint = ink_maps(rgb)
THR = S['thr']['f75r']
mask = clean((dark > THR) & (~paint), 8)
st = {}
for i in [7, 44, 61]:
    s = S['strips']['f75r'][i]
    y0, y1 = s['sy0'], s['sy1']
    sub = mask[y0:y1, :]
    px = rgb[y0:y1, :][sub].astype(float)
    st['strip%d' % i] = dict(roi=s['roi'], x0=s['x0'], x1=s['x1'], retained_px=int(sub.sum()),
        median_rgb=[float(x) for x in np.median(px, axis=0)] if len(px) else None,
        frac_retained_lum_below_45=round(float((lum[y0:y1, :][sub] < 45).mean()), 3) if len(px) else None,
        retained_x_max=int(np.nonzero(sub.any(axis=0))[0].max()) if sub.any() else None,
        retained_px_x_ge_2500=int(sub[:, 2500:].sum()))
out['f75r_strips'] = st
# 5. f75r fade by region (darkness), and excluding strip 44
B = json.load(open(RES + 'checkB_line_bins.json'))
rows = []
for l in B['f75r']:
    D = np.array([np.nan if v is None else v for v in l['D']], float)
    ok = np.isfinite(D)
    if ok.sum() < 8: continue
    r = stats.spearmanr(np.arange(len(D))[ok], D[ok])[0]
    rows.append((l['i'], S['strips']['f75r'][l['i']]['roi'], r, D))
reg = {}
for roi in sorted(set(r[1] for r in rows)):
    rr = np.array([r[2] for r in rows if r[1] == roi])
    reg['roi%d' % roi] = dict(n=len(rr), median_rho=round(float(np.median(rr)), 3), n_negative=int((rr < 0).sum()))
allr = np.array([r[2] for r in rows])
reg['all'] = dict(n=len(allr), median_rho=round(float(np.median(allr)), 3), wilcoxon_p=float(stats.wilcoxon(allr).pvalue))
ex = np.array([r[2] for r in rows if r[0] != 44])
reg['excluding_strip44'] = dict(n=len(ex), median_rho=round(float(np.median(ex)), 3), wilcoxon_p=float(stats.wilcoxon(ex).pvalue),
                                strip44_rho=[round(float(r[2]), 3) for r in rows if r[0] == 44])
# drop last 3 / last 4 bins
for k in (3, 4):
    rr = []
    for i, roi, r, D in rows:
        D2 = D[:-k]; ok = np.isfinite(D2)
        if ok.sum() >= 5: rr.append(stats.spearmanr(np.arange(len(D2))[ok], D2[ok])[0])
    rr = np.array(rr)
    reg['drop_last_%d_bins' % k] = dict(n=len(rr), median_rho=round(float(np.nanmedian(rr)), 3), wilcoxon_p=float(stats.wilcoxon(rr[np.isfinite(rr)]).pvalue))
out['f75r_fade_by_region'] = reg
# 6. refill before-window length
out['refill_before_window'] = 'before=M[max(0,j-8):j-1] spans at most 7 bins; after spans up to 8'
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'audit_verify_codex_claims.json'), 'w'), indent=1)
print(json.dumps(out, indent=1))
