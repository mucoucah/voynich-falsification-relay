import os
# Follow-up verification for the Codex audit: is the f75r left-to-right ink fade a lighting/background artifact?
# Read-only with respect to existing pilot files; writes only audit_followup_f75r_lighting.json in this folder.
import numpy as np, json, sys
from scipy import stats
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'src'))
from scancommon import *
RES = os.environ.get('VOYNICH_RESULTS_DIR', os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'results')) + '/'
S = json.load(open(RES + 'line_strips.json'))
THR = S['thr']
USE = {
 'f1r':  [1,2,3,4,5,7,8,9,10,11,12,13,14,15,17,18,19,20,21],
 'f75r': list(range(5,15))+list(range(15,26))+[27]+list(range(29,42))+[44]+[45,46,47,48]+list(range(49,58))+[58,59,60,61],
 'f75v': list(range(0,19))+list(range(25,38)),
 'f103r':[i for i in range(51) if i not in (2,10)],
}
BIN = 50
def text_span(m):
    lab,k = ndi.label(m, structure=np.ones((3,3)))
    if k == 0: return None, m
    sizes = ndi.sum(m, lab, range(1,k+1))
    keep = np.concatenate([[False], sizes >= 8]); m = keep[lab]
    lab,k = ndi.label(m, structure=np.ones((3,3))); H = m.shape[0]
    for j, sl in enumerate(ndi.find_objects(lab)):
        if sl is None: continue
        h = sl[0].stop-sl[0].start; w = sl[1].stop-sl[1].start
        if sl[1].start <= 2 and h > 0.8*H and w < 25: m[lab == j+1] = False
    col = m.sum(axis=0) > 0
    runs = []; s = None
    for i, v in enumerate(list(col)+[False]):
        if v and s is None: s = i
        if (not v) and s is not None: runs.append([s, i]); s = None
    changed = True
    while changed and len(runs) > 2:
        changed = False
        if runs[-1][1]-runs[-1][0] < 14 and runs[-1][0]-runs[-2][1] > 60: runs = runs[:-1]; changed = True
        if len(runs) > 2 and runs[0][1]-runs[0][0] < 14 and runs[1][0]-runs[0][1] > 60: runs = runs[1:]; changed = True
    if len(runs) < 4: return None, m
    return (runs[0][0], runs[-1][1]), m

def rho(x, y):
    ok = np.isfinite(y)
    if ok.sum() < 8: return np.nan
    return stats.spearmanr(np.asarray(x)[ok], np.asarray(y)[ok])[0]

out = {}
for n, idx in USE.items():
    rgb = load(n); lum, bg, dark, paint = ink_maps(rgb)
    mask = clean((dark > THR[n]) & (~paint), 8)
    per = {k: [] for k in ['dark_med','lum_ink_med','bg_ink_med','parch_lum_med','ratio_med','contrast_med','ink_frac']}
    xpos_abs = []
    lines_abs = []
    for i in idx:
        s = S['strips'][n][i]
        y0, y1 = s['sy0'], s['sy1']
        xa = max(0, s['x0']-40); xb = min(mask.shape[1], s['x1']+40)
        span, m = text_span(mask[y0:y1, xa:xb])
        if span is None: continue
        a, b = xa+span[0], xa+span[1]
        vals = {k: [] for k in per}; xs = []
        for x in range(a, b, BIN):
            xb2 = min(x+BIN, b)
            mm = m[:, x-xa:xb2-xa]
            L = lum[y0:y1, x:xb2]; B = bg[y0:y1, x:xb2]; D = dark[y0:y1, x:xb2]; P = paint[y0:y1, x:xb2]
            parch = (~mm) & (~P) & (D < THR[n]*0.5)
            if mm.sum() < 15 or parch.sum() < 30:
                for k in vals: vals[k].append(np.nan)
            else:
                di = float(np.median(D[mm])); pl = float(np.median(L[parch]))
                vals['dark_med'].append(di)
                vals['lum_ink_med'].append(float(np.median(L[mm])))
                vals['bg_ink_med'].append(float(np.median(B[mm])))
                vals['parch_lum_med'].append(pl)
                vals['ratio_med'].append(float(np.median(1.0 - L[mm]/np.maximum(B[mm], 1))))
                # contrast: how much darker ink is than neighbouring parchment, relative to parchment
                vals['contrast_med'].append((pl - float(np.median(L[mm])))/max(pl, 1))
                vals['ink_frac'].append(float(mm.mean()))
            xs.append((x + xb2/2))
        arr = {k: np.array(v) for k, v in vals.items()}
        if np.isfinite(arr['dark_med']).sum() < 8: continue
        rel = np.arange(len(xs))
        for k in per: per[k].append(rho(rel, arr[k]))
        lines_abs.append((xs, arr))
    res = {}
    for k in per:
        r = np.array(per[k], float); r = r[np.isfinite(r)]
        res[k] = dict(n_lines=int(len(r)), median_rho_vs_position=round(float(np.median(r)), 3),
                      frac_negative=round(float((r < 0).mean()), 3),
                      wilcoxon_p=float(stats.wilcoxon(r).pvalue) if len(r) > 1 and np.any(r != 0) else None)
    # absolute-x check: is darkness related to absolute page x (lighting/curvature) beyond relative line position?
    # pooled partial-ish check: Spearman of bin darkness vs absolute x within each line, and vs relative position
    rx = []; rr = []
    for xs, arr in lines_abs:
        rr.append(rho(np.arange(len(xs)), arr['dark_med']))
        rx.append(rho(xs, arr['dark_med']))
    res['abs_x_note'] = 'within a line, absolute x and relative position are the same up to shift/scale, so per-line rho is identical'
    # column check for multi-column folios: split lines by median absolute centre x
    if n in ('f75r', 'f75v'):
        centres = [np.mean(xs) for xs, arr in lines_abs]
        med = np.median(centres)
        for name, sel in [('left_column', [j for j, c in enumerate(centres) if c < med]), ('right_column', [j for j, c in enumerate(centres) if c >= med])]:
            r = np.array([rr[j] for j in sel], float); r = r[np.isfinite(r)]
            res['fade_' + name] = dict(n_lines=int(len(r)), median_rho=round(float(np.median(r)), 3) if len(r) else None,
                                       wilcoxon_p=float(stats.wilcoxon(r).pvalue) if len(r) > 1 else None,
                                       x_centre_range=[round(float(min(centres[j] for j in sel)),0), round(float(max(centres[j] for j in sel)),0)] if sel else None)
    # parchment background level across absolute x over the whole page text area (coarse lighting map)
    # median parchment luminance in vertical bands of 200 px, restricted to rows covered by used strips
    ys = [(S['strips'][n][i]['sy0'], S['strips'][n][i]['sy1']) for i in idx]
    ytop = min(a for a, b in ys); ybot = max(b for a, b in ys)
    band = []
    W = lum.shape[1]
    parch_all = (dark < THR[n]*0.5) & (~paint)
    for x in range(0, W, 200):
        seg = lum[ytop:ybot, x:x+200][parch_all[ytop:ybot, x:x+200]]
        band.append(round(float(np.median(seg)), 1) if seg.size > 500 else None)
    res['parchment_lum_by_200px_band'] = band
    out[n] = res
    print(n, json.dumps(res))
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'audit_followup_f75r_lighting.json'), 'w'), indent=1)
