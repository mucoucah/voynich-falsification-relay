import os

import numpy as np, json, sys
from PIL import Image
from scipy import ndimage as ndi, signal
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scancommon import *
RES = os.environ.get('VOYNICH_RESULTS_DIR', os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'results')) + '/'

def leaf_mask(rgb):
    lum=rgb.astype(np.float32).mean(axis=2)
    m=lum>45
    m=ndi.binary_opening(m, iterations=3)
    lab,k=ndi.label(m)
    sizes=ndi.sum(m,lab,range(1,k+1))
    m=lab==(np.argmax(sizes)+1)
    m=ndi.binary_fill_holes(m)
    return m

def profiles(m):
    ys=np.nonzero(m.any(axis=1))[0]; xs=np.nonzero(m.any(axis=0))[0]
    return (xs[0], xs[-1], ys[0], ys[-1])

res={}
for recto, verso in [('f1r','f1v'), ('f75r','f75v')]:
    R=load(recto); V=load(verso)
    mr=leaf_mask(R); mv=leaf_mask(V)
    Vf=V[:, ::-1]; mvf=mv[:, ::-1]
    br=profiles(mr); bv=profiles(mvf)
    dx0=br[0]-bv[0]; dy0=br[2]-bv[2]
    Hr,Wr=mr.shape
    def place(arr, dx, dy, fill=0):
        out=np.full((Hr,Wr)+arr.shape[2:], fill, dtype=arr.dtype)
        # source coords
        ys0=max(0,-dy); xs0=max(0,-dx)
        yd0=max(0,dy); xd0=max(0,dx)
        h=min(arr.shape[0]-ys0, Hr-yd0); w=min(arr.shape[1]-xs0, Wr-xd0)
        out[yd0:yd0+h, xd0:xd0+w]=arr[ys0:ys0+h, xs0:xs0+w]
        return out
    best=None
    for dy in range(dy0-40, dy0+41, 2):
        for dx in range(dx0-40, dx0+41, 2):
            sh=place(mvf, dx, dy, False)
            inter=np.logical_and(mr, sh).sum(); union=np.logical_or(mr, sh).sum()
            iou=inter/union
            if best is None or iou>best[0]: best=(iou, dx, dy)
    iou,dx,dy=best
    print(recto, verso, 'shapes', R.shape, V.shape, 'bbox recto', br, 'bbox verso flipped', bv, 'best', best)
    # ink maps
    lr,bgr,darkr,paintr=ink_maps(R)
    lf,bgf,darkf,paintf=ink_maps(Vf)
    # verso flipped darkness aligned to recto
    darkf_al=place(darkf, dy=dy, dx=dx)
    mvf_al=place(mvf, dx, dy, False)
    valid=mr & mvf_al
    # erode valid to avoid edges
    valid=ndi.binary_erosion(valid, iterations=25)
    # text ink on recto: dark & not paint; verso dark ink similarly. Use per-folio thresholds.
    thr={'f1r':32,'f1v':32,'f75r':45,'f75v':45}
    ink_r=(darkr>thr[recto]) & (~paintr)
    ink_v=(darkf_al>thr[verso]) & (~paintf_al if (paintf_al:=place(paintf, dx, dy, False)) is not None else True)
    # smooth darkness (continuous) for correlation as well
    def corr(a,b,msk):
        x=a[msk].astype(np.float64); y=b[msk].astype(np.float64)
        x=x-x.mean(); y=y-y.mean()
        return float((x*y).sum()/np.sqrt((x*x).sum()*(y*y).sum()))
    # downsample by 2 for speed
    ds=2
    base=corr(ink_r[::ds,::ds], ink_v[::ds,::ds], valid[::ds,::ds])
    base_d=corr(darkr[::ds,::ds], darkf_al[::ds,::ds], valid[::ds,::ds])
    # shifted nulls: shift verso relative to recto by 20..120 px in x and y (8 directions)
    nulls=[]
    for mag in (20,40,60,80,100,120):
        for sx,sy in ((1,0),(-1,0),(0,1),(0,-1),(1,1),(-1,-1),(1,-1),(-1,1)):
            iv=np.roll(np.roll(ink_v, sy*mag, axis=0), sx*mag, axis=1)
            dv=np.roll(np.roll(darkf_al, sy*mag, axis=0), sx*mag, axis=1)
            nulls.append(dict(dx=sx*mag, dy=sy*mag, r_ink=corr(ink_r[::ds,::ds], iv[::ds,::ds], valid[::ds,::ds]),
                              r_dark=corr(darkr[::ds,::ds], dv[::ds,::ds], valid[::ds,::ds])))
    ni=np.array([q['r_ink'] for q in nulls]); nd=np.array([q['r_dark'] for q in nulls])
    # avoidance: negative correlation; p = fraction of nulls <= observed (more negative)
    p_avoid_ink=float((np.sum(ni<=base)+1)/(len(ni)+1))
    p_avoid_dark=float((np.sum(nd<=base_d)+1)/(len(nd)+1))
    # bleed-through check: recto darkness at locations of verso ink vs elsewhere (within valid, excluding recto ink)
    bg_area=valid & (~ink_r)
    vloc=bg_area & ink_v
    oloc=bg_area & (~ink_v)
    md_v=float(darkr[vloc].mean()); md_o=float(darkr[oloc].mean())
    # null for bleed: shifted verso ink
    nb=[]
    for q in nulls:
        iv=np.roll(np.roll(ink_v, q['dy'], axis=0), q['dx'], axis=1)
        nb.append(float(darkr[bg_area & iv].mean()) - float(darkr[bg_area & (~iv)].mean()))
    nb=np.array(nb)
    obs_bleed=md_v-md_o
    p_bleed=float((np.sum(nb>=obs_bleed)+1)/(len(nb)+1))
    res[recto+'/'+verso]=dict(iou=round(float(iou),4), dx=int(dx), dy=int(dy), bbox_recto=[int(v) for v in br], bbox_verso_flipped=[int(v) for v in bv],
        valid_px=int(valid.sum()),
        ink_corr_aligned=round(base,5), ink_corr_null_mean=round(float(ni.mean()),5), ink_corr_null_sd=round(float(ni.std()),5),
        ink_corr_z=round(float((base-ni.mean())/ni.std()),2), ink_p_avoid=p_avoid_ink,
        dark_corr_aligned=round(base_d,5), dark_corr_null_mean=round(float(nd.mean()),5), dark_corr_null_sd=round(float(nd.std()),5),
        dark_corr_z=round(float((base_d-nd.mean())/nd.std()),2), dark_p_avoid=p_avoid_dark,
        bleed_recto_dark_at_verso_ink=round(md_v,3), bleed_recto_dark_elsewhere=round(md_o,3), bleed_diff=round(obs_bleed,3),
        bleed_null_mean=round(float(nb.mean()),3), bleed_null_sd=round(float(nb.std()),3), bleed_z=round(float((obs_bleed-nb.mean())/nb.std()),2), bleed_p=p_bleed,
        n_null=len(nulls))
    print(json.dumps(res[recto+'/'+verso]))
    # save alignment preview
    prev=np.zeros(R.shape[:2]+(3,),np.uint8)
    prev[...,0]=np.where(ink_r & valid, 255, 0)
    prev[...,1]=np.where(ink_v & valid, 255, 0)
    prev[...,2]=np.where(valid, 60, 0)
    Image.fromarray(prev[::3,::3]).save(BASE+'results/crops/ghost_overlay_%s_%s.png'%(recto,verso))
json.dump(res, open(RES + 'checkB_ghost_ink.json','w'), indent=1)
