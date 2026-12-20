import os

import numpy as np
from PIL import Image
from scipy import ndimage as ndi
Image.MAX_IMAGE_PIXELS=None
BASE=os.environ.get('VOYNICH_SCANS_DIR', os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
def load(n):
    return np.asarray(Image.open(BASE+'images/%s_full.jpg'%n).convert('RGB'))
def ink_maps(rgb, pct=90, size=61, ds=4):
    """Returns lum, bg (parchment background), dark=bg-lum, paint mask.
    Background = pct-percentile filter computed on a ds-downsampled image (block mean),
    then bilinearly upsampled. Equivalent window ~ size px at full res."""
    a = rgb.astype(np.float32)
    lum = 0.299*a[...,0]+0.587*a[...,1]+0.114*a[...,2]
    H,W = lum.shape
    small = lum[:H//ds*ds, :W//ds*ds].reshape(H//ds, ds, W//ds, ds).mean(axis=(1,3))
    bgs = ndi.percentile_filter(small, pct, size=max(3, size//ds))
    bg = np.asarray(Image.fromarray(bgs.astype(np.float32), mode='F').resize((W,H), Image.BILINEAR))
    dark = np.clip(bg-lum, 0, None)
    paint = ((a[...,1]-a[...,0]) > 12) | ((a[...,2]-a[...,0]) > 12)
    return lum, bg, dark, paint
def clean(m, minsz=10):
    lab,k = ndi.label(m)
    if k:
        sizes = ndi.sum(m, lab, range(1,k+1))
        small = np.isin(lab, np.nonzero(sizes < minsz)[0]+1)
        m = m & ~small
    return m
