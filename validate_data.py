"""Run with Python 3 from repository root before publishing a data release."""
from pathlib import Path
import json, re
root=Path(__file__).resolve().parent
keys=('indicators','communities','observations','roadmap')
docs={k:json.loads((root/'data'/f'{k}.json').read_text()) for k in keys}
for k,d in docs.items(): assert d['schemaVersion']=='1.0.0' and isinstance(d[k],list),k
ids={x['id']:x for x in docs['indicators']['indicators']}
geos={x['id'] for x in docs['communities']['communities']}
assert len(geos)==10 and len(ids)==7
seen=set()
for r in docs['observations']['observations']:
    i,g=r['indicator'],r['geography']
    assert i in ids and g in geos
    k=(i,g,r['period'],r['group'],r['scope'],r['status'])
    assert k not in seen,k
    seen.add(k)
    assert r['status'] in {'verified_published','illustrative_prototype','suppressed','pending_agency_pull'}
    value=r['value']
    if r['status']=='verified_published':
        assert r['source'].startswith('https://') and r['release'] and value is not None,k
    if r['status'] in {'suppressed','pending_agency_pull'}: assert value is None,k
    if r['status']=='illustrative_prototype': assert not r['benchmark'],k
    if value is not None:
        assert isinstance(value,(int,float)) and not isinstance(value,bool) and value>=0,k
        if ids[i]['unit']=='%': assert value<=100,k
        else: assert isinstance(value,int),k
print(f'{len(docs["observations"]["observations"])} observations, {len(ids)} indicators, {len(geos)} geographies: passed')
