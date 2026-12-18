import json, os, datetime

base = r"H:\Temp\opencode\clone-shark"
route = '/integracoes/checkout'
net = json.load(open(os.path.join(base,'checkout-network.json'),'r',encoding='utf-8'))

# Build entries from relevant API calls
new_entries = []
seen = set()
for e in net.get('relevant',[]):
    path = e.get('urlPath','')
    if not path.startswith('/api/'):
        continue
    # skip noisy common ones already mapped globally? keep route-specific ones; but traffic-map is mixed.
    key = (route, e.get('method'), path, e.get('status'))
    if key in seen:
        continue
    seen.add(key)
    entry = {
        'route': route,
        'method': e.get('method'),
        'path': path,
        'query': e.get('query') or '',
        'requestShape': e.get('requestBodyShape'),
        'responseShape': e.get('responseBodyShape'),
        'status': e.get('status'),
        'source': 'checkout-network.json',
        'notes': '[OBSERVADO] captura read-only /integracoes/checkout; resposta real mascarada em checkout-network.json'
    }
    # add specific notes
    if path == '/api/checkouts':
        entry['notes'] = '[OBSERVADO] lista checkouts+folders+pagination. Conta observada: vazia (checkouts=[]).'
    if path == '/api/custom-domains':
        entry['notes'] = '[OBSERVADO] dominios customizados (dominios/ids mascarados em artefatos). Campos: _id, ownerId, domain, cloudflareHostnameId, status, sslStatus, validationMethod, validationTarget, validationErrors, isGlobal, createdAt, updatedAt, verifiedAt?; fallbackOrigin, isConfigured, success.'
    new_entries.append(entry)

# also include global calls observed? no, keep focused on route-specific + common already there.
# But we should include the page-load common calls once? They are already in map as /integracoes/gateways etc. Skip duplicates by method+path+status.
mpath = os.path.join(base,'traffic-map.json')
m = json.load(open(mpath,'r',encoding='utf-8'))
existing = set()
for e in m['entries']:
    existing.add((e.get('route'), e.get('method'), e.get('path'), e.get('status')))

added = 0
for e in new_entries:
    k=(e.get('route'), e.get('method'), e.get('path'), e.get('status'))
    if k in existing:
        continue
    m['entries'].append(e)
    existing.add(k)
    added += 1

m['generatedAt'] = datetime.date.today().isoformat()
json.dump(m, open(mpath,'w',encoding='utf-8'), ensure_ascii=False, indent=2)
print('added', added, 'total', len(m['entries']))
