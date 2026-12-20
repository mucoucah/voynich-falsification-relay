import os

from PIL import Image
import glob
Image.MAX_IMAGE_PIXELS=None
ims=[]
for n in ['f1r','f1v','f56v','f75r','f75v','f103r']:
    im=Image.open(os.environ.get('VOYNICH_SCANS_DIR', os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/images/%s_full.jpg'%n).convert('RGB')
    im.thumbnail((700,900)); ims.append(im)
W=sum(i.width for i in ims); H=max(i.height for i in ims)
out=Image.new('RGB',(W,H),'white'); x=0
for i in ims: out.paste(i,(x,0)); x+=i.width
out.save(os.environ.get('VOYNICH_SCANS_DIR', os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/preview_contact.jpg',quality=85)
print(out.size)
