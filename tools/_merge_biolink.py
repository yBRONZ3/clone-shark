import json

base=r'H:\Temp\opencode\clone-shark'
tm=json.load(open(base+'\\traffic-map.json','r',encoding='utf-8'))
existing=set((e.get('route'),e.get('method'),e.get('path'),e.get('status'),e.get('source')) for e in tm['entries'])
new=[
  {"route":"/integracoes/biolink","method":"GET","path":"/api/biolinks","query":"","requestShape":None,"responseShape":{"data":{"type":"array","items":"empty"},"success":"string(len=10)"},"status":200,"source":"biolink-network.json","notes":"[OBSERVADO] lista de biolinks (vazia)."},
  {"route":"/integracoes/biolink","method":"GET","path":"/api/custom-domains","query":"","requestShape":None,"responseShape":{"domains":{"type":"array","len":4,"items_keys":["_id","ownerId","domain","cloudflareHostnameId","status","sslStatus","validationMethod","validationTarget","validationErrors","isGlobal","createdAt","updatedAt","verifiedAt"]},"fallbackOrigin":"string","isConfigured":"string","success":"string"},"status":200,"source":"biolink-network.json","notes":"[OBSERVADO] dominios customizados; valores mascarados nos dumps."},
  {"route":"/integracoes/biolink","method":"GET","path":"/api/conversas/resumo","query":"","requestShape":None,"responseShape":{"success":"boolean","data":{"novas":"array","esperando":"string(number-like)","maisAntigaEm":"null|string","naoLidas":"string(number-like)"}},"status":200,"source":"biolink-network.json","notes":"[OBSERVADO] polling global."},
  {"route":"/integracoes/biolink","method":"GET","path":"/api/suporte/novidade","query":"","requestShape":None,"responseShape":None,"status":200,"source":"biolink-network.json","notes":"[OBSERVADO] presente (shape nao extraido)."},
  {"route":"/integracoes/biolink","method":"GET","path":"/api/notifications","query":"limit=50","requestShape":None,"responseShape":None,"status":200,"source":"biolink-network.json","notes":"[OBSERVADO] global."},
  {"route":"/integracoes/biolink","method":"GET","path":"/api/auth/me","query":"_v=4","requestShape":None,"responseShape":None,"status":200,"source":"biolink-network.json","notes":"[OBSERVADO] auth."}
]
added=0
for e in new:
    k=(e.get('route'),e.get('method'),e.get('path'),e.get('status'),e.get('source'))
    if k in existing: continue
    existing.add(k); tm['entries'].append(e); added+=1
open(base+'\\traffic-map.json','w',encoding='utf-8').write(json.dumps(tm,ensure_ascii=False,indent=2))
print('added',added,'total',len(tm['entries']))

# patch spec 2.3 and 8
path=base+'\\SPEC.md'
t=open(path,'r',encoding='utf-8').read()
old = "[OBSERVADO] Nesta sess" + "\xe3" + "o (bloco 5, read-only): `/integracoes/trackeamento` capturado (screenshot top + UI + rede). Demais da lista do bloco 5: `/integracoes/checkout`, `/integracoes/biolink`, `/integracoes/webhooks`, `/integracoes/roleta`, `/integracoes/api`, `/disparador` " + "\u2013" + " pendentes nesta passada (ver relat" + "\xf3" + "rio final)."
# try to locate by prefix
import re
m = re.search(r'\[OBSERVADO\] Nesta sess.o \(bloco 5, read-only\): `/integracoes/trackeamento`.*?pendentes nesta passada \(ver relat.rio final\)\.', t, re.S)
if m:
    t=t[:m.start()] + "[OBSERVADO] Nesta sessao (bloco 5, read-only): `/integracoes/trackeamento`, `/integracoes/checkout`, `/integracoes/biolink` capturados (screenshot top + UI + rede, dumps mascarados). Demais pendentes nesta passada: `/integracoes/webhooks`, `/integracoes/roleta`, `/integracoes/api`, `/disparador`." + t[m.end():]
    print('patched 2.3')
