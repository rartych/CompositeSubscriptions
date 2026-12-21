"""Fixture-only checks. No server or subscription storage implementation."""
from pathlib import Path
import yaml

schemas = yaml.safe_load((Path(__file__).parents[1]/'dist/composite-subscriptions.yaml').read_text(encoding='utf8'))['components']['schemas']

def consistent(records, path_id, event):
    ids = [item['id'] for item in records]
    if len(ids) != len(set(ids)) or path_id not in ids:
        return False
    item = records[ids.index(path_id)]
    if item['async']['id'] != path_id or item['request']['types'] != item['types']:
        return False
    if 'data' not in event:
        return None
    business, = item['types']
    lifecycle = schemas[item['domain']+'SubscriptionLifecycleEventType']['enum']
    return event['data']['subscriptionId'] == path_id and event['type'] in [business, *lifecycle]

records = []
for domain in ('Geofencing','Reachability'):
    for typ in schemas[domain+'ApiEventType']['enum']:
        sid = str(len(records))
        records.append(dict(domain=domain,id=sid,types=[typ],request={'types':[typ]}, **{'async':{'id':sid}}))
for item in records:
    sid = item['id']
    for other in records:
        event = dict(type=other['types'][0],data={'subscriptionId':sid})
        assert consistent(records,sid,event) == (other==item)
        for typ in schemas[other['domain']+'SubscriptionLifecycleEventType']['enum']:
            assert consistent(records,sid,dict(event,type=typ)) == (other['domain']==item['domain'])
    assert consistent(records,sid,{'type':item['types'][0]}) is None
    assert not consistent(records,sid,dict(type=item['types'][0],data={'subscriptionId':'missing'}))
    assert not consistent(records+[dict(records[-1],id=sid)],sid,event)
print('Correlation checks passed for',len(records),'subscriptions')
