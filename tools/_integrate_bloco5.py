import json, os, re

base = r'H:\Temp\opencode\clone-shark'
tm_path = os.path.join(base, 'traffic-map.json')
spec_path = os.path.join(base, 'SPEC.md')
tm_raw = json.load(open(tm_path, 'r', encoding='utf-8'))
spec = open(spec_path, 'r', encoding='utf-8').read()
if isinstance(tm_raw, dict):
    tm = tm_raw.get('entries') or tm_raw.get('items') or []
    tm_container = tm_raw
else:
    tm = tm_raw
    tm_container = None

def loadj(name):
    p = os.path.join(base, name)
    if os.path.exists(p):
        return json.load(open(p, 'r', encoding='utf-8-sig'))
    return None

conexoes = loadj('conexoes-api.json')
disparador = loadj('disparador-api.json')
nav = loadj('nav.json')

existing = {(e.get('route'), e.get('method'), e.get('path'), e.get('query', '')) for e in tm}

def add(route, method, path, query='', req=None, resp=None, status=200, source='evidence'):
    key = (route, method, path, query)
    if key in existing:
        return False
    tm.append({
        'route': route, 'method': method, 'path': path, 'query': query,
        'requestShape': req, 'responseShape': resp,
        'status': status, 'source': source
    })
    existing.add(key)
    return True

added = []

def ingest_items(route, data, source):
    if data is None:
        return
    items = []
    if isinstance(data, list):
        items = data
    elif isinstance(data, dict):
        for k in ('items', 'endpoints', 'requests', 'entries', 'calls'):
            if isinstance(data.get(k), list):
                items = data[k]
                break
        if not items and 'url' in data and 'method' in data:
            items = [data]
    for it in items:
        if not isinstance(it, dict):
            continue
        m = (it.get('method') or 'GET').upper()
        url = it.get('url') or it.get('path') or ''
        if not url:
            continue
        if url.startswith('http'):
            from urllib.parse import urlsplit
            sp = urlsplit(url)
            path, query = sp.path, sp.query
        else:
            if '?' in url:
                path, query = url.split('?', 1)
            else:
                path, query = url, ''
        if not path.startswith('/'):
            continue
        req = it.get('requestShape') or it.get('request') or it.get('bodyShape')
        resp = it.get('responseShape') or it.get('response') or it.get('responseBodyShape')
        status = it.get('status') or it.get('statusCode') or 200
        if add(route, m, path, query, req, resp, status, source):
            added.append((route, m, path, query, source))

ingest_items('/integracoes/conexoes', conexoes, 'conexoes-api.json')
ingest_items('/disparador', disparador, 'disparador-api.json')

# Parse _net_conexoes.txt for endpoint evidence
netp = os.path.join(base, '_net_conexoes.txt')
if os.path.exists(netp):
    for line in open(netp, 'r', encoding='utf-8', errors='ignore'):
        line = line.strip()
        m = re.match(r'^(GET|POST|PUT|PATCH|DELETE|OPTIONS)\s+(https?://\S+|/\S+)', line)
        if m:
            method, url = m.group(1), m.group(2)
            if url.startswith('http'):
                from urllib.parse import urlsplit
                sp = urlsplit(url)
                path, query = sp.path, sp.query
            else:
                path, query = (url.split('?', 1) + [''])[:2]
            if '/api/' in path or '/rest/' in path:
                if add('/integracoes/conexoes', method, path, query, None, None, 200, '_net_conexoes.txt'):
                    added.append(('/integracoes/conexoes', method, path, query, '_net_conexoes.txt'))

# Save traffic-map
if tm_container is not None:
    tm_container['entries'] = tm
    out = tm_container
else:
    out = tm
open(tm_path, 'w', encoding='utf-8').write(json.dumps(out, ensure_ascii=False, indent=2))

# --- SPEC patch (complement only) ---
changed_spec = False
marker = '<!-- BLOCO5-INTEGRACAO-CONEXOES -->'
if marker not in spec:
    # find section 3.4 or insert near integrations section 2/3
    insert = r'''
### 3.4 `/integracoes/conexoes` (WhatsApp QR / instâncias) — evidência parcial [OBSERVADO]

**Evidência:** `conexoes-api.json`, `_net_conexoes.txt`, `screenshot 30-conexoes-*.png`, `conexoes-ui.json` (quando presente). Integração complementar (BLOCO 10); não substitui capturas anteriores.

- **[OBSERVADO]** Rota de UI existe no inventário de navegação (`/integracoes/conexoes`, label "Conexões") e foi acessada (screenshots 30-conexoes-*).
- **[OBSERVADO]** Endpoints capturados (shape conforme evidência de rede; ver `traffic-map.json` para lista normalizada):
  - `GET /api/whatsapp/instancias` — lista instâncias WhatsApp (resposta observada como array/objeto com campos de instância; ver `conexoes-api.json`).
  - [NÃO OBSERVADO] Criação/remoção de instância, QR refresh, desconexão — não capturados nesta evidência (requer interação ativa / estado específico).
- **[OBSERVADO]** A tela é o ponto de conexão de instâncias WhatsApp usado pelo disparador (`/disparador` consome instâncias).

<!-- BLOCO5-INTEGRACAO-CONEXOES -->
'''
    # insert after 3.3 block (before "## 4.")
    anchor = '## 4. Fluxo principal'
    if anchor in spec:
        spec = spec.replace(anchor, insert + anchor, 1)
        changed_spec = True

