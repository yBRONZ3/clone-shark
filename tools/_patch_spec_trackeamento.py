path='SPEC.md'
t=open(path,'r',encoding='utf-8').read()

old = """### 2.3 Rotas faltantes solicitadas (status)
[OBSERVADO] Faltavam capturas detalhadas para: `/disparador`, `/conexoes`, `/integracoes/gateways`, `/integracoes/trackeamento`, `/integracoes/checkout`, `/integracoes/biolink`, `/integracoes/webhooks`, `/integracoes/roleta`, `/integracoes/api`.
[OBSERVADO] Nesta sessão: `/disparador` aberto e capturado parcialmente (top + inspeção de estrutura/abas). Demais rotas: **pendentes de captura nesta sessão** (ver relatório final)."""

if old not in t:
    start = t.find('### 2.3 Rotas faltantes solicitadas (status)')
    end = t.find('\n## 3. API / endpoints (observado)')
    if start!=-1 and end!=-1:
        old = t[start:end]
    else:
        raise SystemExit('not found')
new = """### 2.3 Rotas faltantes solicitadas (status)
[OBSERVADO] Faltavam capturas detalhadas para: `/disparador`, `/conexoes`, `/integracoes/gateways`, `/integracoes/trackeamento`, `/integracoes/checkout`, `/integracoes/biolink`, `/integracoes/webhooks`, `/integracoes/roleta`, `/integracoes/api`.
[OBSERVADO] Nesta sessão (bloco 5, read-only): `/integracoes/trackeamento` capturado (screenshot top + UI + rede). Demais da lista do bloco 5: `/integracoes/checkout`, `/integracoes/biolink`, `/integracoes/webhooks`, `/integracoes/roleta`, `/integracoes/api`, `/disparador` — pendentes nesta passada (ver relatório final).
[OBSERVADO] `/disparador` já tinha captura parcial anterior (top + inspeção de estrutura/abas)."""
assert old in t
t=t.replace(old,new)

old2 = """### 3.3 Padrões inferidos (marcar como inferência)"""
if old2 not in t:
    idx=t.find('### 3.3 Padr')
    if idx==-1: raise SystemExit('3.3 not found')
    old2 = t[idx:t.find('\n## 4. Modelos de dados', idx)]
new2 = """### 3.3 Padrões inferidos (marcar como inferência)
[INFERIDO] Endpoints seguem padrão REST sob `/api/*`, JSON, autenticação por sessão/cookie (cookies presentes na captura; valores mascarados).
[INFERIDO] Paginação usa `{ page, limit, total, pages }` em alguns recursos (observado em `/api/flows` e `/api/checkouts`).
[INFERIDO] Envelope comum `{ success, data }` ou `{ success, ... }`.

### 3.4 Capturas de rede — BLOCO 5 (por rota)
#### `/integracoes/trackeamento` (capturado 2026-12-15)
[OBSERVADO] `GET /api/tracking-profiles` → 200 JSON. Shape observado: `{ profiles: null, success: string }` (valores escalares mascarados pela camada de captura; `profiles` estava `null` nesta conta). Estrutura interna de um profile **[NÃO OBSERVADO]** (sem itens).
[OBSERVADO] `GET /api/flows` → 200 JSON. Shape: `{ data: { pagination: {pages:string(mascarado), page:number, limit:number, total:string(mascarado)}, flows: array(empty), flowFolders: null, maxFlows: number }, success: string(mascarado) }`.
[OBSERVADO] `GET /api/checkouts` → 200 JSON. Shape: `{ success: string(mascarado), data: { checkoutFolders: null, pagination: {page:number,limit:number,total:string(mascarado),pages:string(mascarado)}, checkouts: array(empty) } }`.
[OBSERVADO] Também chamadas globais na carga: `/api/auth/me?_v=4`, `/api/team/workspaces`, `/api/awards`, `/api/notifications?limit=50`, `/api/auth/accounts`, `/api/pendencias/resumo`, `/api/avisos/pendentes`, `/api/users/personalization`, `/api/conversas/resumo`, `/api/suporte/novidade`, manifest PWA.
[NÃO OBSERVADO] Criação/edição/sincronização de perfil (ações mutantes não executadas). Schema de campos do formulário de perfil (modal não aberto).

"""
t=t.replace(old2, new2)

