import os

import re, json
def lines(path, folio):
    out={}
    for ln in open(path, encoding='utf-8'):
        m=re.match(r'^<(%s)\.(\d+),([^>]*)>\s*(.*)$'%folio, ln.rstrip('\n'))
        if m: out[int(m.group(2))]=m.group(4).strip()
    return out
def norm(t):
    t=re.sub(r'<!.*?>', '', t)
    t=t.replace('<%>','').replace('<$>','')
    t=re.sub(r'\{([^}]*)\}', r'\1', t)
    return t
res={}
tot=dict(comma_sites=0, it_dot=0, it_joined=0, it_other=0)
for f in ['f1r','f1v','f56v','f75r','f75v','f103r']:
    Z=lines(os.path.join(os.environ.get('VOYNICH_DATA_DIR', os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), '..', 'data')), 'ZL3b-n.txt'), f)
    I=lines(os.path.join(os.environ.get('VOYNICH_DATA_DIR', os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), '..', 'data')), 'IT2a-n.txt'), f)
    c=dict(comma_sites=0, it_dot=0, it_joined=0, it_other=0, examples=[])
    for k,zt in Z.items():
        z=norm(zt); it=norm(I.get(k,''))
        # walk ZL, compare separators
        # align by removing separators and comparing glyph streams is complex; do local: for each comma in ZL, find context
        for m in re.finditer(',', z):
            a=z[max(0,m.start()-3):m.start()]; b=z[m.end():m.end()+3]
            c['comma_sites']+=1
            # search IT for a+sep+b
            found=None
            for sep,name in ((',','comma'),('.','dot'),('','joined')):
                if (a+sep+b) in it:
                    found=name; break
            if found=='dot': c['it_dot']+=1
            elif found=='joined': c['it_joined']+=1
            else:
                c['it_other']+=1
                if len(c['examples'])<4: c['examples'].append((k, a+','+b, it[:0]))
    res[f]=c
    for kk in tot: tot[kk]+=c[kk]
    print(f, {kk:v for kk,v in c.items() if kk!='examples'}, c['examples'])
print('TOTAL', tot)
# glyph-level disagreement rate: compare strings with separators removed
import difflib
for f in ['f1r','f1v','f56v','f75r','f75v','f103r']:
    Z=lines(os.path.join(os.environ.get('VOYNICH_DATA_DIR', os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), '..', 'data')), 'ZL3b-n.txt'), f)
    I=lines(os.path.join(os.environ.get('VOYNICH_DATA_DIR', os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), '..', 'data')), 'IT2a-n.txt'), f)
    diff_lines=0; n=0; edits=0; chars=0
    for k,zt in Z.items():
        z=re.sub(r'[.,<>-]', '', norm(zt)); it=re.sub(r'[.,<>-]', '', norm(I.get(k,'')))
        n+=1; chars+=len(z)
        sm=difflib.SequenceMatcher(None, z, it)
        e=sum(max(i2-i1, j2-j1) for tag,i1,i2,j1,j2 in sm.get_opcodes() if tag!='equal')
        edits+=e
        if e: diff_lines+=1
    print(f, 'lines', n, 'lines_with_glyph_diff', diff_lines, 'edit_chars', edits, 'zl_chars', chars, 'rate', round(edits/max(chars,1),4))
json.dump(res, open(os.environ.get('VOYNICH_SCANS_DIR', os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/results/transcription_comma_compare.json','w'), indent=1)
