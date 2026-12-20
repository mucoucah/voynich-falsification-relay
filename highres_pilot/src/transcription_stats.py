import os

import re
def lines(path, folio):
    out=[]
    for ln in open(path, encoding='utf-8'):
        m=re.match(r'^<(%s)\.(\d+),([^>]*)>\s*(.*)$'%folio, ln.rstrip('\n'))
        if m: out.append((int(m.group(2)), m.group(3), m.group(4).strip()))
    return out
for f in ['f1r','f1v','f56v','f75r','f75v','f103r']:
    Z=lines(os.path.join(os.environ.get('VOYNICH_DATA_DIR', os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), '..', 'data')), 'ZL3b-n.txt'), f)
    I=lines(os.path.join(os.environ.get('VOYNICH_DATA_DIR', os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), '..', 'data')), 'IT2a-n.txt'), f)
    zc=sum(t.count(',') for _,_,t in Z); zd=sum(t.count('.') for _,_,t in Z)
    ic=sum(t.count(',') for _,_,t in I); idd=sum(t.count('.') for _,_,t in I)
    zl=sum(t.count('<->') for _,_,t in Z)
    unc=sum(len(re.findall(r'\[[^\]]*:[^\]]*\]', t)) for _,_,t in Z)
    qq=sum(t.count('?') for _,_,t in Z)
    print(f, 'ZLlines',len(Z),'ITlines',len(I),'ZL comma',zc,'ZL dot',zd,'IT comma',ic,'IT dot',idd,'ZL <->',zl,'ZL [a:b]',unc,'ZL ?',qq)
print()
Z=lines(os.path.join(os.environ.get('VOYNICH_DATA_DIR', os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), '..', 'data')), 'ZL3b-n.txt'),'f103r')
I=lines(os.path.join(os.environ.get('VOYNICH_DATA_DIR', os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), '..', 'data')), 'IT2a-n.txt'),'f103r')
for (a,la,ta),(_,_,tb) in zip(Z,I):
    print(a, la, '|', ta, '||', tb)
