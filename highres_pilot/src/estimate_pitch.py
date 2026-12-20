import os

import numpy as np, json
from PIL import Image
from scipy import ndimage as ndi, signal
Image.MAX_IMAGE_PIXELS=None
BASE=os.environ.get('VOYNICH_SCANS_DIR', os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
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
def ink_maps(rgb):
    a = rgb.astype(np.float32)
    lum = 0.299*a[...,0]+0.587*a[...,1]+0.114*a[...,2]
    bg = ndi.grey_closing(lum, size=(61,61))
    bg = ndi.gaussian_filter(bg, 8)
    dark = np.clip(bg-lum, 0, None)
    paint = ((a[...,1]-a[...,0]) > 12) | ((a[...,2]-a[...,0]) > 12)
    return lum, bg, dark, paint

def clean(m):
    lab,k = ndi.label(m)
    if k:
        sizes = ndi.sum(m, lab, range(1,k+1))
        small = np.isin(lab, np.nonzero(sizes < 12)[0]+1)
        m = m & ~small
    return m

for n, rois in ROIS.items():
    rgb = np.asarray(Image.open(BASE+'images/%s_full.jpg'%n).convert('RGB'))
    lum,bg,dark,paint = ink_maps(rgb)
    for ri,(x0,y0,x1,y1) in enumerate(rois):
        d = dark[y0:y1, x0:x1]
        m = clean((d > 22) & (~paint[y0:y1, x0:x1]))
        # restrict projection to columns with text: use ink darkness sum (ascenders count)
        proj = (d*m).sum(axis=1)
        proj_s = ndi.gaussian_filter1d(proj.astype(float), 5)
        p = proj_s - proj_s.mean()
        ac = signal.correlate(p, p, mode='full')[len(p)-1:]
        ac = ac/ac[0]
        peaks, props = signal.find_peaks(ac[30:200])
        best = None
        if len(peaks):
            best = 30+peaks[np.argmax(props and ac[30:200][peaks])]
        # count lines by peaks in projection
        if best:
            pk,_ = signal.find_peaks(proj_s, distance=int(best*0.6), prominence=0.15*proj_s.max())
        else:
            pk=[]
        print(n, ri, 'h', y1-y0, 'pitch', best, 'n_peaks', len(pk), 'inkfrac', round(float(m.mean()),4), 'dark pctl', np.percentile(d[d>0],[50,90,99]).round(1) if (d>0).any() else None)
