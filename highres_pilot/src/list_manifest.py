import os

import json
d=json.load(open(os.environ.get('VOYNICH_SCANS_DIR', os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/iiif_info/yale_2002046.json'))
want={'1r','1v','56v','75r','75v','103r'}
for i,c in enumerate(d['items']):
    lab=c['label']['none'][0]
    if lab in want:
        body=c['items'][0]['items'][0]['body']
        print(i, lab, c.get('width'), c.get('height'), body.get('id'), json.dumps(body.get('service'))[:400])
