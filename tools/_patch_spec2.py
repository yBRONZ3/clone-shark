path=r'H:\Temp\opencode\clone-shark\SPEC.md'
t=open(path,'r',encoding='utf-8').read()
changed=False

# 2.3 insertion before ## 3.
marker2 = '\n## 3. Invent'
block2 = r"""
### 2.3 Complemento BLOCO 5 — rotas /integracoes/* e /disparador
[OBSERVADO] `/integracoes` (landing) existe como rota de menu/agrupador (nav); captura dedicada de UI não feita nesta passada.
[OBSERVADO] `/integracoes/gateways` — capturado (UI + rede) em blocos anteriores; entradas no traffic-map.
[OBSERVADO] `/integracoes/trackeamento` — capturado (screenshot `32-trackeamento-top.png`, UI + rede). Endpoint específico observado: `GET /api/tracking-profiles`.
[OBSERVADO] `/integracoes/checkout` — capturado (screenshot `33-checkout-top.png`, UI + rede). Endpoints específicos observados: `GET /api/checkouts`, `GET /api/custom-domains`.
[OBSERVADO] `/integracoes/biolink` — capturado (screenshot `34-biolink-top.png`, UI + rede). Endpoints específicos observados: `GET /api/biolinks`, `GET /api/custom-domains`.
[OBSERVADO] `/integracoes/webhooks` — capturado (screenshot `35-webhooks-top.png`, UI + rede). Endpoint específico observado: `GET /api/webhooks`.
[OBSERVADO] `/integracoes/roleta` — [NÃO OBSERVADO] captura de UI/rede nesta passada (sem screenshot/json dedicado).
[OBSERVADO] `/integracoes/utmfy` — [NÃO OBSERVADO] captura de UI/rede nesta passada (sem screenshot/json dedicado). Rota não aparece no nav capturado, mas mencionada no produto (Trackeamento cita UTMfy).
[OBSERVADO] `/integracoes/pixel/meta|google|tiktok` — [NÃO OBSERVADO] rotas dedicadas não observadas no nav; pixels aparecem como configuração dentro de Trackeamento.
[OBSERVADO] `/integracoes/api` — [NÃO OBSERVADO] captura de UI/rede nesta passada (sem screenshot/json dedicado).
[OBSERVADO] `/disparador` — capturado parcialmente (screenshots `29-disparador-*.png`, `disparador-api.json`, `disparador-network-*.json`). Endpoints observados: `GET /api/disparador/broadcasts`, `GET /api/workspace/options/bots`, `GET /api/workspace/options/flows`, `GET /api/montagem/modelos`, `GET /api/repost`, `GET /api/conversas/resumo` (polling).
[OBSERVADO] `/conexoes` — evidência de rede parcial (`conexoes-api.json`, `_net_conexoes.txt`, screenshot `30-conexoes-*.png`). Endpoint observado: `GET /api/conversas/resumo` (polling). [NÃO OBSERVADO] captura de UI/rede completa da rota.
"""
if '### 2.3 Complemento BLOCO 5' not in t and marker2 in t:
    t=t.replace(marker2, block2 + marker2, 1); changed=True; print('added 2.3')
else:
    print('2.3 skipped', 'already' if '### 2.3 Complemento BLOCO 5' in t else 'marker-missing')

# 3.5 insertion before ## 4.
marker3 = '\n## 4. Fluxo principal'
block3 = r"""
### 3.5 Complemento BLOCO 5 — endpoints por rota /integracoes/* e /disparador
[OBSERVADO] Baseado em dumps mascarados (`trackeamento-network-summary.json`, `checkout-network-summary.json`, `webhooks-network-summary.json`, `biolink-network-summary.json`, `disparador-api.json`, `conexoes-api.json`, `_net_conexoes.txt`). Sem segredos/PII.

| Rota | Endpoint | Método | Status | Obs |
|---|---|---:|---:|---|
| /integracoes/trackeamento | /api/tracking-profiles | GET | 200 | lista perfis (vazia no ambiente) |
| /integracoes/checkout | /api/checkouts | GET | 200 | paginação `{page,limit,total,pages}` |
| /integracoes/checkout | /api/custom-domains | GET | 200 | domínios/ssl/Cloudflare (mascarado) |
| /integracoes/biolink | /api/biolinks | GET | 200 | lista vazia |
| /integracoes/biolink | /api/custom-domains | GET | 200 | domínios (mascarado) |
| /integracoes/webhooks | /api/webhooks | GET | 200 | lista vazia; eventos=UI-only |
| /disparador | /api/disparador/broadcasts | GET | 200 | lista vazia |
| /disparador | /api/workspace/options/bots | GET | 200 | 1 bot (id mascarado) |
| /disparador | /api/workspace/options/flows | GET | 200 | lista vazia |
| /disparador | /api/montagem/modelos | GET | 200 | `{items:[]}` |
| /disparador | /api/repost | GET | 200 | `data:null` |
| /disparador | /api/conversas/resumo | GET | 200 | polling; shape mascarado |
| /conexoes | /api/conversas/resumo | GET | 200 | polling; evidência parcial |

[INFERIDO] Padrão de envelope `{success,data}` consistente nessas rotas.
[NÃO OBSERVADO] Rotas `/integracoes/roleta`, `/integracoes/utmfy`, `/integracoes/pixel/*`, `/integracoes/api` sem dump de rede dedicado nesta passada.
"""
if '### 3.5 Complemento BLOCO 5' not in t and marker3 in t:
    t=t.replace(marker3, block3 + marker3, 1); changed=True; print('added 3.5')
else:
    print('3.5 skipped', 'already' if '### 3.5 Complemento BLOCO 5' in t else 'marker-missing')

if changed:
    open(path,'w',encoding='utf-8').write(t)
    print('saved')
else:
    print('no changes')
