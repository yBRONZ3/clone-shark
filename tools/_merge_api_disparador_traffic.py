import json
from pathlib import Path
base = Path(r'H:\Temp\opencode\clone-shark')
tm_path = base/'traffic-map.json'
api_sum = json.loads((base/'api-network-summary.json').read_text(encoding='utf-8'))
disp_sum = json.loads((base/'disparador-network-summary.json').read_text(encoding='utf-8'))
tm = json.loads(tm_path.read_text(encoding='utf-8'))
entries = tm['entries']

def exists(route, method, path, query=''):
    for e in entries:
        if e.get('route')==route and e.get('method')==method and e.get('path')==path and (query=='' or e.get('query')==query):
            return True
    return False

def add(entry):
    key = (entry.get('route'), entry.get('method'), entry.get('path'), entry.get('query',''))
    for e in entries:
        if (e.get('route'),e.get('method'),e.get('path'),e.get('query','')) == key:
            return False
    entries.append(entry)
    return True

added=0
# /integracoes/api
route='/integracoes/api'
# document
if not exists(route,'GET','/integracoes/api'):
    entries.append({"route":route,"method":"GET","path":"/integracoes/api","query":"","requestShape":None,"responseShape":None,"status":200,"source":"api-network-summary.json","notes":"[OBSERVADO] documento HTML da rota (BLOCO 5)."})
    added+=1
# route-specific endpoint
for it in api_sum.get('apiItems',[]):
    p=it.get('path')
    if p == '/api/chaves-de-api':
        e={"route":route,"method":it.get('method'),"path":p,"query":it.get('query',''),"requestShape":it.get('requestBodyShape'),"responseShape":it.get('responseBodyShape'),"status":it.get('status'),"source":"api-network-summary.json/api-network.json (masked)","notes":"[OBSERVADO] endpoint específico da página /integracoes/api (MCP/chaves). Nenhuma chave revelada; sem plaintext observado."}
        if add(e): added+=1
# common but useful to mark presence? skip to avoid noise; they already appear under other routes

# /disparador
route='/disparador'
if not exists(route,'GET','/disparador'):
    entries.append({"route":route,"method":"GET","path":"/disparador","query":"","requestShape":None,"responseShape":None,"status":200,"source":"disparador-network-summary.json","notes":"[OBSERVADO] documento HTML da rota (BLOCO 5)."})
    added+=1
for it in disp_sum.get('apiItems',[]):
    p=it.get('path')
    if p == '/api/workspace/options/bots':
        e={"route":route,"method":it.get('method'),"path":p,"query":it.get('query',''),"requestShape":it.get('requestBodyShape'),"responseShape":it.get('responseBodyShape'),"status":it.get('status'),"source":"disparador-network-summary.json/disparador-network.json (masked)","notes":"[OBSERVADO] endpoint específico usado pelo disparador para opções de bots; lista vazia nesta conta."}
        if add(e): added+=1

# also add explicit not-observed actions for api/disparador
for e in [
    {"route":"/integracoes/api","method":"POST","path":"/api/chaves-de-api","query":"","requestShape":"[NAO OBSERVADO - nao exercitado; sem revelar/criar chave]","responseShape":"[NAO OBSERVADO]","status":None,"source":"ui inference (nao exercitado)","notes":"[NAO OBSERVADO] criacao de chave API nao exercitada (read-only; sem revelar chave)."},
    {"route":"/disparador","method":"POST","path":"[NAO OBSERVADO - endpoint de envio/disparo nao capturado]","query":"","requestShape":"[NAO OBSERVADO]","responseShape":"[NAO OBSERVADO]","status":None,"source":"ui inference (nao exercitado)","notes":"[NAO OBSERVADO] nenhum envio/disparo executado; endpoint exato de disparo nao observado nesta passada."}
]:
    if add(e): added+=1

tm['generatedAt'] = tm.get('generatedAt','2026-12-15') + ' (updated BLOCO5 consolidation)'
tm_path.write_text(json.dumps(tm, ensure_ascii=False, indent=2), encoding='utf-8')
print('added', added, 'total', len(entries))
