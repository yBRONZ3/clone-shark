import json

path=r'H:\Temp\opencode\clone-shark\SPEC.md'
t=open(path,'r',encoding='utf-8').read()

# screenshot
lines=t.split('\n')
for i,l in enumerate(lines):
    if '29-disparador-top.png' in l and l.strip().startswith('- Disparador:'):
        if '32-trackeamento' not in t:
            lines.insert(i+1, '- Trackeamento: `32-trackeamento-top.png` (BLOCO 5, 2026-12-15)')
            lines.insert(i+2, '- Checkout: `33-checkout-top.png` (BLOCO 5, 2026-12-15)')
            lines.insert(i+3, '- BioLink: `34-biolink-top.png` (BLOCO 5, 2026-12-15)')
            print('screenshots fixed')
        else:
            print('already there')
        break
else:
    print('not found')
t='\n'.join(lines)

# add 3.6/3.7 before '## 4. Modelos de dados'
api_block = r'''
### 3.6 `/api/checkouts` (BLOCO 5 - /integracoes/checkout)
[OBSERVADO] `GET /api/checkouts` -> 200 `application/json; charset=utf-8`.
- Shape: `{ success, data: { checkouts: [], checkoutFolders: null, pagination: { page, limit, total, pages } } }` (valores mascarados no dump; tipos observados).
- Exemplo mascarado: `{"success":"[redacted]","data":{"checkouts":[],"checkoutFolders":null,"pagination":{"page":1,"limit":50,"total":"[redacted]","pages":"[redacted]"}}}`.
[OBSERVADO] `GET /api/custom-domains` -> 200.
- Shape: `{ success, isConfigured, fallbackOrigin, domains: [{ _id, ownerId, domain, cloudflareHostnameId, status, sslStatus, validationMethod, validationTarget, validationErrors, isGlobal, createdAt, updatedAt, verifiedAt? }] }`.
- Observacao: dominios sao dados de conta (PII/config) - valores mascarados/redigidos nos dumps persistidos (nomes de dominio substituidos por `[REDACTED:domain]`).
- Exemplo mascarado: 4 dominios com campos estruturais observados; `domain` mascarado.

### 3.7 `/api/biolinks` (BLOCO 5 - /integracoes/biolink)
[OBSERVADO] `GET /api/biolinks` -> 200 `application/json; charset=utf-8`.
- Shape: `{ data: [], success }` (vazio neste estado).
- Exemplo mascarado: `{"data":[],"success":"[redacted]"}`.
[OBSERVADO] `GET /api/custom-domains` tambem chamado nesta rota (mesmo shape de 3.6).
'''
if '### 3.6 `/api/checkouts`' not in t:
    marker = '\n## 4. Modelos de dados'
    if marker in t:
        t=t.replace(marker, api_block + marker, 1)
        print('3.6/3.7 added')
    else:
        print('modelos marker not found')
else:
    print('3.6 already')

# add 5.2/5.3 before ## 6
ui2 = r'''
### 5.2 `/integracoes/checkout` (BLOCO 5, 2026-12-15)
[OBSERVADO] Header: H1 "Checkouts" + subtitulo "Seus checkouts ja criados seguem funcionando ate 31 de outubro de 2026".
[OBSERVADO] Banner de migracao para SharkCheckout:
  - titulo: "Criacao de novos checkouts encerrada" / "O checkout agora e o SharkCheckout"
  - CTA: "Criar conta no SharkCheckout" (link externo https://www.sharkautomacoes.com/checkout, target _blank) [OBSERVADO no DOM]
  - texto: taxa "4% + R$ 0,50 por venda aprovada, sem mensalidade, com area de membros e afiliados"; aviso de descontinuacao ate 31/10/2026.
[OBSERVADO] Cards de metricas (3): "0 TOTAL DE VIEWS", "0 TOTAL DE VENDAS", "R$ 0,00 RECEITA TOTAL".
[OBSERVADO] Estado vazio: "Nenhum checkout" / "O checkout do SharkBot foi descontinuado e nao aceita mais novas paginas. Crie os seus no SharkCheckout." + CTA "Ir para o SharkCheckout" (link externo).
[OBSERVADO] Nao observados nesta rota: formulario de criacao de checkout, tabela/lista populada, filtros/busca (possivelmente por estado vazio/descontinuado). [NAO OBSERVADO]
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
        t=t.replace(marker, ui2 + marker, 1)
        print('5.2/5.3 added')
    else:
        print('6 marker missing')
else:
    print('5.2 already')

open(path,'w',encoding='utf-8').write(t)
print('saved')
