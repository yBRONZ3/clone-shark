import json, os
base=r'H:\Temp\opencode\clone-shark'
# traffic map
tm_path=base+'\\traffic-map.json'
tm=json.load(open(tm_path,'r',encoding='utf-8'))
existing=set((e.get('route'),e.get('method'),e.get('path'),e.get('status')) for e in tm['entries'])
new=[
  {"route":"/integracoes/roleta","method":"GET","path":"/integracoes/roleta","query":"","requestShape":None,"responseShape":None,"status":200,"source":"network-dump (roleta page)","notes":"[OBSERVADO] documento HTML da rota"},
  {"route":"/integracoes/roleta","method":"GET","path":"/api/roletas/","query":"","requestShape":None,"responseShape":{"success":"string(len=10) [redacted]","data":{"type":"array","items":"empty"}},"status":200,"source":"network-dump (roleta page)","notes":"[OBSERVADO] lista de roletas; resposta vazia nesta conta (data:[])"},
  {"route":"/integracoes/roleta","method":"POST","path":"/api/roletas/","query":"","requestShape":"[NAO OBSERVADO - botao Criar desabilitado; sem mutacao]","responseShape":"[NAO OBSERVADO]","status":None,"source":"ui inference (nao executado)","notes":"[INFERIDO] criacao de roleta (nome+slug). NAO executado."},
  {"route":"/integracoes/roleta","method":"GET","path":"/api/roletas/{id}","query":"","requestShape":None,"responseShape":"[NAO OBSERVADO]","status":None,"source":"ui inference (nao observado)","notes":"[INFERIDO] detalhe/edicao de roleta; nenhuma roleta criada para observar."},
]
added=0
for e in new:
    k=(e.get('route'),e.get('method'),e.get('path'),e.get('status'))
    if k in existing: continue
    tm['entries'].append(e); existing.add(k); added+=1
open(tm_path,'w',encoding='utf-8').write(json.dumps(tm,ensure_ascii=False,indent=2))
print('added',added,'total',len(tm['entries']))

# SPEC patches
path=base+'\\SPEC.md'
t=open(path,'r',encoding='utf-8').read()

old = "[OBSERVADO] Nesta sessao (bloco 5, read-only): `/integracoes/trackeamento`, `/integracoes/checkout`, `/integracoes/biolink`, `/integracoes/webhooks` capturados (screenshot top/bottom + UI + rede, dumps mascarados). Demais pendentes nesta passada: `/integracoes/roleta`, `/integracoes/api`, `/disparador`."
new = "[OBSERVADO] Nesta sessao (bloco 5, read-only): `/integracoes/trackeamento`, `/integracoes/checkout`, `/integracoes/biolink`, `/integracoes/webhooks`, `/integracoes/roleta` capturados (screenshot top/bottom + UI + rede, dumps mascarados). Demais pendentes nesta passada: `/integracoes/api`, `/disparador`."
if old in t:
    t=t.replace(old,new); print('2.3 patched')
else:
    print('2.3 NOT FOUND')

old = "- `/integracoes/roleta`: [NAO OBSERVADO] nesta sessao (pendente)."
new = """- `/integracoes/roleta`: [OBSERVADO] H1 "Roleta Hot"; subtitulo "Crie roletas gamificadas para engajar seus leads"; form inline "Nova Roleta" com inputs placeholder "Nome da roleta" e "slug-unico" (sem labels visiveis), botao "Criar" desabilitado no estado inicial; empty state "Nenhuma roleta criada ainda"; sem botoes de teste/girar visiveis. Screenshots: `screenshots/36-roleta-top.png`, `screenshots/36-roleta-bottom.png`. UI: `roleta-ui.json`."""
if old in t:
    t=t.replace(old,new); print('3.x list patched')
else:
    print('3.x list NOT FOUND')

# add 3.9 and 5.5 before ## 4. Modelos de dados
marker = "## 4. Modelos de dados (rascunho, somente inferido do observado)"
section = r"""
### 3.9 `/api/roletas/` (BLOCO 5 - /integracoes/roleta)
[OBSERVADO] `GET /api/roletas/` (200, `application/json; charset=utf-8`).
- Request: sem body/query.
- Response shape: `{ success: string, data: array(empty) }`.
- Exemplo mascarado: `{"success":"[redacted]","data":[]}`.
- [INFERIDO] endpoint usa trailing slash (`/api/roletas/`).
- [NAO OBSERVADO] schema de item de roleta (lista vazia), criacao/edicao/teste de giro (nao executado; botao Criar desabilitado / sem roleta).

### 5.5 `/integracoes/roleta` (BLOCO 5, 2026-12-15)
[OBSERVADO] Header: H1 "Roleta Hot" + "Crie roletas gamificadas para engajar seus leads".
[OBSERVADO] Form inline "Nova Roleta": input texto placeholder "Nome da roleta" + input texto placeholder "slug-unico"; botao "Criar" desabilitado no estado inicial.
[OBSERVADO] Empty state: "Nenhuma roleta criada ainda".
[OBSERVADO] Sem tabela/lista de roletas (estado vazio). Sem botoes de teste/girar visiveis.
[NAO OBSERVADO] Configuracao de premios/cores/probabilidades/fluxo vinculado (requer criar/abrir roleta; nao executado).
[NAO OBSERVADO] Endpoint de teste/spin (nao exposto na UI vazia; proibido testar).
Screenshots: `screenshots/36-roleta-top.png`, `screenshots/36-roleta-bottom.png`. Dump: `roleta-network.json` (mascarado). UI: `roleta-ui.json`.
"""
if '### 3.9 `/api/roletas/`' not in t:
    if marker in t:
        t=t.replace(marker, section + marker, 1); print('3.9/5.5 inserted')
    else:
        print('marker not found')
else:
    print('3.9 already')

# section 8
old8 = "- [PENDENTE] BLOCO 5: auditar rotas restantes `/integracoes/webhooks`, `/integracoes/roleta`, `/integracoes/api`, `/disparador` (com restricoes de seguranca; sem revelar chave API, sem teste de roleta, sem enviar disparo)."
new8 = "- [PENDENTE] BLOCO 5 (restante): `/integracoes/api` (NAO revelar chave), `/disparador` (NAO enviar/disparar). Capturados nesta passada: `/integracoes/trackeamento`, `/integracoes/checkout`, `/integracoes/biolink`, `/integracoes/webhooks`, `/integracoes/roleta`."
if old8 in t:
    t=t.replace(old8,new8); print('8 patched')
else:
    # try to patch by generic line
    lines=t.splitlines()
    for i,l in enumerate(lines):
        if l.startswith('- [PENDENTE] BLOCO 5'):
            lines[i]=new8; t='\n'.join(lines) + ('\n' if t.endswith('\n') else ''); print('8 patched by line'); break
    else:
        print('8 not found')

# screenshots line
old_sc = "- Integrações (BLOCO 5): `32-trackeamento-top.png`, `33-checkout-top.png`, `34-biolink-top.png`, `35-webhooks-top.png`, `35-webhooks-bottom.png`."
new_sc = "- Integrações (BLOCO 5): `32-trackeamento-top.png`, `33-checkout-top.png`, `34-biolink-top.png`, `35-webhooks-top.png`, `35-webhooks-bottom.png`, `36-roleta-top.png`, `36-roleta-bottom.png`."
if old_sc in t:
    t=t.replace(old_sc,new_sc); print('screenshots patched')
else:
    print('screenshots not found')

open(path,'w',encoding='utf-8').write(t)
print('ok')
