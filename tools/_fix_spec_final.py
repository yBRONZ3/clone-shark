import json, re

path=r'H:\Temp\opencode\clone-shark\SPEC.md'
t=open(path,'r',encoding='utf-8').read()

# --- 3.8 webhooks (insert before "## 4. Modelos de dados")
m4 = "\n## 4. Modelos de dados (rascunho, somente inferido do observado)"
if "#### `/integracoes/webhooks` (captura rede 2026-12-15)" not in t and m4 in t:
    b38 = r"""
#### `/integracoes/webhooks` (captura rede 2026-12-15)
[OBSERVADO] Screenshot: `screenshots/35-webhooks-top.png`, `screenshots/35-webhooks-bottom.png` (pagina curta; bottom igual ao top).
[OBSERVADO] UI (read-only): H1 "Webhooks"; subtitulo "Receba notificacoes em tempo real sobre eventos do seu bot"; CTA "Novo Webhook"; cards "WEBHOOKS ATIVOS=0", "FLUXOS MONITORADOS=0", "TOTAL ENVIADOS=0"; banner seguranca "Webhooks seguros enviam eventos para sua URL com assinatura HMAC-SHA256. Apenas URLs HTTPS sao aceitas. Webhooks sao desativados automaticamente apos 5 falhas consecutivas."; acordeao "Exemplo de Payload - Veja o que seu servidor ira receber" (colapsado; nao expandido); empty state "Nenhum webhook configurado" + CTA "Criar Webhook".
[OBSERVADO] Chamadas de API na carga:
- `GET /api/webhooks` -> 200 JSON `{success,data:{webhooks:[]}}` (lista vazia).
- `GET /api/webhooks/events` -> 200 JSON `{success,data:{samples:{...}}}`. Samples mascarados (PII/IDs sensiveis redigidos) incluem eventos: `user_joined`, `payment_created`, `payment_approved`, `payment_rejected`, `payment_expired`, `payment_refunded`, `payment_charged_back`, `user_left`. Envelope observado: `{event,timestamp,webhook_id,data}`; `data.customer` (id/telegram_id/nome/username/phone/email/is_vip conforme evento); `data.bot` (id,name,username); `data.flow` (id,name) em alguns; `data.transaction` (id,external_id,status,amount,currency,gateway,plan_name,type,payment_method,pix_code/qr_code/sales_code/created_at/paid_at conforme evento); `data.tracking` (utm_source/utm_medium/utm_campaign/utm_content/kwclid/kwai_pixel_id etc, mascarado). **Nenhuma URL de webhook real observada/copied.**
- `GET /api/workspace/options/flows` -> 200 `{success,data:{flows:[]}}`.
- `GET /api/workspace/options/checkouts` -> 200 `{success,data:{checkouts:[]}}`.
[NAO OBSERVADO] POST/PUT/DELETE/test de webhook (nao exercitado). Nenhum webhook existente na conta.
"""
    t=t.replace(m4, b38 + m4)
    print('3.8 inserted')
else:
    print('3.8 skip/already')

# --- 5.3 biolink (insert before 5.2)
m52 = "### 5.2 `/integracoes/checkout` (BLOCO 5, 2026-12-15)"
if "### 5.3 `/integracoes/biolink` (BLOCO 5, 2026-12-15)" not in t and m52 in t:
    b53 = r"""### 5.3 `/integracoes/biolink` (BLOCO 5, 2026-12-15)
[OBSERVADO] Header: H1 "Bio Link" + subtitulo "Crie paginas de bio personalizaveis com seus links".
[OBSERVADO] Acoes: botao "Criar Bio Link" (tambem no empty state).
[OBSERVADO] Empty state: "Nenhum Bio Link criado" + "Crie seu primeiro bio link para compartilhar seus links em um so lugar" + CTA.
[OBSERVADO] Nenhum formulario/lista visivel (estado vazio). Nenhum secret/key exposto.
[NAO OBSERVADO] Form de criacao/edicao (nao clicado para nao alterar estado).
[OBSERVADO] Screenshot: `screenshots/34-biolink-top.png`.

"""
    t=t.replace(m52, b53 + m52)
    print('5.3 inserted')
else:
    print('5.3 skip/already')

# --- reorder 5.4 to after 5.3 (it is currently before 5.2 and 5.3 was just inserted before 5.2 => sequence is 5.4,5.3,5.2; we want 5.3,5.2? no wait)
# Current after above: 5.1 ... 5.4 ... 5.3 ... 5.2. That's still odd. Better: move 5.4 to be after 5.2? Or just accept order.
# Easier: extract 5.4 block and reinsert after 5.3 block end (before 5.2) - but 5.3 was just inserted before 5.2, so 5.4 is before 5.3 now? Let's reason:
# Before this script: "5.1 ... \n### 5.4 ... \n### 5.2 ..."
# After inserting 5.3 before 5.2: "5.1 ... \n### 5.4 ... \n### 5.3 ... \n### 5.2 ..." 
# So order 5.1,5.4,5.3,5.2. Not ideal but content is there. I can fix by moving 5.4 after 5.2.
# Let's move 5.4 block to after 5.2's block (before "## 6. Estados de UI")
m6 = "\n## 6. Estados de UI (BLOCO 4)"
# extract 5.4 block
s54_start = "### 5.4 `/integracoes/webhooks` (BLOCO 5, 2026-12-15)"
s53_start = "### 5.3 `/integracoes/biolink` (BLOCO 5, 2026-12-15)"
if s54_start in t and s53_start in t:
    # find 5.4 block from its heading to just before 5.3 heading
    idx54 = t.find(s54_start)
    idx53 = t.find(s53_start)
    if idx54 != -1 and idx53 != -1 and idx54 < idx53:
        block54 = t[idx54:idx53]
        # remove it
        t2 = t[:idx54] + t[idx53:]
        # insert before ## 6
        if m6 in t2:
            t2 = t2.replace(m6, "\n" + block54 + m6)
            t = t2
            print('5.4 moved after 5.3/5.2 area')
        else:
            print('could not move 5.4 (no m6)')
    else:
        print('5.4 not before 5.3 or not found in expected order')
else:
    print('5.4/5.3 missing for reorder')

open(path,'w',encoding='utf-8').write(t)
print('ok')
