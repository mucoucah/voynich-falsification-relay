import os

import numpy as np
from PIL import Image
from scipy import ndimage as ndi
Image.MAX_IMAGE_PIXELS=None
BASE=os.environ.get('VOYNICH_SCANS_DIR', os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
for n,(x0,y0,x1,y1) in {'f1r':(520,470,2560,900),'f56v':(740,2040,2040,2930),'f103r':(230,120,2560,3180),'f75r':(1450,360,2680,980)}.items():
    rgb = np.asarray(Image.open(BASE+'images/%s_full.jpg'%n).convert('RGB')).astype(np.float32)
    lum = 0.299*rgb[...,0]+0.587*rgb[...,1]+0.114*rgb[...,2]
    roi=lum[y0:y1,x0:x1]
    print(n, 'lum pctl', np.percentile(roi,[1,5,10,25,50,75,90]).round(1))
    for size in (61,):
        bg = ndi.gaussian_filter(ndi.grey_closing(roi, size=(size,size)), 8)
        d = bg-roi
        print('  dark pctl', np.percentile(d,[50,75,90,95,97,99]).round(1), 'frac>30', round(float((d>30).mean()),3), 'frac>50', round(float((d>50).mean()),3))
    # otsu-like on darkness
