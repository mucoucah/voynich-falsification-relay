import os

import numpy as np, json, sys
from PIL import Image, ImageDraw
from scipy import ndimage as ndi, signal
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scancommon import *
RES = os.environ.get('VOYNICH_RESULTS_DIR', os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'results')) + '/'
ROIS = {
 'f1r':  [(520,470,2560,900),(560,1000,2500,1290),(640,1450,2500,2300),(540,2440,2500,2980)],
 'f1v':  [(430,1870,2520,2030),(430,2080,2520,2560)],
 'f56v': [(760,400,2330,830),(740,2040,2040,2930)],
 'f75r': [(200,360,1130,980),(1450,360,2680,980),(200,1030,1240,1960),(1460,1030,2680,1960),
          (200,2010,2560,2340),(200,2340,1640,2990),(200,3030,2560,3260)],
 'f75v': [(330,280,1530,990),(1620,280,2620,990),(470,1290,2620,1660),(180,2050,2620,2640),
          (1560,2700,2620,2990),(170,2930,1120,3110),(1690,3040,2620,3330)],
 'f103r':[(230,120,2560,3180)],
}
THR = {'f1r':32,'f1v':32,'f56v':40,'f75r':45,'f75v':45,'f103r':45}
out={}
for n, rois in ROIS.items():
    im = Image.open(BASE+'images/%s_full.jpg'%n).convert('RGB')
    rgb = np.asarray(im)
    lum,bg,dark,paint = ink_maps(rgb)
    ov = im.copy(); dr=ImageDraw.Draw(ov)
    lines=[]
    for ri,(x0,y0,x1,y1) in enumerate(rois):
        d = dark[y0:y1, x0:x1]
        m = clean((d > THR[n]) & (~paint[y0:y1, x0:x1]))
        proj = m.sum(axis=1).astype(float)
        ps = ndi.gaussian_filter1d(proj, 6)
        p = ps-ps.mean()
        ac = signal.correlate(p,p,mode='full')[len(p)-1:]; ac/=max(ac[0],1e-9)
        pk,_ = signal.find_peaks(ac[30:200])
        pitch = int(30+pk[np.argmax(ac[30:200][pk])]) if len(pk) else 70
        peaks,_ = signal.find_peaks(ps, distance=int(pitch*0.62), prominence=0.10*(ps.max()-np.median(ps)))
        peaks=list(peaks)
        bounds=[]
        for i,c in enumerate(peaks):
            if i==0:
                a = max(0, c - ((peaks[1]-peaks[0])//2 if len(peaks)>1 else pitch//2))
            else:
                seg = ps[peaks[i-1]:c]; a = peaks[i-1]+int(np.argmin(seg))
            if i==len(peaks)-1:
                b = min(len(ps), c + ((c-peaks[i-1])//2 if len(peaks)>1 else pitch//2))
            else:
                seg = ps[c:peaks[i+1]]; b = c+int(np.argmin(seg))
            bounds.append((a,b,int(c)))
        for (a,b,c) in bounds:
            mm = m[a:b]
            cols = np.nonzero(mm.sum(axis=0) > 0)[0]
            if len(cols) < 50: continue
            cx0, cx1 = int(cols[0]), int(cols[-1])+1
            if cx1-cx0 < 250: continue
            lines.append(dict(roi=ri, x0=x0+cx0, x1=x0+cx1, y0=y0+int(a), y1=y0+int(b), yc=y0+c))
            dr.rectangle([x0+cx0, y0+a, x0+cx1, y0+b], outline=(255,0,0), width=3)
        print(n, ri, 'pitch', pitch, 'peaks', len(peaks), 'inkfrac', round(float(m.mean()),3))
    out[n]=lines
    s=4; ov.resize((ov.width//s, ov.height//s)).save(BASE+'results/crops/lines_overlay_%s.jpg'%n, quality=80)
    print(n, 'TOTAL lines', len(lines))
json.dump(dict(rois=ROIS, thr=THR, lines=out), open(RES + 'detected_lines.json','w'), indent=1)
