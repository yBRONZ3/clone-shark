import io
path=r"H:\Temp\opencode\clone-shark\SPEC.md"
t=open(path,'r',encoding='utf-8').read()

old = """## 5. Componentes/UI (observado)
[OBSERVADO] Layout: sidebar fixa esquerda + topbar sticky + conteúdo principal.
[OBSERVADO] Sidebar: logo "SB SharkBot", busca "Buscar atalho..." (`Ctrl K`), item de storage/plan (0% usado / 0B de 10 GB), menu hierárquico com seções (Home, Comunidade & Suporte, Finanças, Flow Builder, Gestor de Vendas, Ferramentas Extras, Integrações) e bloco "Administração".
[OBSERVADO] Dashboard: cards de métricas (Receita confirmada, Vendas, Taxa conversão, Receita gerada, Leads únicos, PIX gerados, Ticket médio, Reembolso) com filtros de período (Hoje, Ontem, 7 dias, 15 dias, 30 dias, Personalizar) e seletor de moeda (BRL).
[OBSERVADO] Tela /integracoes/gateways: heading "Gateways de Pagamento", blocos promo (Shark Wallet 2.0, Shark Global 2), "Sistema de Fallback Inteligente", busca de gateway, filtros (Todos, PIX, Cripto, Internacional, Em breve), cards de gateway (ativo/inativo/em breve) e botão "Adicionar conta" por gateway.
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
[NÃO OBSERVADO] Lista/tabela populada (conta sem perfis).
"""

new = """## 5. Componentes/UI (observado)
[OBSERVADO] Layout: sidebar fixa esquerda + topbar sticky + conteúdo principal.
[OBSERVADO] Sidebar: logo "SB SharkBot", busca "Buscar atalho..." (`Ctrl K`), item de storage/plan (0% usado / 0B de 10 GB), menu hierárquico com seções (Home, Comunidade & Suporte, Finanças, Flow Builder, Gestor de Vendas, Ferramentas Extras, Integrações) e bloco "Administração".
[OBSERVADO] Dashboard: cards de métricas (Receita confirmada, Vendas, Taxa conversão, Receita gerada, Leads únicos, PIX gerados, Ticket médio, Reembolso) com filtros de período (Hoje, Ontem, 7 dias, 15 dias, 30 dias, Personalizar) e seletor de moeda (BRL).
[OBSERVADO] Tela /integracoes/gateways: heading "Gateways de Pagamento", blocos promo (Shark Wallet 2.0, Shark Global 2), "Sistema de Fallback Inteligente", busca de gateway, filtros (Todos, PIX, Cripto, Internacional, Em breve), cards de gateway (ativo/inativo/em breve) e botão "Adicionar conta" por gateway.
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
[NÃO OBSERVADO] Lista/tabela populada (conta sem perfis).

### 5.2 `/integracoes/checkout` (BLOCO 5, 2026-12-15)
[OBSERVADO] H1: "Checkouts". Subtexto: "Seus checkouts já criados seguem funcionando até 31 de outubro de 2026".
[OBSERVADO] Banner de migração (accent amarelo/warning): "Criação de novos checkouts encerrada" + "O checkout agora é o SharkCheckout" + texto sobre criar conta em `sharkautomacoes.com`, taxa "4% + R$ 0,50 por venda aprovada, sem mensalidade, com área de membros e afiliados" + aviso de desligamento em 31/10/2026. CTA: "Criar conta no SharkCheckout" (link externo).
[OBSERVADO] 3 cards de resumo: "TOTAL DE VIEWS" = 0, "TOTAL DE VENDAS" = 0, "RECEITA TOTAL" = "R$ 0,00".
[OBSERVADO] Empty state: "Nenhum checkout" + "O checkout do SharkBot foi descontinuado e não aceita mais novas páginas. Crie os seus no SharkCheckout." + CTA "Ir para o SharkCheckout" (link).
[OBSERVADO] Nenhum formulário/botão de criação local de checkout visível (produto descontinuado para criação).
[NÃO OBSERVADO] Lista/detalhe de checkouts existentes (estado vazio).
[OBSERVADO] Endpoint adicional observado na rede desta rota: `GET /api/custom-domains` (200) retornando domínios customizados (mascarados) com campos de status/ssl/validação Cloudflare.
"""

if old not in t:
    # try to locate by markers
    start = t.find("## 5. Componentes/UI (observado)")
    end = t.find("## 6. Estados de UI (BLOCO 4)")
    if start == -1 or end == -1:
        print('NOT FOUND')
        raise SystemExit(1)
    t2 = t[:start] + new + "\n" + t[end:]
    open(path,'w',encoding='utf-8').write(t2)
    print('replaced-by-range')
else:
    t2 = t.replace(old, new, 1)
    open(path,'w',encoding='utf-8').write(t2)
    print('replaced-exact')