old5 = """## 5. Componentes/UI (observado)
[OBSERVADO] Layout: sidebar fixa esquerda + topbar sticky + conteúdo principal.
[OBSERVADO] Sidebar: logo \"SB SharkBot\", busca \"Buscar atalho...\" (`Ctrl K`), item de storage/plan (0% usado / 0B de 10 GB), menu hierárquico com seções (Home, Comunidade & Suporte, Operação, Mensagens, Integrações), rodapé com \"Central de Ajuda\" e \"Suporte\".
[OBSERVADO] Dashboard: cards de métricas (Receita confirmada, Vendas, Taxa conversão, Receita gerada, Leads únicos, PIX gerados, Ticket médio, Reembolso) com filtros de período (Hoje/Ontem/7d/30d/Todo período) e seletor \"Todas as plataformas\"; gráfico \"Receita e vendas\" (Recharts); \"Atividade Recente\" (vazio).
[OBSERVADO] Tela /integracoes/gateways: heading \"Gateways de Pagamento\", blocos promo (Shark Wallet 2.0, Shark Global 2), \"Sistema de Fallback Inteligente\", busca de gateway, filtro \"Ver todos\", categorias Brasil/Internacional/Latam/Cripto, cards de gateway com botões \"Configurar ...\", badges \"Em breve\".
[OBSERVADO] Modais/dialogs vistos: \"Monte sua máquina de vendas\" (dashboard, onboarding), \"Adicionar membro\" (equipe), \"Editar Funil de Vendas\" (fluxos).
[OBSERVADO] Chat interno: botão flutuante (canto inferior direito) abre widget \"Mensagens\".
[OBSERVADO] Toaster/alert region presente (`region \"Notifications alt+T\"`)."""
if old5 not in t:
    s = t.find('## 5. Componentes/UI (observado)')
    e = t.find('\n## 6. Estados de UI', s)
    if s==-1 or e==-1: raise SystemExit('sec5 not found')
    old5 = t[s:e]
new5 = """## 5. Componentes/UI (observado)
[OBSERVADO] Layout: sidebar fixa esquerda + topbar sticky + conteúdo principal.
[OBSERVADO] Sidebar: logo "SB SharkBot", busca "Buscar atalho..." (`Ctrl K`), item de storage/plan (0% usado / 0B de 10 GB), menu hierárquico com seções (Home, Comunidade & Suporte, Operação, Mensagens, Integrações), rodapé com "Central de Ajuda" e "Suporte".
[OBSERVADO] Dashboard: cards de métricas (Receita confirmada, Vendas, Taxa conversão, Receita gerada, Leads únicos, PIX gerados, Ticket médio, Reembolso) com filtros de período (Hoje/Ontem/7d/30d/Todo período) e seletor "Todas as plataformas"; gráfico "Receita e vendas" (Recharts); "Atividade Recente" (vazio).
[OBSERVADO] Tela /integracoes/gateways: heading "Gateways de Pagamento", blocos promo (Shark Wallet 2.0, Shark Global 2), "Sistema de Fallback Inteligente", busca de gateway, filtro "Ver todos", categorias Brasil/Internacional/Latam/Cripto, cards de gateway com botões "Configurar ...", badges "Em breve".
[OBSERVADO] Modais/dialogs vistos: "Monte sua máquina de vendas" (dashboard, onboarding), "Adicionar membro" (equipe), "Editar Funil de Vendas" (fluxos).
[OBSERVADO] Chat interno: botão flutuante (canto inferior direito) abre widget "Mensagens".
[OBSERVADO] Toaster/alert region presente (`region "Notifications alt+T"`).

### 5.1 `/integracoes/trackeamento` (BLOCO 5, 2026-12-15)
[OBSERVADO] Header: H1 "Trackeamento" + subtítulo "Gerencie perfis de rastreamento e vincule aos seus fluxos".
[OBSERVADO] Ações no header: botão "Sincronizar", botão "Novo Perfil" (nenhuma ação executada).
[OBSERVADO] 3 cards de métrica: "PERFIS ATIVOS" (0), "FLUXOS RASTREADOS" (0), "TOTAL DE EVENTOS" (0).
[OBSERVADO] Card informativo: "Perfis de Trackeamento permitem configurar seu Facebook Pixel, TikTok Events API e UTMify uma vez e reutilizar em múltiplos fluxos."
[OBSERVADO] Empty state: ícone + "Nenhum perfil criado" + "Crie seu primeiro perfil de trackeamento para começar a rastrear conversões" + CTA "Criar Perfil".
[NÃO OBSERVADO] Modal/form de criação de perfil (não clicado; read-only). Campos do perfil (Pixel/UTMify/TikTok/etc.) não confirmados visualmente.
[NÃO OBSERVADO] Lista/tabela populada (conta sem perfis)."""
t=t.replace(old5, new5)

old8 = """- [PENDENTE] BLOCO 5: auditar rotas restantes `/integracoes/trackeamento`, `/integracoes/checkout`, `/integracoes/biolink`, `/integracoes/webhooks`, `/integracoes/roleta`, `/integracoes/api`, `/disparador` (com restrições de segurança)."""
if old8 in t:
    t=t.replace(old8, """- [PARCIAL] BLOCO 5: `/integracoes/trackeamento` capturado (UI+screenshot+rede). Restantes pendentes: `/integracoes/checkout`, `/integracoes/biolink`, `/integracoes/webhooks`, `/integracoes/roleta`, `/integracoes/api`, `/disparador` (revisitar com captura de rede completa).""")

open(path,'w',encoding='utf-8').write(t)
print('ok')
