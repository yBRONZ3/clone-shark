import json, sys
d=json.load(open(r'H:\Temp\opencode\clone-shark\traffic-map.json','r',encoding='utf-8'))
paths = set()
for e in d['entries']:
    if e.get('route') == '/disparador':
        paths.add(e.get('method','') + ' ' + e.get('path','') + ' ' + (e.get('query') or ''))
for p in sorted(paths):
    print(p)
print('---')
# check for botoes/telemetry
for e in d['entries']:
    p=e.get('path','')
    if 'boto' in p.lower() or 'telemetry' in p.lower():
        print('FOUND', json.dumps(e,ensure_ascii=False)[:400])
# check disparador-api.json for botoes
da=json.load(open(r'H:\Temp\opencode\clone-shark\disparador-api.json','r',encoding='utf-8'))
for item in da:
    u=item.get('u','')
    if 'boto' in u.lower() or 'telemetry' in u.lower() or 'vitals' in u.lower():
        print('EVID', item.get('m'), u, item.get('s'))
