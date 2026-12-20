import os
# Region-level follow-up: f75r/f75v fade by text region (column), using the same per-line rho as the pilot.
import numpy as np, json, sys
from scipy import stats
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'src'))
from scancommon import *
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'audit_followup_f75r_lighting.py')).read()
# reuse helpers by executing the first script's definitions only (it writes its own json; avoid re-running its loop)
defs = src.split('out = {}')[0]
exec(defs)
res = {}
for n in ('f75r', 'f75v'):
    rgb = load(n); lum, bg, dark, paint = ink_maps(rgb)
    mask = clean((dark > THR[n]) & (~paint), 8)
    rows = []
    for i in USE[n]:
        s = S['strips'][n][i]
        y0, y1 = s['sy0'], s['sy1']
        xa = max(0, s['x0']-40); xb = min(mask.shape[1], s['x1']+40)
        span, m = text_span(mask[y0:y1, xa:xb])
        if span is None: continue
        a, b = xa+span[0], xa+span[1]
        D = []; C = []; P = []
        for x in range(a, b, BIN):
            xb2 = min(x+BIN, b)
            mm = m[:, x-xa:xb2-xa]
            parch = (~mm) & (~paint[y0:y1, x:xb2]) & (dark[y0:y1, x:xb2] < THR[n]*0.5)
            if mm.sum() < 15 or parch.sum() < 30:
                D.append(np.nan); C.append(np.nan); P.append(np.nan); continue
            D.append(float(np.median(dark[y0:y1, x:xb2][mm])))
            pl = float(np.median(lum[y0:y1, x:xb2][parch]))
            C.append((pl - float(np.median(lum[y0:y1, x:xb2][mm])))/max(pl, 1))
            P.append(pl)
        D = np.array(D)
        if np.isfinite(D).sum() < 8: continue
        rel = np.arange(len(D))
        rows.append(dict(i=i, roi=s['roi'], rho_dark=rho(rel, D), rho_contrast=rho(rel, np.array(C)), rho_parch=rho(rel, np.array(P)),
                         x_start=int(a), x_end=int(b)))
    out = {}
    for roi in sorted(set(r['roi'] for r in rows)):
        sel = [r for r in rows if r['roi'] == roi]
        d = np.array([r['rho_dark'] for r in sel]); c = np.array([r['rho_contrast'] for r in sel]); p = np.array([r['rho_parch'] for r in sel])
        out['roi%d' % roi] = dict(n_lines=len(sel), line_idx=[r['i'] for r in sel],
            median_rho_dark=round(float(np.nanmedian(d)), 3), wilcoxon_p_dark=float(stats.wilcoxon(d[np.isfinite(d)]).pvalue) if np.isfinite(d).sum() > 1 else None,
            median_rho_contrast=round(float(np.nanmedian(c)), 3), wilcoxon_p_contrast=float(stats.wilcoxon(c[np.isfinite(c)]).pvalue) if np.isfinite(c).sum() > 1 else None,
            median_rho_parchment=round(float(np.nanmedian(p)), 3),
            x_range=[min(r['x_start'] for r in sel), max(r['x_end'] for r in sel)])
    res[n] = out
    print(n, json.dumps(out, indent=1))
json.dump(res, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'audit_followup_regions.json'), 'w'), indent=1)
