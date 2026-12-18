import io, os
path = r"H:\Temp\opencode\clone-shark\SPEC.md"
t = open(path,'r',encoding='utf-8').read()
old = "## 5. Componentes/UI (observado)"
if old not in t:
    print('NOT FOUND')
    raise SystemExit(1)
if '### 5.1 `/integracoes/trackeamento`' in t:
    print('ALREADY')
    raise SystemExit(0)
new = """## 5. Componentes/UI (observado)

### 5.1 `/integracoes/trackeamento` (BLOCO 5, read-only)
- [OBSERVADO] H1: `Trackeamento`. Subtexto: `Gerencie perfis de rastreamento e vincule aos seus fluxos`.
- [OBSERVADO] Acoes topo: `Sincronizar` (button), `Novo Perfil` (button).
- [OBSERVADO] Cards de resumo: `PERFIS ATIVOS` = 0, `FLUXOS RASTREADOS` = 0, `TOTAL DE EVENTOS` = 0.
- [OBSERVADO] Bloco informativo: "Perfis de Trackeamento permitem configurar seu Facebook Pixel, TikTok Events API e UTMify uma vez e reutilizar em múltiplos fluxos."
- [OBSERVADO] Empty state: `Nenhum perfil criado` + "Crie seu primeiro perfil de trackeamento para começar a rastrear conversões" + CTA `Criar Perfil`.
- [OBSERVADO] Nenhum formulario/modal aberto (somente leitura; nao clicado em criar/sincronizar).
- [NAO OBSERVADO] Campos do modal de criacao/edicao de perfil (nao aberto).
- [NAO OBSERVADO] Estrutura de tabela/lista quando houver perfis (estado vazio).
- [OBSERVADO] Sidebar global presente (nao reinspecionada)."""
t2 = t.replace(old, new, 1)
if t2 == t:
    print('NO CHANGE')
    raise SystemExit(2)
open(path,'w',encoding='utf-8').write(t2)
print('fixed')