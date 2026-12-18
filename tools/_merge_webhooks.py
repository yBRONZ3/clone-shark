import json

base=r'H:\Temp\opencode\clone-shark'
tm=json.load(open(base+'\\traffic-map.json','r',encoding='utf-8'))
existing=set((e.get('route'),e.get('method'),e.get('path'),e.get('status')) for e in tm['entries'])

wn=json.load(open(base+'\\webhooks-network.json','r',encoding='utf-8'))
added=0
for e in wn.get('apiExchanges',[]):
    key=('/integracoes/webhooks', e.get('method'), e.get('urlPath'), e.get('status'))
    if key in existing:
        continue
    existing.add(key)
    tm['entries'].append({
        'route':'/integracoes/webhooks',
        'method':e.get('method'),
        'path':e.get('urlPath'),
        'query': e.get('query') or '',
        'requestShape': e.get('requestBodyShape'),
        'responseShape': e.get('responseBodyShape'),
        'status': e.get('status'),
        'source':'webhooks-network.json (browse_network stop)',
        'notes':'[OBSERVADO] Capturado na rota /integracoes/webhooks (sessao bloco 5). URL de webhook NAO observada/exposta; nenhum segredo.'
    })
    added+=1

# endpoint not observed for write actions
for method,path,shape in [
    ('POST','/api/webhooks','[NAO OBSERVADO] payload de criacao (nao clicado)'),
    ('PUT','/api/webhooks/{id}','[NAO OBSERVADO]'),
    ('DELETE','/api/webhooks/{id}','[NAO OBSERVADO]'),
    ('POST','/api/webhooks/{id}/test','[NAO OBSERVADO]'),
]:
    key=('/integracoes/webhooks', method, path, None)
    if key in existing: 
        continue
    existing.add(key)
    tm['entries'].append({
        'route':'/integracoes/webhooks','method':method,'path':path,'query':'','requestShape':None,'responseShape':None,'status':None,
        'source':'ui-inference (nao exercitado)','notes':f'[NAO OBSERVADO] {shape}. Nenhuma URL de webhook copiada/exposta.'
    })
    added+=1

open(base+'\\traffic-map.json','w',encoding='utf-8').write(json.dumps(tm,ensure_ascii=False,indent=2))
print('added',added,'total',len(tm['entries']))

# patch spec
path=base+'\\SPEC.md'
t=open(path,'r',encoding='utf-8').read()

old = "[OBSERVADO] Nesta sessao (bloco 5, read-only): `/integracoes/trackeamento`, `/integracoes/checkout`, `/integracoes/biolink` capturados (screenshot top + UI + rede, dumps mascarados). Demais pendentes nesta passada: `/integracoes/webhooks`, `/integracoes/roleta`, `/integracoes/api`, `/disparador`."
new = "[OBSERVADO] Nesta sessao (bloco 5, read-only): `/integracoes/trackeamento`, `/integracoes/checkout`, `/integracoes/biolink`, `/integracoes/webhooks` capturados (screenshot top/bottom + UI + rede, dumps mascarados). Demais pendentes nesta passada: `/integracoes/roleta`, `/integracoes/api`, `/disparador`."
if old not in t:
    print('2.3 NOT FOUND')
else:
    t=t.replace(old,new)
    print('2.3 patched')

