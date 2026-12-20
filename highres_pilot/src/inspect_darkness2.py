import os

import numpy as np
from PIL import Image
from scipy import ndimage as ndi
Image.MAX_IMAGE_PIXELS=None
BASE=os.environ.get('VOYNICH_SCANS_DIR', os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
n='f103r'; x0,y0,x1,y1=(230,120,2560,3180)
rgb = np.asarray(Image.open(BASE+'images/%s_full.jpg'%n).convert('RGB')).astype(np.float32)
lum = 0.299*rgb[...,0]+0.587*rgb[...,1]+0.114*rgb[...,2]
roi=lum[y0:y1,x0:x1]
print(roi.shape, roi.dtype)
c = ndi.grey_closing(roi, size=(61,61))
print('closing pctl', np.percentile(c,[5,50,95]).round(1), 'roi', np.percentile(roi,[5,50,95]).round(1))
mf = ndi.maximum_filter(roi, size=61)
print('max pctl', np.percentile(mf,[5,50,95]).round(1))
p90 = ndi.percentile_filter(roi, 90, size=61)
print('p90 pctl', np.percentile(p90,[5,50,95]).round(1))
d = p90-roi
print('dark pctl', np.percentile(d,[50,75,90,95,97,99]).round(1), [(t, round(float((d>t).mean()),3)) for t in (20,30,40,50,60)])
