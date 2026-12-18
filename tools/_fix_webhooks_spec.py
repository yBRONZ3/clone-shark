import json, re

path=r'H:\Temp\opencode\clone-shark\SPEC.md'
t=open(path,'r',encoding='utf-8').read()

# 3.8 insert before 3.6
m36 = "#### `/integracoes/checkout` (captura rede 2026-12-15)"
if m36 in t and "#### `/integracoes/webhooks` (captura rede 2026-12-15)" not in t:
    block = r"""
#### `/integracoes/webhooks` (captura rede 2026-12-15)
[OBSERVADO] Screenshot: `screenshots/35-webhooks-top.png`, `screenshots/35-webhooks-bottom.png` (pagina curta; bottom igual ao top).
[OBSERVADO] UI (read-only): H1 "Webhooks"; subtitulo "Receba notificacoes em tempo real sobre eventos do seu bot"; CTA "Novo Webhook"; cards "WEBHOOKS ATIVOS=0", "FLUXOS MONITORADOS=0", "TOTAL ENVIADOS=0"; banner seguranca "Webhooks seguros enviam eventos para sua URL com assinatura HMAC-SHA256. Apenas URLs HTTPS sao aceitas. Webhooks sao desativados automaticamente apos 5 falhas consecutivas."; acordeao "Exemplo de Payload - Veja o que seu servidor ira receber" (colapsado; nao expandido); empty state "Nenhum webhook configurado" + CTA "Criar Webhook".
[OBSERVADO] Chamadas de API na carga:
- `GET /api/webhooks` -> 200 JSON `{success,data:{webhooks:[]}}` (lista vazia).
- `GET /api/webhooks/events` -> 200 JSON `{success,data:{samples:{...}}}`. Samples mascarados (PII/IDs sensiveis redigidos) incluem eventos: `user_joined`, `payment_created`, `payment_approved`, `payment_rejected`, `payment_expired`, `payment_refunded`, `payment_charged_back`, `user_left`. Estrutura observada (mascarada): envelope `{event,timestamp,webhook_id,data}`; `data.customer` (id/telegram_id/nome/username/phone/email/is_vip conforme evento); `data.bot` (id,name,username); `data.flow` (id,name) em alguns eventos; `data.transaction` (id,external_id,status,amount,currency,gateway,plan_name,type,payment_method,pix_code/qr_code/sales_code/created_at/paid_at conforme evento); `data.tracking` (utm_source/utm_medium/utm_campaign/utm_content/kwclid/kwai_pixel_id etc, mascarado). **Nenhuma URL de webhook real observada/copied.**
- `GET /api/workspace/options/flows` -> 200 `{success,data:{flows:[]}}`.
- `GET /api/workspace/options/checkouts` -> 200 `{success,data:{checkouts:[]}}`.
[NAO OBSERVADO] POST/PUT/DELETE/test de webhook (nao exercitado). Nenhum webhook existente na conta; nenhuma URL de webhook para mascarar/exibir.
"""
    t=t.replace(m36, block + m36)
    print('3.8 inserted')
elif "#### `/integracoes/webhooks` (captura rede 2026-12-15)" in t:
    print('3.8 already')
else:
    print('3.6 marker not found')

# 5.4 insert before 5.2
m52 = "### 5.2 `/integracoes/checkout` (BLOCO 5, 2026-12-15)"
if m52 in t and "### 5.4 `/integracoes/webhooks` (BLOCO 5, 2026-12-15)" not in t:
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
[OBSERVADO] Nenhuma URL de webhook exibida (estado vazio). Regra atendida: nenhuma URL de webhook copiada.
"""
    t=t.replace(m52, s54 + m52)
    print('5.4 inserted')
elif "### 5.4 `/integracoes/webhooks` (BLOCO 5, 2026-12-15)" in t:
    print('5.4 already')
else:
    print('5.2 not found')

# 8 patch
old8 = "- [PARCIAL] BLOCO 5: `/integracoes/trackeamento`, `/integracoes/checkout`, `/integracoes/biolink` capturados (UI+screenshot+rede). Restantes pendentes: `/integracoes/webhooks`, `/integracoes/roleta`, `/integracoes/api`, `/disparador` (revisitar com captura de rede completa)."
new8 = "- [PARCIAL] BLOCO 5: `/integracoes/trackeamento`, `/integracoes/checkout`, `/integracoes/biolink`, `/integracoes/webhooks` capturados (UI+screenshot+rede). Restantes pendentes: `/integracoes/roleta`, `/integracoes/api`, `/disparador` (revisitar com captura de rede completa). URLs de webhook: nenhuma observada/copied (regra atendida)."
if old8 in t:
    t=t.replace(old8,new8); print('8 patched')
elif new8 in t:
    print('8 already')
else:
    # try regex-ish loose replace
    idx = t.find('BLOCO 5:')
    # find that line
    lines=t.split('\n')
    for i,l in enumerate(lines):
        if l.startswith('- [PARCIAL] BLOCO 5:') and 'trackeamento' in l:
            lines[i]=new8
            t='\n'.join(lines)
            print('8 patched by line')
            break
    else:
        print('8 not found')

# add screenshot refs in section 2.2 line
lines=t.split('\n')
for i,l in enumerate(lines):
    if 'Disparador:' in l and '29-disparador-top.png' in l and '35-webhooks' not in l:
        # insert webhooks after biolink
        if '34-biolink-top.png' in l:
            lines[i]=l.replace('34-biolink-top.png', '34-biolink-top.png`\n- Webhooks: `35-webhooks-top.png`, `35-webhooks-bottom.png')
        else:
            lines[i]=l + '\n- Webhooks: `35-webhooks-top.png`, `35-webhooks-bottom.png`'
        t='\n'.join(lines)
        print('screenshots updated')
        break
else:
    print('screenshot line not updated (maybe already)')

open(path,'w',encoding='utf-8').write(t)
print('ok')
