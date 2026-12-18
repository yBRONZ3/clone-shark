import json, os, datetime

base = r"H:\Temp\opencode\clone-shark"
tm_path = os.path.join(base, 'traffic-map.json')
tm = json.load(open(tm_path,'r',encoding='utf-8'))

new_entries = [
    {
        "route": "/integracoes/trackeamento",
        "method": "GET",
        "path": "/api/tracking-profiles",
        "query": "",
        "requestShape": None,
        "responseShape": {"profiles": None, "success": "string(mascarado-pela-captura)"},
        "status": 200,
        "source": "trackeamento-network.json",
        "notes": "[OBSERVADO] lista de perfis de trackeamento; nesta conta retornou profiles=null. Estrutura de item de profile NAO OBSERVADA (lista vazia)."
    },
    {
        "route": "/integracoes/trackeamento",
        "method": "GET",
        "path": "/api/flows",
        "query": "",
        "requestShape": None,
        "responseShape": {"data": {"pagination": {"pages": "string(mascarado)", "page": "number", "limit": "number", "total": "string(mascarado)"}, "flows": {"type":"array","items":"empty"}, "flowFolders": None, "maxFlows": "number"}, "success": "string(mascarado)"},
        "status": 200,
        "source": "trackeamento-network.json",
        "notes": "[OBSERVADO] carregado na rota de trackeamento (provavel vinculacao de fluxo)."
    },
    {
        "route": "/integracoes/trackeamento",
        "method": "GET",
        "path": "/api/checkouts",
        "query": "",
        "requestShape": None,
        "responseShape": {"success": "string(mascarado)", "data": {"checkoutFolders": None, "pagination": {"page": "number", "limit": "number", "total": "string(mascarado)", "pages": "string(mascarado)"}, "checkouts": {"type":"array","items":"empty"}}},
        "status": 200,
        "source": "trackeamento-network.json",
        "notes": "[OBSERVADO] carregado na rota de trackeamento."
    },
    {
        "route": "/integracoes/trackeamento",
        "method": "GET",
        "path": "/api/team/workspaces",
        "query": "",
        "requestShape": None,
        "responseShape": None,
        "status": 200,
        "source": "trackeamento-network.json",
        "notes": "[OBSERVADO] chamada global de contexto."
    },
    {
        "route": "/integracoes/trackeamento",
        "method": "GET",
        "path": "/api/auth/me",
        "query": "_v=4",
        "requestShape": None,
        "responseShape": None,
        "status": 200,
        "source": "trackeamento-network.json",
        "notes": "[OBSERVADO] chamada global de auth."
    }
]

existing = tm.get('entries', [])
seen = set()
for e in existing:
    seen.add((e.get('route'), e.get('method'), e.get('path'), e.get('query',''), e.get('status'), e.get('source')))
added = 0
for e in new_entries:
    k = (e.get('route'), e.get('method'), e.get('path'), e.get('query',''), e.get('status'), e.get('source'))
    if k in seen:
        continue
    existing.append(e)
    seen.add(k)
    added += 1

tm['entries'] = existing
tm['generatedAt'] = '2026-12-15 (updated: trackeamento)'
open(tm_path,'w',encoding='utf-8').write(json.dumps(tm, ensure_ascii=False, indent=2))
print('added', added, 'total', len(existing))