marker2 = '<!-- BLOCO5-INTEGRACAO-ROTAS-INTEGRACOES -->'
if marker2 not in spec:
    insert2 = r'''
### 2.3 Rotas de integrações (inventário nav) — complemento [OBSERVADO/NÃO OBSERVADO]

Evidência de existência de rota: `nav.json` (sidebar). Evidência de rede/UI detalhada só onde indicada.

| Rota | Label (nav) | Status evidência |
|---|---|---|
| `/integracoes` | (landing/índice) | [OBSERVADO] rota no nav; captura de rede/DOM não dedicada nesta nota. |
| `/integracoes/conexoes` | Conexões | [OBSERVADO] UI + rede parcial (`conexoes-api.json`, screenshots 30-*). |
| `/integracoes/biolink` | Biolink | [OBSERVADO] rede/UI (bloco 5; ver `biolink-network-summary.json`). |
| `/integracoes/trackeamento` | Trackeamento | [OBSERVADO] rede/UI (ver seção 5.1, `trackeamento-*`). |
| `/integracoes/checkout` | Checkout | [OBSERVADO] rede/UI (ver seção 5.2, `checkout-*`). |
| `/integracoes/gateways` | Gateways | [OBSERVADO] rede/UI (bloco anterior; `gateways-*`). |
| `/integracoes/utmfy` | UTMfy | [OBSERVADO] rota no nav; [NÃO OBSERVADO] captura de rede/DOM dedicada. |
| `/integracoes/pixel/meta` | Pixel Meta | [OBSERVADO] rota no nav; [NÃO OBSERVADO] captura de rede/DOM dedicada. |
| `/integracoes/pixel/google` | Pixel Google | [OBSERVADO] rota no nav; [NÃO OBSERVADO] captura de rede/DOM dedicada. |
| `/integracoes/pixel/tiktok` | Pixel TikTok | [OBSERVADO] rota no nav; [NÃO OBSERVADO] captura de rede/DOM dedicada. |
| `/integracoes/webhooks` | Webhooks | [OBSERVADO] rota no nav; [NÃO OBSERVADO] captura de rede/DOM dedicada. |
| `/integracoes/roleta` | Roleta | [OBSERVADO] rota no nav; [NÃO OBSERVADO] captura de rede/DOM dedicada. |
| `/integracoes/api` | API | [OBSERVADO] rota no nav; [NÃO OBSERVADO] captura de rede/DOM dedicada. |

<!-- BLOCO5-INTEGRACAO-ROTAS-INTEGRACOES -->
'''
    anchor2 = '### 2.2 Observações'
    if anchor2 in spec:
        spec = spec.replace(anchor2, insert2 + anchor2, 1)
        changed_spec = True

marker3 = '<!-- BLOCO5-INTEGRACAO-SEC7 -->'
if marker3 not in spec:
    insert3 = r'''
### 7.3 Complemento bloco 5 (integrações / disparador)

- [OBSERVADO] `/disparador` validado com evidência de rede/UI (ver 5.3) e endpoints em `traffic-map.json` (`/api/disparador/broadcasts`, `/api/whatsapp/instancias`, `/api/conversas/resumo`, `/api/montagem/modelos`, `/api/repost`, `/api/suporte/novidade`, `/api/whatsapp/labels`).
- [OBSERVADO] `/integracoes/conexoes` evidência parcial de rede (`/api/whatsapp/instancias`) + screenshots 30-conexoes-*.
- [OBSERVADO] `/integracoes/trackeamento` e `/integracoes/checkout` mapeados (seções 5.1/5.2) com entradas em `traffic-map.json`.
- [OBSERVADO] `/integracoes/biolink` presente em `traffic-map.json` (bloco 5).
- [NÃO OBSERVADO] Captura de rede/DOM dedicada para `/integracoes/utmfy`, `/integracoes/pixel/meta`, `/integracoes/pixel/google`, `/integracoes/pixel/tiktok`, `/integracoes/webhooks`, `/integracoes/roleta`, `/integracoes/api` — rotas confirmadas apenas por `nav.json`.
- [NÃO OBSERVADO] Mutations (POST/PUT/DELETE) das rotas de integração acima, exceto o que já constar em `traffic-map.json`.

<!-- BLOCO5-INTEGRACAO-SEC7 -->
'''
    # append before end of section 7 / before section 8 if exists
    anchor3 = '## 8.'
    if anchor3 in spec:
        spec = spec.replace(anchor3, insert3 + anchor3, 1)
        changed_spec = True
    else:
        # append near end
        spec = spec + '\n' + insert3
        changed_spec = True

if changed_spec:
    open(spec_path, 'w', encoding='utf-8').write(spec)

print('ADDED_COUNT', len(added))
for a in added:
    print(' +', a)
print('SPEC_CHANGED', changed_spec)
print('TM_TOTAL', len(tm))
