path=r'H:\Temp\opencode\clone-shark\SPEC.md'
t=open(path,'r',encoding='utf-8').read()
lines=t.split('\n')

# locate anchors fresh
idx3=idx4=idx7=None
for i,l in enumerate(lines):
    if l.startswith('## 3. API / endpoints') and idx3 is None: idx3=i
    if l.startswith('## 4.') and idx4 is None: idx4=i
    if l.startswith('## 8. Lacunas') and idx7 is None: idx7=i
print('idx3',idx3,'idx4',idx4,'idx8',idx7)

ins2 = [
"### 2.3 Complemento BLOCO 5 — rotas /integracoes/* e /disparador",
"[OBSERVADO] `/integracoes` (landing) existe como rota de menu/agrupador (nav); captura dedicada de UI não feita nesta passada.",
"[OBSERVADO] `/integracoes/gateways` — capturado (UI + rede) em blocos anteriores; entradas no traffic-map.",
"[OBSERVADO] `/integracoes/trackeamento` — capturado (screenshot `32-trackeamento-top.png`, UI + rede). Endpoint específico observado: `GET /api/tracking-profiles`.",
"[OBSERVADO] `/integracoes/checkout` — capturado (screenshot `33-checkout-top.png`, UI + rede). Endpoints específicos observados: `GET /api/checkouts`, `GET /api/custom-domains`.",
"[OBSERVADO] `/integracoes/biolink` — capturado (screenshot `34-biolink-top.png`, UI + rede). Endpoints específicos observados: `GET /api/biolinks`, `GET /api/custom-domains`.",
"[OBSERVADO] `/integracoes/webhooks` — capturado (screenshot `35-webhooks-top.png`, UI + rede). Endpoint específico observado: `GET /api/webhooks`.",
"[NÃO OBSERVADO] `/integracoes/roleta` — sem screenshot/json dedicado nesta passada (nav confirma rota; sem dump de rede dedicado).",
"[NÃO OBSERVADO] `/integracoes/utmfy` — sem captura de UI/rede nesta passada; rota não aparece no nav capturado (mencionada na UI de Trackeamento).",
"[NÃO OBSERVADO] `/integracoes/pixel/meta|google|tiktok` — rotas dedicadas não observadas no nav; pixels aparecem como configuração dentro de Trackeamento.",
"[NÃO OBSERVADO] `/integracoes/api` — sem captura de UI/rede nesta passada (nav confirma rota).",
"[OBSERVADO] `/disparador` — capturado parcialmente (screenshots `29-disparador-*.png`, `disparador-api.json`, `disparador-network-*.json`). Endpoints observados: `GET /api/disparador/broadcasts`, `GET /api/workspace/options/bots`, `GET /api/workspace/options/flows`, `GET /api/montagem/modelos`, `GET /api/repost`, `GET /api/conversas/resumo` (polling).",
"[OBSERVADO] `/conexoes` — evidência de rede parcial (`conexoes-api.json`, `_net_conexoes.txt`, screenshot `30-conexoes-*.png`). Endpoint observado: `GET /api/conversas/resumo` (polling). [NÃO OBSERVADO] captura de UI/rede completa da rota.",
"",
]

ins3 = [
"### 3.5 Complemento BLOCO 5 — endpoints por rota /integracoes/* e /disparador",
"[OBSERVADO] Baseado em dumps mascarados (`trackeamento-network-summary.json`, `checkout-network-summary.json`, `webhooks-network-summary.json`, `biolink-network-summary.json`, `disparador-api.json`, `disparador-network.json`, `conexoes-api.json`, `_net_conexoes.txt`). Sem segredos/PII.",
"",
"| Rota | Endpoint | Método | Status | Obs |",
"|---|---|---:|---:|---|",
"| /integracoes/trackeamento | /api/tracking-profiles | GET | 200 | lista perfis (vazia no ambiente) |",
"| /integracoes/checkout | /api/checkouts | GET | 200 | paginação `{page,limit,total,pages}` |",
"| /integracoes/checkout | /api/custom-domains | GET | 200 | domínios/ssl/Cloudflare (mascarado) |",
"| /integracoes/biolink | /api/biolinks | GET | 200 | lista vazia |",
"| /integracoes/biolink | /api/custom-domains | GET | 200 | domínios (mascarado) |",
"| /integracoes/webhooks | /api/webhooks | GET | 200 | lista vazia; eventos=UI-only |",
"| /disparador | /api/disparador/broadcasts | GET | 200 | lista vazia |",
"| /disparador | /api/workspace/options/bots | GET | 200 | 1 bot (id mascarado) |",
"| /disparador | /api/workspace/options/flows | GET | 200 | lista vazia |",
"| /disparador | /api/montagem/modelos | GET | 200 | `{items:[]}` |",
"| /disparador | /api/repost | GET | 200 | `data:null` |",
"| /disparador | /api/conversas/resumo | GET | 200 | polling; shape mascarado |",
"| /conexoes | /api/conversas/resumo | GET | 200 | polling; evidência parcial |",
"",
"[INFERIDO] Envelope `{success,data}` consistente nessas rotas.",
"[NÃO OBSERVADO] `/integracoes/roleta`, `/integracoes/utmfy`, `/integracoes/pixel/*`, `/integracoes/api` sem dump de rede dedicado nesta passada.",
"",
]

ins7 = [
"### 7.4 Complemento BLOCO 10 (integração docs)",
"- [OBSERVADO] Integração documental complementar (sem reescrita): rotas `/integracoes/*` e `/disparador` refletidas nas seções 2/3 e no `traffic-map.json` apenas onde há evidência em disco.",
"- [OBSERVADO] `/conexoes` incluída no mapa por evidência parcial (`/api/conversas/resumo` polling).",
"- [NÃO OBSERVADO] Sem captura/dump dedicado para `/integracoes/roleta`, `/integracoes/utmfy`, `/integracoes/pixel/*`, `/integracoes/api`; nenhuma entrada inventada no traffic-map.",
"",
]

changed=False
if '### 2.3 Complemento BLOCO 5' not in t and idx3 is not None:
    lines[idx3:idx3] = ins2 + ['']
    # recompute idx4/idx7 after insertion
    t2='\n'.join(lines); lines=t2.split('\n')
    changed=True
    print('inserted 2.3')
# recompute
idx4n=idx8n=None
for i,l in enumerate(lines):
    if l.startswith('## 4.') and idx4n is None: idx4n=i
    if l.startswith('## 8. Lacunas') and idx8n is None: idx8n=i
if '### 3.5 Complemento BLOCO 5' not in '\n'.join(lines) and idx4n is not None:
    lines[idx4n:idx4n] = ins3
    t2='\n'.join(lines); lines=t2.split('\n')
    changed=True
    print('inserted 3.5')
# recompute
idx8n=None
for i,l in enumerate(lines):
    if l.startswith('## 8. Lacunas') and idx8n is None: idx8n=i
if '### 7.4 Complemento BLOCO 10' not in '\n'.join(lines) and idx8n is not None:
    lines[idx8n:idx8n] = ins7
    changed=True
    print('inserted 7.4')

if changed:
    open(path,'w',encoding='utf-8').write('\n'.join(lines))
    print('saved')
else:
    print('no-op')
