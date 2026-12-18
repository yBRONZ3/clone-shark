import io, os
path=r'H:\Temp\opencode\clone-shark\SPEC.md'
t=open(path,'r',encoding='utf-8').read()
old = """### 2.2 Observações / pendências
[OBSERVADO] Algumas rotas do menu não possuem capturas dedicadas (apenas navegação/listagem): `/aulas`, `/nossa-comunidade`, `/afiliado`, `/ferramentas` (não abertas nesta auditoria).
[PENDENTE] Capturar telas e fluxos completos para: `/disparador`, `/conexoes`, `/integracoes/gateways`, `/integracoes/trackeamento`, `/integracoes/checkout`, `/integracoes/biolink`, `/integracoes/webhooks`, `/integracoes/roleta`, `/integracoes/api`.
[OBSERVADO] Nesta sessão (bloco 5, read-only): `/integracoes/trackeamento`, `/integracoes/checkout`, `/integracoes/biolink` capturados (screenshot top + UI + rede, dumps mascarados). Demais pendentes nesta passada: `/integracoes/webhooks`, `/integracoes/roleta`, `/integracoes/api`, `/disparador`.
[OBSERVADO] `/disparador` já tinha captura parcial anterior (top + inspeção de estrutura/abas)."""
if old not in t:
    i=t.find('### 2.2')
    j=t.find('\n## 3.', i)
    print('NOT FOUND exact; slice start=', i, 'end=', j)
    print(repr(t[i:j])[:800])
    raise SystemExit(1)
new = old + """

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
[OBSERVADO] `/conexoes` — evidência de rede parcial (`conexoes-api.json`, `_net_conexoes.txt`, screenshot `30-conexoes-*.png`). Endpoint observado: `GET /api/conversas/resumo` (polling). [NÃO OBSERVADO] captura de UI/rede completa da rota."""
open(path,'w',encoding='utf-8').write(t.replace(old,new))
print('ok')
