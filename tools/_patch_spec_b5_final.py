import json
from pathlib import Path
p = Path(r'H:\Temp\opencode\clone-shark\SPEC.md')
s = p.read_text(encoding='utf-8', errors='replace')
changes = 0

old = """[OBSERVADO] Nesta sessao (bloco 5, read-only): `/integracoes/trackeamento`, `/integracoes/checkout`, `/integracoes/biolink`, `/integracoes/webhooks`, `/integracoes/roleta` capturados (screenshot top/bottom + UI + rede, dumps mascarados). Demais pendentes nesta passada: `/integracoes/api`, `/disparador`."""
new = """[OBSERVADO] Nesta sessao (bloco 5, read-only): `/integracoes/trackeamento`, `/integracoes/checkout`, `/integracoes/biolink`, `/integracoes/webhooks`, `/integracoes/roleta`, `/integracoes/api` e `/disparador` capturados (screenshots + rede mascarada; UI JSON onde disponível). `/integracoes/api` e `/disparador` tiveram consolidação parcial por limite de passos do subagente (ver seções 3.10/5.6/5.7 e lacunas)."""
if old in s:
    s=s.replace(old,new); changes+=1

old = """[NÃO OBSERVADO] `/integracoes/api` — sem captura de UI/rede nesta passada (nav confirma rota)."""
new = """[OBSERVADO] `/integracoes/api` — capturado (screenshots `37-api-top.png`, `37-api-bottom.png`, `api-ui.json`, `api-network.json`/summary). Página MCP (conectar IA via OAuth/login); endpoint público exibido `https://sharkbot.com.br/api/v1/mcp`. Endpoint específico observado: `GET /api/chaves-de-api` (200). [OBSERVADO] sem clique em revelar chave; sem chave plaintext visível."""
if old in s:
    s=s.replace(old,new); changes+=1

old = """[OBSERVADO] `/disparador` — capturado parcialmente (screenshots `29-disparador-*.png`, `disparador-api.json`, `disparador-network-*.json`). Endpoints observados: `GET /api/disparador/broadcasts`, `GET /api/workspace/options/bots`, `GET /api/workspace/options/flows`, `GET /api/montagem/modelos`, `GET /api/repost`, `GET /api/conversas/resumo` (polling)."""
new = """[OBSERVADO] `/disparador` — capturado parcialmente (screenshots `29-disparador-*.png` + `38-disparador-top.png` BLOCO 5; `disparador-api.json`, `disparador-network.json`/summary, `disparador-ui.json` consolidado). Endpoints observados: `GET /api/disparador/broadcasts` (sessão anterior), `GET /api/workspace/options/bots` (200, bots=[] nesta passada BLOCO 5), `GET /api/workspace/options/flows`, `GET /api/montagem/modelos`, `GET /api/repost`, `GET /api/conversas/resumo` (polling). [NAO OBSERVADO] bottom screenshot nomeado 38-disparador-bottom.png nesta passada; DOM detalhado BLOCO 5 parcial (falha de script/subagente). [OBSERVADO] nenhum envio/disparo executado."""
if old in s:
    s=s.replace(old,new); changes+=1

# add section 3.10 before 3.11 / after 3.9
marker = """\n### 3.10 /api/trackeamento/profiles (BLOCO 5, 2026-12-15)"""
if marker in s and "### 3.10 /api/chaves-de-api" not in s:
    insert = r"""
### 3.10 /api/chaves-de-api (BLOCO 5, 2026-12-15)
[OBSERVADO] `GET /api/chaves-de-api` — 200 `application/json; charset=utf-8` (capturado em `/integracoes/api`).
[OBSERVADO] Shape (mascarado, summary):
```json
{
  "success": "boolean",
  "data": {
    "chaves": "array (vazio nesta conta)",
    "areas": [{"id":"string","nome":"string","descricao":"string","soLeitura":"boolean"}],
    "maxAtivas": "number",
    "limitePorMinuto": "number",
    "escritaLigada": "boolean",
    "oauthLigado": "boolean",
    "validadeDaEscritaEmDias": "number"
  }
}
```
[OBSERVADO] Fonte: `api-network-summary.json` / `api-network.json` (mascarado). Nenhuma chave API revelada/copiada; sem plaintext de segredo observado.
[NAO OBSERVADO] Criação/revogação/revelação de chave (não exercitado; read-only).
"""
    s=s.replace(marker, insert + marker, 1); changes+=1

