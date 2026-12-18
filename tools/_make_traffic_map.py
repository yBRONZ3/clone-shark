import json, os, datetime

base = r"H:\Temp\opencode\clone-shark"

def load(name):
    p = os.path.join(base, name)
    if not os.path.exists(p):
        return None
    return json.load(open(p,'r',encoding='utf-8'))

out = []

# gateways page network dump summary (actual captured requests)
dump = load('gateways-network-dump.json')
if dump:
    # include representative entries by path+method+status
    seen = {}
    for ex in dump.get('exchanges', []):
        key = (ex.get('method'), ex.get('path'), ex.get('status'))
        if key in seen:
            continue
        seen[key] = True
        path = ex.get('path','')
        # mask sensitive query if any
        query = ex.get('query','') or ''
        if any(k in query.lower() for k in ['token','key','secret','email','cpf','phone']):
            query = '[REDACTED:query]'
        # response shape: only for small known JSON APIs; else unknown
        rs = None
        body = ex.get('responseBody')
        # try to infer shape lightly
        def shape(v):
            if isinstance(v, dict):
                return {k: shape(v[k]) for k in list(v.keys())[:40]}
            if isinstance(v, list):
                if not v: return []
                return [shape(v[0])]
            if isinstance(v, bool): return 'boolean'
            if isinstance(v, int): return 'number'
            if isinstance(v, float): return 'number'
            if isinstance(v, str):
                if len(v) > 80: return 'string'
                return 'string'
            if v is None: return 'null'
            return type(v).__name__
        # mask body then shape
        def mask(v, key=''):
            if isinstance(v, dict):
                o={}
                for k,val in v.items():
                    kl=k.lower()
                    if any(s in kl for s in ['token','secret','password','authorization','cookie','api_key','apikey','email','phone','telefone','cpf','cnpj','document','whatsapp','webhook','signature','hmac','pixkey','chave']):
                        o[k]='[REDACTED]'
                    else:
                        o[k]=mask(val,k)
                return o
            if isinstance(v,list):
                return [mask(x,key) for x in v[:3]]
            if isinstance(v,str):
                if '@' in v: return '[REDACTED:email]'
                if len(v)>60: return v[:20]+'...[TRUNCATED]'
                return v
            if isinstance(v,int) and abs(v)>10**7:
                return '[REDACTED:number]'
            return v
        if isinstance(body, (dict,list)):
            rs = shape(mask(body))
        entry = {
            'route': '/integracoes/gateways',
            'method': ex.get('method'),
            'path': path,
            'query': query,
            'requestShape': None,
            'responseShape': rs,
            'status': ex.get('status'),
            'source': 'network-dump (gateways page)',
            'notes': '[OBSERVADO] capturado no dump da página /integracoes/gateways'
        }
        out.append(entry)

# block2 shapes (authenticated fetch, read-only)
block2 = load('api-shapes-block2.json')
if block2:
    for path, info in block2.get('endpoints', {}).items():
        out.append({
            'route': '[fetch-authenticated] (contexto dashboard/equipe/gateways)',
            'method': 'GET',
            'path': path,
            'query': '',
            'requestShape': None,
            'responseShape': info.get('shape'),
            'status': info.get('status'),
            'source': 'api-shapes-block2.json (fetch read-only)',
            'notes': '[OBSERVADO] shape mascarado; ' + info.get('notes','')
        })

# existing conexoes/disparador api shapes (masked/redacted in source)
conexoes = load('conexoes-api.json')
if conexoes:
    seen=set()
    for item in conexoes:
        key=(item.get('m'), item.get('u'), item.get('s'))
        if key in seen: continue
        seen.add(key)
        out.append({
            'route': '/conexoes',
            'method': item.get('m'),
            'path': item.get('u'),
            'query': '',
            'requestShape': None,
            'responseShape': item.get('res'),
            'status': item.get('s'),
            'source': 'conexoes-api.json',
            'notes': '[OBSERVADO] mascarado/redacted na captura anterior'
        })

disp = load('disparador-api.json')
if disp:
    seen=set()
    for item in disp:
        # skip web-vitals payloads noise? keep but mark
        key=(item.get('m'), item.get('u'), item.get('s'), json.dumps(item.get('res'), ensure_ascii=False)[:120])
        if key in seen: continue
        seen.add(key)
        u=item.get('u','')
        note='[OBSERVADO] mascarado na captura anterior'
        if '/api/web-vitals' in u:
            note='[OBSERVADO] telemetria web-vitals (ruído)'
        out.append({
            'route': '/disparador',
            'method': item.get('m'),
            'path': u,
            'query': '',
            'requestShape': None,
            'responseShape': item.get('res'),
            'status': item.get('s'),
            'source': 'disparador-api.json',
            'notes': note
        })

# explicit missing important one
out.append({
    'route': '/integracoes/gateways',
    'method': 'GET',
    'path': '/api/integrations/gateways',
    'query': '[NÃO OBSERVADO]',
    'requestShape': None,
    'responseShape': None,
    'status': None,
    'source': 'gateways-network-dump.json (absence)',
    'notes': '[NÃO OBSERVADO] endpoint não apareceu no dump de rede da página /integracoes/gateways nesta sessão; payload/shape pendente'
})

# dedupe by route+method+path+status+source
final=[]
seen=set()
for e in out:
    k=(e.get('route'),e.get('method'),e.get('path'),e.get('status'),e.get('source'),json.dumps(e.get('responseShape'),ensure_ascii=False)[:200])
    if k in seen: 
        continue
    seen.add(k)
    final.append(e)

with open(os.path.join(base,'traffic-map.json'),'w',encoding='utf-8') as f:
    json.dump({'generatedAt': '2026-12-15', 'schema': ['route','method','path','query','requestShape','responseShape','status'], 'entries': final}, f, ensure_ascii=False, indent=2)
print('entries', len(final))