marker = '### 3.7 `/integracoes/biolink` (captura rede 2026-12-15)'
block = r"""
#### `/integracoes/webhooks` (captura rede 2026-12-15)
[OBSERVADO] Screenshot: `screenshots/35-webhooks-top.png`, `screenshots/35-webhooks-bottom.png` (pagina curta; bottom igual ao top).
[OBSERVADO] UI (read-only): H1 "Webhooks"; subtitulo "Receba notificacoes em tempo real sobre eventos do seu bot"; CTA "Novo Webhook"; cards "WEBHOOKS ATIVOS=0", "FLUXOS MONITORADOS=0", "TOTAL ENVIADOS=0"; banner seguranca "Webhooks seguros enviam eventos para sua URL com assinatura HMAC-SHA256. Apenas URLs HTTPS sao aceitas. Webhooks sao desativados automaticamente apos 5 falhas consecutivas."; acordeao "Exemplo de Payload - Veja o que seu servidor ira receber" (NAO expandido); empty state "Nenhum webhook configurado" + CTA "Criar Webhook".
[OBSERVADO] Chamadas de API na carga:
- `GET /api/webhooks` -> 200 JSON `{success,data:{webhooks:[]}}` (lista vazia).
- `GET /api/webhooks/events` -> 200 JSON `{success,data:{samples:{...}}}`. Samples mascarados (PII/IDs sensiveis redigidos) incluem eventos: `user_joined`, `payment_created`, `payment_approved`, `payment_rejected`, `payment_expired`, `payment_refunded`, `payment_charged_back`, `user_left`. Estrutura observada (mascarada): envelope `{event,timestamp,webhook_id,data}`; `data.customer` (id/telegram_id/nome/username/phone/email/is_vip conforme evento); `data.bot` (id,name,username); `data.flow` (id,name) em alguns eventos; `data.transaction` (id,external_id,status,amount,currency,gateway,plan_name,type,payment_method,pix_code/qr_code/sales_code/created_at/paid_at conforme evento); `data.tracking` (utm_source/utm_medium/utm_campaign/utm_content/kwclid/kwai_pixel_id etc, mascarado). **Nenhuma URL de webhook real observada/copied.**
- `GET /api/workspace/options/flows` -> 200 `{success,data:{flows:[]}}`.
- `GET /api/workspace/options/checkouts` -> 200 `{success,data:{checkouts:[]}}`.
[NAO OBSERVADO] POST/PUT/DELETE/test de webhook (nao exercitado). Nenhum webhook existente na conta; nenhuma URL de webhook para mascarar/exibir.
"""
if marker not in t:
    print('3.7 marker not found')
else:
    # insert after block of 3.7 (before 3.6? no, 3.6 comes after 3.7 in our current text)
    # find 3.6 marker and insert before it
    m36 = '#### `/integracoes/checkout` (captura rede 2026-12-15)'
    if m36 in t:
        t=t.replace(m36, block + m36)
        print('3.8 inserted')
    else:
        print('3.6 not found')

# section 5.4
m53 = '### 5.3 `/integracoes/biolink` (BLOCO 5, 2026-12-15)'
s54 = r"""
### 5.4 `/integracoes/webhooks` (BLOCO 5, 2026-12-15)
[OBSERVADO] Header: H1 "Webhooks" + subtitulo "Receba notificacoes em tempo real sobre eventos do seu bot".
[OBSERVADO] Acoes: botao "Novo Webhook".
[OBSERVADO] Cards: "WEBHOOKS ATIVOS"=0, "FLUXOS MONITORADOS"=0, "TOTAL ENVIADOS"=0.
[OBSERVADO] Banner seguranca: "Webhooks seguros enviam eventos para sua URL com assinatura HMAC-SHA256. Apenas URLs HTTPS sao aceitas. Webhooks sao desativados automaticamente apos 5 falhas consecutivas."
[OBSERVADO] Acordeao: "Exemplo de Payload - Veja o que seu servidor ira receber" (colapsado; nao expandido).
[OBSERVADO] Empty state: "Nenhum webhook configurado" + CTA "Criar Webhook".
[NAO OBSERVADO] Form de criacao/edicao (campos de URL, eventos, secret, headers) - nao clicado.
[NAO OBSERVADO] Lista/tabela de webhooks existentes (conta sem webhooks).
[OBSERVADO] Nenhuma URL de webhook exibida (estado vazio). Regra aplicada: nenhuma URL de webhook copiada.
"""
if m53 not in t:
    print('5.3 not found')
elif '### 5.4 `/integracoes/webhooks`' in t:
    print('5.4 already')
else:
    # insert before 5.2
    m52='### 5.2 `/integracoes/checkout` (BLOCO 5, 2026-12-15)'
    if m52 in t:
        t=t.replace(m52, s54 + m52)
        print('5.4 inserted')
    else:
        print('5.2 not found')

# section 8
old8 = "- [PARCIAL] BLOCO 5: `/integracoes/trackeamento`, `/integracoes/checkout`, `/integracoes/biolink` capturados (UI+screenshot+rede). Restantes pendentes: `/integracoes/webhooks`, `/integracoes/roleta`, `/integracoes/api`, `/disparador` (revisitar com captura de rede completa)."
new8 = "- [PARCIAL] BLOCO 5: `/integracoes/trackeamento`, `/integracoes/checkout`, `/integracoes/biolink`, `/integracoes/webhooks` capturados (UI+screenshot+rede). Restantes pendentes: `/integracoes/roleta`, `/integracoes/api`, `/disparador` (revisitar com captura de rede completa). URLs de webhook: nenhuma observada/copied (regra atendida)."
if old8 in t:
    t=t.replace(old8,new8)
    print('8 patched')
else:
    print('8 not found')

open(path,'w',encoding='utf-8').write(t)
print('ok')