else:
    print('2.3 not found')

# add block 5.3
marker = """[OBSERVADO] Acoes: nenhum botao/header action alem do CTA "Criar conta no SharkCheckout" (link externo https://sharkautomacoes.com/).
[OBSERVADO] Cards/metricas: "0 TOTAL DE VIEWS", "0 TOTAL DE VENDAS", "R$ 0,00 RECEITA TOTAL".
[OBSERVADO] Estado vazio: "Nenhum checkout" + "O checkout do SharkBot foi descontinuado..." + CTA "Ir para o SharkCheckout" (link externo).
[NAO OBSERVADO] Fluxo de criacao/edicao (produto descontinuado; nenhum controle de criacao na UI).
[OBSERVADO] Screenshot: `screenshots/33-checkout-top.png`."""
# handle possible encoding variations by searching for the key line
idx = t.find('screenshots/33-checkout-top.png')
if idx!=-1:
    # find end of that line
    end = t.find('\n', idx)
    block = """

### 5.3 `/integracoes/biolink` (BLOCO 5, 2026-12-15)
[OBSERVADO] Header: H1 "Bio Link" + subtitulo "Crie paginas de bio personalizaveis com seus links".
[OBSERVADO] Acoes: botao "Criar Bio Link" (header) e CTA "Criar Bio Link" no estado vazio.
[OBSERVADO] Estado vazio: "Nenhum Bio Link criado" + "Crie seu primeiro bio link para compartilhar seus links em um so lugar".
[OBSERVADO] Inputs/tabela/dialogs: nenhum visivel no estado vazio.
[OBSERVADO] Endpoints na carga: `GET /api/biolinks` (200; `{data:[], success}`), `GET /api/custom-domains` (200; 4 dominios com campos _id/ownerId/domain/cloudflareHostnameId/status/sslStatus/validationMethod/validationTarget/validationErrors/isGlobal/createdAt/updatedAt/verifiedAt; valores mascarados nos dumps), mais polling global (`/api/conversas/resumo`, `/api/suporte/novidade`, `/api/notifications`, `/api/auth/me`, `/api/team/workspaces`, `/api/awards`, `/api/pendencias/resumo`).
[NAO OBSERVADO] Fluxo de criacao/edicao/preview do bio link (nao clicado; exigiria acao de escrita/estado).
[OBSERVADO] Screenshot: `screenshots/34-biolink-top.png`."""
    if '### 5.3' not in t:
        t = t[:end] + block + t[end:]
        print('added 5.3')
    else:
        print('5.3 exists')
else:
    print('marker not found')

# patch 8
old8 = "- [PARCIAL] BLOCO 5: `/integracoes/trackeamento` e `/integracoes/checkout` capturados (UI+screenshot+rede). Restantes pendentes: `/integracoes/biolink`, `/integracoes/webhooks`, `/integracoes/roleta`, `/integracoes/api`, `/disparador` (revisitar com captura de rede completa)."
new8 = "- [PARCIAL] BLOCO 5: `/integracoes/trackeamento`, `/integracoes/checkout`, `/integracoes/biolink` capturados (UI+screenshot+rede, dumps mascarados). Restantes pendentes: `/integracoes/webhooks`, `/integracoes/roleta`, `/integracoes/api`, `/disparador` (revisitar com captura de rede completa; nao executar acoes de escrita/disparo/revelacao)."
if old8 in t:
    t=t.replace(old8,new8); print('patched 8')
else:
    # try fuzzy
    m2=re.search(r'- \[PARCIAL\] BLOCO 5:.*?Restantes pendentes:.*?revelacao\)\.', t, re.S)
    if m2:
        t=t[:m2.start()]+new8+t[m2.end():]; print('patched 8 fuzzy')
    else:
        print('8 not found')

open(path,'w',encoding='utf-8').write(t)
print('ok')
