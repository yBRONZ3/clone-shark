import json, io

path=r'H:\Temp\opencode\clone-shark\SPEC.md'
t=open(path,'r',encoding='utf-8').read()

# 1) add screenshots 32/33/34
old = """- Disparador: `29-disparador-top.png` (+ bottom nesta sess�o; ver se��o 7/estado)"""
new = old + """
- Trackeamento: `32-trackeamento-top.png` (BLOCO 5, 2026-12-15)
- Checkout: `33-checkout-top.png` (BLOCO 5, 2026-12-15)
- BioLink: `34-biolink-top.png` (BLOCO 5, 2026-12-15)"""
if old not in t:
    print('SCREENSHOT LINE NOT FOUND')
else:
    t=t.replace(old,new)
    print('screenshots patched')

# 2) insert 5.2 and 5.3 after 5.1 block end marker (before '## 6.')
ui2 = r'''
### 5.2 `/integracoes/checkout` (BLOCO 5, 2026-12-15)
[OBSERVADO] Header: H1 "Checkouts" + subtitulo "Seus checkouts ja criados seguem funcionando ate 31 de outubro de 2026".
[OBSERVADO] Banner de migracao para SharkCheckout:
  - titulo: "Criacao de novos checkouts encerrada" / "O checkout agora e o SharkCheckout"
  - CTA: "Criar conta no SharkCheckout" (link externo para https://www.sharkautomacoes.com/checkout, target _blank) [OBSERVADO no DOM]
  - texto: taxa "4% + R$ 0,50 por venda aprovada, sem mensalidade, com area de membros e afiliados"; aviso de descontinuacao ate 31/10/2026.
[OBSERVADO] Cards de metricas (3): "0 TOTAL DE VIEWS", "0 TOTAL DE VENDAS", "R$ 0,00 RECEITA TOTAL".
[OBSERVADO] Estado vazio: "Nenhum checkout" / "O checkout do SharkBot foi descontinuado e nao aceita mais novas paginas. Crie os seus no SharkCheckout." + CTA "Ir para o SharkCheckout" (link externo).
[OBSERVADO] Nao observados nesta rota: formulario de criacao de checkout, tabela de checkouts populada, filtros/busca (possivelmente porque vazio/descontinuado). [NAO OBSERVADO]
[OBSERVADO] Screenshot: `screenshots/33-checkout-top.png`.

### 5.3 `/integracoes/biolink` (BLOCO 5, 2026-12-15)
[OBSERVADO] Header: H1 "Bio Link" + subtitulo "Crie paginas de bio personalizaveis com seus links".
[OBSERVADO] Acao: botao "Criar Bio Link" (header) e CTA "Criar Bio Link" no estado vazio.
[OBSERVADO] Estado vazio: "Nenhum Bio Link criado" / "Crie seu primeiro bio link para compartilhar seus links em um so lugar".
[OBSERVADO] Nao observados: editor de biolink, lista populada, preview, campos de formulario (requer clique "Criar Bio Link" que pode alterar estado; NAO EXECUTADO). [NAO OBSERVADO]
[OBSERVADO] Screenshot: `screenshots/34-biolink-top.png`.
'''
if '### 5.2 `/integracoes/checkout`' not in t:
    marker = '\n## 6. Estados de UI (BLOCO 4)'
    if marker in t:
        t=t.replace(marker, ui2 + marker)
        print('5.2/5.3 inserted')
    else:
        print('MARKER 6 NOT FOUND')
else:
    print('5.2 already present')

# 3) add API notes for checkout/biolink
api_block = r'''
### 3.6 `/api/checkouts` (BLOCO 5 - /integracoes/checkout)
[OBSERVADO] `GET /api/checkouts` -> 200 `application/json; charset=utf-8`.
- Shape: `{ success, data: { checkouts: [], checkoutFolders: null, pagination: { page, limit, total, pages } } }` (valores mascarados no dump; tipos observados).
- Exemplo mascarado: `{"success":"[redacted]","data":{"checkouts":[],"checkoutFolders":null,"pagination":{"page":1,"limit":50,"total":"[redacted]","pages":"[redacted]"}}}`.
[OBSERVADO] `GET /api/custom-domains` -> 200.
- Shape: `{ success, isConfigured, fallbackOrigin, domains: [{ _id, ownerId, domain, cloudflareHostnameId, status, sslStatus, validationMethod, validationTarget, validationErrors, isGlobal, createdAt, updatedAt, verifiedAt? }] }`.
- Observacao: dominios sao dados de conta (PII de config) - valores mascarados/redigidos nos dumps persistidos.
- Exemplo mascarado: dominios presentes (count=4) com campos estruturais observados; nomes de dominio mascarados como `[REDACTED:domain]`.

### 3.7 `/api/biolinks` (BLOCO 5 - /integracoes/biolink)
[OBSERVADO] `GET /api/biolinks` -> 200 `application/json; charset=utf-8`.
- Shape: `{ data: [], success }` (vazio neste estado).
- Exemplo mascarado: `{"data":[],"success":"[redacted]"}`.
[OBSERVADO] `GET /api/custom-domains` tambem chamado nesta rota (mesmo shape de 3.6).
'''
if '### 3.6 `/api/checkouts`' not in t:
    m='### 3.4 `/api/team/invites` e `/api/team/permissions` (BLOCO 2)'
    if m in t:
        # insert after 3.5 block - find 3.5
        m2 = '### 3.5 `/api/tracking-profiles` (BLOCO 5 - /integracoes/trackeamento)'
        if m2 in t:
            # insert after 3.5 content (before 3.6 other endpoints? or before section 4)
            # find next ### 3.6 or ## 4
            idx = t.find(m2)
            # find next section header after idx
            next_idx = t.find('\n### 3.6 ', idx)
            if next_idx == -1:
                next_idx = t.find('\n## 4. Modelos de dados', idx)
            if next_idx != -1:
                t = t[:next_idx] + api_block + t[next_idx:]
                print('3.6/3.7 inserted')
            else:
                print('could not find insert point for 3.6')
        else:
            print('3.5 not found')
    else:
        print('3.4 not found')
else:
    print('3.6 already present')

# 4) fix section 8
old8 = """- [PARCIAL] BLOCO 5: `/integracoes/trackeamento` capturado (UI+screenshot+rede). Restantes pendentes: `/integracoes/checkout`, `/integracoes/biolink`, `/integracoes/webhooks`, `/integracoes/roleta`, `/integracoes/api`, `/disparador` (revisitar com captura de rede completa)."""
new8 = """- [PARCIAL] BLOCO 5: `/integracoes/trackeamento`, `/integracoes/checkout`, `/integracoes/biolink` capturados (UI+screenshot+rede, dumps mascarados). Restantes pendentes: `/integracoes/webhooks`, `/integracoes/roleta`, `/integracoes/api`, `/disparador` (revisitar com captura de rede completa; nao executar acoes que alterem estado)."""
if old8 in t:
    t=t.replace(old8,new8)
    print('8 patched')
else:
    # try alternate
    if '/integracoes/biolink` capturados' in t and 'BLOCO 5:' in t:
        print('8 maybe already patched')
    else:
        print('8 NOT FOUND')

open(path,'w',encoding='utf-8').write(t)
print('done')