# add UI section 5.6/5.7 before section 6
marker6 = "\n## 6. Payloads /amostras mascaradas"
if marker6 in s and "### 5.6 /integracoes/api (BLOCO 5, 2026-12-15)" not in s:
    insert = r"""
### 5.6 /integracoes/api (BLOCO 5, 2026-12-15)
[OBSERVADO] Fonte: `api-ui.json`, screenshots `screenshots/37-api-top.png`, `screenshots/37-api-bottom.png`.
- H1: "Sua IA trabalhando na sua conta"; kicker/badge "MCP".
- Subtítulo descreve conexão de Claude/ChatGPT/Grok/Cursor na SharkBot via login (sem chave para copiar).
- Seção "Conecte em três passos" com tabs: Claude, ChatGPT, Grok, Cursor, Codex, Claude Code.
- CTA "Adicionar ao Claude" (link mascarado no JSON; não clicado) + botão "Copiar endereço".
- Endpoint público exibido: `https://sharkbot.com.br/api/v1/mcp`.
- Seção "IAs conectadas": empty state "Nenhuma IA conectada ainda".
- Seção "O que dá pra pedir" com grupos/prompts (CRIAR UM FLUXO / NO DIA A DIA) e hints de permissão "altera".
- Seção "O que ela nunca faz": [PARCIAL] texto final cortado no extract; screenshot bottom salvo.
- [OBSERVADO] Nenhum botão de revelar chave API encontrado; nenhuma chave plaintext visível.

### 5.7 /disparador (BLOCO 5 consolidacao)
[OBSERVADO] Fonte: `disparador-ui.json`, `screenshots/38-disparador-top.png`, evidência anterior `screenshots/29-disparador-*.png`.
- UI detalhada herdada da sessão anterior (ver 5.3): tabs Montar Mensagem/Agendadas/Reciclar/Boas-Vindas/Montar Grupo, editor, botões de formatação, config Bot/Funil/Status, stats 0/100%/0%/0%, campanhas vazias.
- [PARCIAL] BLOCO 5: DOM detalhado não repersistido por falha de script/limite de passos; screenshot top salvo. Bottom desta passada: [NAO OBSERVADO] nome 38-disparador-bottom.png.
- [OBSERVADO] Nenhuma ação de envio/disparo executada.
"""
    s=s.replace(marker6, insert + marker6, 1); changes+=1

# update lacunas/status
old = """- [PARCIAL] BLOCO 5: `/integracoes/trackeamento`, `/integracoes/checkout`, `/integracoes/biolink`, `/integracoes/webhooks`, `/integracoes/roleta` capturados (UI+screenshot+rede mascarados). Restantes pendentes: `/integracoes/api` (NAO revelar chave), `/disparador` (NAO enviar/disparar). URLs de webhook: nenhuma observada/copiada (regra atendida)."""
new = """- [OBSERVADO/PARCIAL] BLOCO 5: `/integracoes/trackeamento`, `/integracoes/checkout`, `/integracoes/biolink`, `/integracoes/webhooks`, `/integracoes/roleta`, `/integracoes/api`, `/disparador` capturados em modo read-only (screenshots + rede mascarada; UI JSONs). Restrições atendidas: sem revelar chave API, sem teste de roleta, sem finalizar checkout, sem salvar biolink, sem enviar/disparar, sem copiar URL de webhook. Pendências menores: DOM detalhado do disparador nesta passada parcial; bottom screenshot nomeado 38-disparador-bottom.png não confirmado; normalização estrutural de seções duplicadas no SPEC."""
if old in s:
    s=s.replace(old,new); changes+=1

old = """- [PENDENTE] BLOCO 6: completar `traffic-map.json` com todas as rotas (requestShape/responseShape/status) — arquivo consolidado com o que foi capturado; atualizar quando subagente concluir integração."""
new = """- [PARCIAL] BLOCO 6: `traffic-map.json` consolidado com rotas capturadas (gateways/dashboard/team + integrações BLOCO 5 + api/disparador específicos). Ainda contém lacunas de shapes completos para endpoints globais não extraídos em todas as rotas e para rotas não auditadas fora do escopo BLOCO 5. Marcado [OBSERVADO]/[NAO OBSERVADO] por entrada."""
if old in s:
    s=s.replace(old,new); changes+=1

p.write_text(s, encoding='utf-8')
print('changes', changes)
