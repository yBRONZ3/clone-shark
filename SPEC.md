# SharkBot — SPEC (clonagem funcional, observação)

> Status: **v0.2 (complemento)** — atualizado nesta sessão com evidências locais.
> Nota: o prompt mencionou "SPEC.md v0.1 já existe"; não foi encontrado no disco (`H:\Temp\opencode\clone-shark` / `C:\Users\User\Downloads\Clone Shark`). Este arquivo consolida o que foi observado e marca lacunas. **Não inventar comportamento.**

## 1. Escopo / método
- [OBSERVADO] Auditoria somente leitura via browser real (extensão browse/CDP) em sessão autenticada.
- [OBSERVADO] Evidências salvas em `H:\Temp\opencode\clone-shark\screenshots/` e JSONs neste diretório.
- [OBSERVADO] Valores sensíveis (tokens/cookies/PII/IDs) mascarados nos artefatos exportados.
- [LIMITAÇÃO] Tráfego de rede parcial: captura completa de rotas anteriores não estava persistida em arquivo além de `nav.json/nav.txt`; esta sessão consolidou o que pôde capturar ao vivo.

## 2. Rotas / navegação (inventário)

### 2.1 Sidebar (observado em `nav.json`)
[OBSERVADO] Links de navegação capturados no menu:
- `/dashboard` (Home)
- `/pendencias`
- `/ranking`
- `/analises`
- `/financeiro`
- `/equipe`
- `/aulas`
- `/nossa-comunidade`
- `/afiliado`
- `/bots` (Bots)
- `/fluxos` (Fluxos)
- `/links`
- `/clientes`
- `/remarketing`
- `/disparador`
- `/conexoes`
- `/ferramentas`
- `/integracoes/gateways` (Gateways)
- `/integracoes/trackeamento`
- `/integracoes/checkout`
- `/integracoes/biolink`
- `/integracoes/webhooks`
- `/integracoes/roleta`
- `/integracoes/api`
- Externo: `https://www.instagram.com/sharkbot.br`

### 2.2 Cobertura de screenshots (observado em `screenshots/`)
[OBSERVADO] Capturas existentes (top/bottom/abas onde aplicável):
- Dashboard: `01-dashboard-top.png`, `02-dashboard-scrolled.png` (+ `29-dashboard-resume-top.png` nesta sessão)
- Modal/overlay: `00-modal-corrida.png`
- Pendências: `03-pendencias.png`
- Ranking: `04-*` diário, `05-*` mensal, `06-*` Dubai, `07-ranking-ligas.png`, `08-ranking-ligas-publicas.png`
- Análises: `09-analises-*`, `10-analises-vendas-*`, `11-analises-origem-*`, `12-analises-publico-*`, `13-analises-diario.png`
- Financeiro: `14-financeiro*.png` (top/mid/bottom)
- Equipe: `15-equipe.png`, `16-equipe-modal-invite.png`
- Aulas: `17-aulas*.png` (top/bottom/bottom2)
- Comunidade: `18-comunidade.png`
- Afiliado: `19-afiliado.png`
- Bots: `20-bots.png`
- Fluxos: `21-fluxos.png`
- Links: `22-links.png`, `23-links-campanhas*.png`
- Clientes: `24-clientes.png`, `25-clientes-conversas.png`, `26-clientes-ranking.png`, `27-clientes-acessos.png`
- Remarketing: `28-remarketing.png`
- Disparador: `29-disparador-top.png` (+ bottom nesta sessão; ver seção 7/estado)
- Webhooks: `35-webhooks-top.png`, `35-webhooks-bottom.png`
- Trackeamento: `32-trackeamento-top.png` (BLOCO 5, 2026-12-15)
- Checkout: `33-checkout-top.png` (BLOCO 5, 2026-12-15)
- Biolink: `34-biolink-top.png` (BLOCO 5, 2026-12-15)
- Webhooks: `35-webhooks-top.png`, `35-webhooks-bottom.png` (BLOCO 5, 2026-12-15)
- Roleta: `36-roleta-top.png`, `36-roleta-bottom.png` (BLOCO 5, 2026-12-15)
- Checkout: `33-checkout-top.png` (BLOCO 5, 2026-12-15)
- BioLink: `34-biolink-top.png` (BLOCO 5, 2026-12-15)

### 2.3 Rotas faltantes solicitadas (status)
[OBSERVADO] Faltavam capturas detalhadas para: `/disparador`, `/conexoes`, `/integracoes/gateways`, `/integracoes/trackeamento`, `/integracoes/checkout`, `/integracoes/biolink`, `/integracoes/webhooks`, `/integracoes/roleta`, `/integracoes/api`.
[OBSERVADO] Nesta sessao (bloco 5, read-only): `/integracoes/trackeamento`, `/integracoes/checkout`, `/integracoes/biolink`, `/integracoes/webhooks`, `/integracoes/roleta`, `/integracoes/api` e `/disparador` capturados (screenshots + rede mascarada; UI JSON onde disponível). `/integracoes/api` e `/disparador` tiveram consolidação parcial por limite de passos do subagente (ver seções 3.10/5.6/5.7 e lacunas).
[OBSERVADO] `/disparador` já tinha captura parcial anterior (top + inspeção de estrutura/abas).

### 2.3 Complemento BLOCO 5 — rotas /integracoes/* e /disparador
[OBSERVADO] `/integracoes` (landing) existe como rota de menu/agrupador (nav); captura dedicada de UI não feita nesta passada.
[OBSERVADO] `/integracoes/gateways` — capturado (UI + rede) em blocos anteriores; entradas no traffic-map.
[OBSERVADO] `/integracoes/trackeamento` — capturado (screenshot `32-trackeamento-top.png`, UI + rede). Endpoint específico observado: `GET /api/tracking-profiles`.
[OBSERVADO] `/integracoes/checkout` — capturado (screenshot `33-checkout-top.png`, UI + rede). Endpoints específicos observados: `GET /api/checkouts`, `GET /api/custom-domains`.
[OBSERVADO] `/integracoes/biolink` — capturado (screenshot `34-biolink-top.png`, UI + rede). Endpoints específicos observados: `GET /api/biolinks`, `GET /api/custom-domains`.
[OBSERVADO] `/integracoes/webhooks` — capturado (screenshot `35-webhooks-top.png`, UI + rede). Endpoint específico observado: `GET /api/webhooks`.
[NÃO OBSERVADO] `/integracoes/roleta` — sem screenshot/json dedicado nesta passada (nav confirma rota; sem dump de rede dedicado).
[NÃO OBSERVADO] `/integracoes/utmfy` — sem captura de UI/rede nesta passada; rota não aparece no nav capturado (mencionada na UI de Trackeamento).
[NÃO OBSERVADO] `/integracoes/pixel/meta|google|tiktok` — rotas dedicadas não observadas no nav; pixels aparecem como configuração dentro de Trackeamento.
[OBSERVADO] `/integracoes/api` — capturado (screenshots `37-api-top.png`, `37-api-bottom.png`, `api-ui.json`, `api-network.json`/summary). Página MCP (conectar IA via OAuth/login); endpoint público exibido `https://sharkbot.com.br/api/v1/mcp`. Endpoint específico observado: `GET /api/chaves-de-api` (200). [OBSERVADO] sem clique em revelar chave; sem chave plaintext visível.
[OBSERVADO] `/disparador` — capturado parcialmente (screenshots `29-disparador-*.png` + `38-disparador-top.png` BLOCO 5; `disparador-api.json`, `disparador-network.json`/summary, `disparador-ui.json` consolidado). Endpoints observados: `GET /api/disparador/broadcasts` (sessão anterior), `GET /api/workspace/options/bots` (200, bots=[] nesta passada BLOCO 5), `GET /api/workspace/options/flows`, `GET /api/montagem/modelos`, `GET /api/repost`, `GET /api/conversas/resumo` (polling). [NAO OBSERVADO] bottom screenshot nomeado 38-disparador-bottom.png nesta passada; DOM detalhado BLOCO 5 parcial (falha de script/subagente). [OBSERVADO] nenhum envio/disparo executado.
[OBSERVADO] `/conexoes` — evidência de rede parcial (`conexoes-api.json`, `_net_conexoes.txt`, screenshot `30-conexoes-*.png`). Endpoint observado: `GET /api/conversas/resumo` (polling). [NÃO OBSERVADO] captura de UI/rede completa da rota.


## 3. API / endpoints (observado)

### 3.1 Endpoints confirmados por captura de rede nesta sessão (dashboard/disparador)
[OBSERVADO] `GET /api/conversas/resumo` — 200, `application/json; charset=utf-8`.
  - Response shape: `{ success: boolean(string "true" observado), data: { novas: array, esperando: string(number-like), maisAntigaEm: null|string, naoLidas: string(number-like) } }`
  - Exemplo mascarado: `{"success":"[redacted]","data":{"novas":[],"esperando":"[redacted]","maisAntigaEm":null,"naoLidas":"[redacted]"}}`
[OBSERVADO] `GET /api/messages/unread-count` — 200, `application/json; charset=utf-8`.
  - Response shape: `{ count: number, success: boolean }`
  - Exemplo mascarado: `{"success":true,"count":0}`

### 3.2 Shapes capturados por fetch autenticado (somente leitura)
[OBSERVADO] Artefato: `api-shapes.json` (valores mascarados).

#### `GET /api/dashboard` — 200 `application/json`
[OBSERVADO] Shape:
```json
{
  "cached": "boolean",
  "data": {
    "chart": [{"date":"YYYY-MM-DD","payments":"number","revenue":"number","starts":"number"}],
    "stats": {
      "pixGerados30d|7d|Today|Total|Yesterday": "number",
      "pixPagos30d|7d|Today|Total|Yesterday": "number",
      "receitaConfirmada|30d|7d|Today|Total|Yesterday": "number",
      "receitaGerada|30d|7d|Today|Total|Yesterday": "number",
      "starts30d|7d|InPeriod|Today|Total|Yesterday": "number",
      "taxaConversao": "number",
      "ticketMedio": "number",
      "uniqueLeadsPagos30d|7d|InPeriod|Today|Total|Yesterday": "number"
    }
  },
  "success": "boolean"
}
```
[OBSERVADO] Amostra real mascarada: `cached=false`, `success=true`, `chart` com 7 dias (2026-12-09..2026-12-15), todos zeros no ambiente observado.

#### `GET /api/team/members` — 200 `application/json; charset=utf-8`
[OBSERVADO] Shape:
```json
{
  "data": {
    "actorId": "string(id)",
    "invitations": "array|null",
    "members": [{
      "id": "string|null",
      "isOwner": "boolean",
      "permissions": ["string"],
      "role": "owner|...",
      "scopes": {},
      "status": "active|...",
      "user": {"email":"string","id":"string","is2FAEnabled":"boolean","name":"string"}
    }],
    "ownerId": "string(id)"
  },
  "success": "boolean"
}
```
[OBSERVADO] Amostra real mascarada: 1 membro owner ativo, `permissions=["team.manage"]`, `is2FAEnabled=false`, campos PII/IDs redigidos.

#### `GET /api/team/activity` — 200 `application/json; charset=utf-8`
[OBSERVADO] Shape:
```json
{ "data": { "entries": "array|null" }, "success": "boolean" }
```
[OBSERVADO] Amostra real mascarada: `entries=null`, `success=true`.

### 3.3 Padrões inferidos (marcar como inferência)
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


[INFERIDO] Convenção de envelope: `{ success, data, ... }` em endpoints de dashboard/team/conversas.
[INFERIDO] Auth baseada em sessão/cookies (cookies de auth presentes no request capturado; valores redigidos). Não foi inspecionado o mecanismo de emissão/refresh.
[INFERIDO] Paginação/filtros por período podem existir em outros endpoints (dashboard já agrega janelas today/yesterday/7d/30d/total) — **não confirmado** para listagens.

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

#### `/integracoes/webhooks` (captura rede 2026-12-15)
[OBSERVADO] Screenshot: `screenshots/35-webhooks-top.png`, `screenshots/35-webhooks-bottom.png` (pagina curta; bottom igual ao top).
[OBSERVADO] UI (read-only): H1 "Webhooks"; subtitulo "Receba notificacoes em tempo real sobre eventos do seu bot"; CTA "Novo Webhook"; cards "WEBHOOKS ATIVOS=0", "FLUXOS MONITORADOS=0", "TOTAL ENVIADOS=0"; banner seguranca "Webhooks seguros enviam eventos para sua URL com assinatura HMAC-SHA256. Apenas URLs HTTPS sao aceitas. Webhooks sao desativados automaticamente apos 5 falhas consecutivas."; acordeao "Exemplo de Payload - Veja o que seu servidor ira receber" (colapsado; nao expandido); empty state "Nenhum webhook configurado" + CTA "Criar Webhook".
[OBSERVADO] Chamadas de API na carga:
- `GET /api/webhooks` -> 200 JSON `{success,data:{webhooks:[]}}` (lista vazia).
- `GET /api/webhooks/events` -> 200 JSON `{success,data:{samples:{...}}}`. Samples mascarados (PII/IDs sensiveis redigidos) incluem eventos: `user_joined`, `payment_created`, `payment_approved`, `payment_rejected`, `payment_expired`, `payment_refunded`, `payment_charged_back`, `user_left`. Envelope observado: `{event,timestamp,webhook_id,data}`; `data.customer` (id/telegram_id/nome/username/phone/email/is_vip conforme evento); `data.bot` (id,name,username); `data.flow` (id,name) em alguns; `data.transaction` (id,external_id,status,amount,currency,gateway,plan_name,type,payment_method,pix_code/qr_code/sales_code/created_at/paid_at conforme evento); `data.tracking` (utm_source/utm_medium/utm_campaign/utm_content/kwclid/kwai_pixel_id etc, mascarado). **Nenhuma URL de webhook real observada/copied.**
- `GET /api/workspace/options/flows` -> 200 `{success,data:{flows:[]}}`.
- `GET /api/workspace/options/checkouts` -> 200 `{success,data:{checkouts:[]}}`.
[NAO OBSERVADO] POST/PUT/DELETE/test de webhook (nao exercitado). Nenhum webhook existente na conta.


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
### 3.5 Complemento BLOCO 5 — endpoints por rota /integracoes/* e /disparador
[OBSERVADO] Baseado em dumps mascarados (`trackeamento-network-summary.json`, `checkout-network-summary.json`, `webhooks-network-summary.json`, `biolink-network-summary.json`, `disparador-api.json`, `disparador-network.json`, `conexoes-api.json`, `_net_conexoes.txt`). Sem segredos/PII.

| Rota | Endpoint | Método | Status | Obs |
|---|---|---:|---:|---|
| /integracoes/trackeamento | /api/tracking-profiles | GET | 200 | lista perfis (vazia no ambiente) |
| /integracoes/checkout | /api/checkouts | GET | 200 | paginação `{page,limit,total,pages}` |
| /integracoes/checkout | /api/custom-domains | GET | 200 | domínios/ssl/Cloudflare (mascarado) |
| /integracoes/biolink | /api/biolinks | GET | 200 | lista vazia |
| /integracoes/biolink | /api/custom-domains | GET | 200 | domínios (mascarado) |
| /integracoes/webhooks | /api/webhooks | GET | 200 | lista vazia; eventos=UI-only |
| /disparador | /api/disparador/broadcasts | GET | 200 | lista vazia |
| /disparador | /api/workspace/options/bots | GET | 200 | 1 bot (id mascarado) |
| /disparador | /api/workspace/options/flows | GET | 200 | lista vazia |
| /disparador | /api/montagem/modelos | GET | 200 | `{items:[]}` |
| /disparador | /api/repost | GET | 200 | `data:null` |
| /disparador | /api/conversas/resumo | GET | 200 | polling; shape mascarado |
| /conexoes | /api/conversas/resumo | GET | 200 | polling; evidência parcial |

[INFERIDO] Envelope `{success,data}` consistente nessas rotas.
[NÃO OBSERVADO] `/integracoes/roleta`, `/integracoes/utmfy`, `/integracoes/pixel/*`, `/integracoes/api` sem dump de rede dedicado nesta passada.

## 4. Modelos de dados (rascunho, somente inferido do observado)
[INFERIDO] `DashboardStats`: contadores por janela temporal + taxaConversao + ticketMedio.
[INFERIDO] `DashboardChartPoint`: `{date, payments, revenue, starts}`.
[INFERIDO] `TeamMember`: vínculo user+role+permissions+scopes+status.
[INFERIDO] `ConversationSummary`: `{novas[], esperando, maisAntigaEm, naoLidas}`.
[INFERIDO] `UnreadCount`: `{count, success}`.

## 4. Contratos de API (shapes observados, mascarados)

### 4.1 `/api/integrations/gateways` (BLOCO 1)
[OBSERVADO] Página auditada: `/integracoes/gateways` (top+bottom screenshots: `31-gateways-top.png`, `31-gateways-bottom.png`).
[OBSERVADO] Captura de rede (dump salvo em `gateways-network-dump.json` / `gateways-network-summary.json`): 64 requests; nenhuma chamada a `/api/integrations/gateways` observada no dump. Requests observadas: `/api/conversas/resumo` (200, polling), `/api/suporte/novidade` (200), `/api/awards` (200), `/api/pendencias/resumo` (200), `/api/auth/me` (200), navegações document `/nossa-comunidade`, `/novidades`, `/financeiro`, `/suporte`.
[NÃO OBSERVADO] Shape/payload de `GET /api/integrations/gateways` (endpoint não capturado no dump desta sessão).
[NÃO OBSERVADO — BLOCO 7] Chamada /api/integrations/gateways não apareceu no dump de rede da página (somente polling/nav). Não há HTML salvo da rota nem strings MonkPay/self.__next_f nos artefatos; não foi possível confirmar payload RSC nem bundle. Catálogo observado via DOM (gateways-inventory.json / gateways-catalog-shape.json, 16 cards, 4 seções). Campo acessoAntecipado: [NÃO OBSERVADO] (endpoint/shape não capturado).

**Confirmações solicitadas (BLOCO 1):**
- (a) Busca/filtro por categoria no topo: [OBSERVADO] existe campo de busca `input[type=search][placeholder="Buscar gateway"][aria-label="Buscar gateway para adicionar"]` visível. [OBSERVADO] botão/filtro `Ver todos` (`aria-pressed="true"`) visível. [NÃO OBSERVADO] outros filtros de categoria além de "Ver todos".
- (b) Selo "acesso antecipado": [OBSERVADO] texto "acesso antecipado" **não** encontrado no DOM capturado. [OBSERVADO] selo "Em breve" presente em ClavePay e LovePag (Brasil), cards com opacidade reduzida.
- (c) "Mercado Pago PIX/Cartão": [OBSERVADO] exibido como card/heading `Mercado Pago PIX` (h4) com botão `Configurar Mercado Pago` (seção Brasil). [NÃO OBSERVADO] variante de texto "PIX/Cartão" no card; apenas "PIX" visível. [INFERIDO] pode suportar múltiplos métodos internamente, mas UI capturada mostra PIX. [NÃO OBSERVADO — BLOCO 9] "Mercado Pago Cartão" como variante separada: modal não aberto; não capturado.
- (d) Relação `acessoAntecipado` x selos: [NÃO OBSERVADO — BLOCO 7] sem payload do endpoint de gateways (XHR ausente no dump; sem HTML/bundle salvo para RSC). Apenas selos visuais observados ("Em breve" em ClavePay/LovePag). Nenhuma evidência de campo `acessoAntecipado` no catálogo DOM.

**Inventário de gateways (UI, BLOCO 1) — ver `gateways-inventory.json`:**
[OBSERVADO] Categorias/seções: Brasil, Internacional, Latam, "Shark Wallet Latam" (bloco), Cripto.
[OBSERVADO] Cards/blocos configuráveis (botão Configurar): Asaas (PIX/Cartão/Boleto), PolarisPay (PIX), Mercado Pago PIX, PushinPay Pix, DomPag Pix, Woovi (Pix), OstrichPay (Pix), Venit (Pix), Vortex (Pix), Oasy.fy (Pix), InovaPay (Pix), StarkBank (Pix), SigiloPay (Pix), SkullPay (Pix), WiinPay (Pix), Azcend (Pix), Corações Pay (Pix), Atlas Pay (Pix), Dias Marketplace (Pix), StrivPay (Pix), LunarPay (Pix), Efí (Cartão/Boleto/Pix), Stripe, CodPay (Pagamentos internacionais), Payerfy, SharkGate (Shark Global), SHARK Crypto (Cripto).
[OBSERVADO] Promo/ativação: Shark Wallet 2.0 ("Ativar agora" / "Conhecer a wallet"), Shark Global 2 ("Ativar agora"), Shark Wallet Latam ("Conhecer a carteira").
[OBSERVADO] "Em breve": ClavePay (PIX BRL), LovePag (PIX BRL).

### 4.2 `/api/dashboard` (BLOCO 2)
[OBSERVADO] Shape capturado (fetch autenticado read-only) em `api-shapes-block2.json` e `api-shapes.json`.
- `cached: boolean`
- `data.chart[]: { date: YYYY-MM-DD, payments:number, revenue:number, starts:number }` (30 pontos no sample)
- `data.stats`: pixGerados*/pixPagos*/receitaGerada*/receitaConfirmada*/starts*/uniqueLeadsGerados*/taxaConversao* (today/yesterday/7d/30d/total/inPeriod) + `totalBots`, `totalLeads`, `totalPaymentsCreated`, `totalPaymentsPaid`.

### 4.3 `/api/team/members` (BLOCO 2)
[OBSERVADO] Shape capturado em `api-shapes-block2.json`.
- `success:boolean`
- `data.actorId:string|null`, `data.ownerId:string`, `data.invitations:null|array` (observado `null`)
- `data.members[]: { id:null, isOwner:boolean, permissions:string[], role:string, scopes:object, status:string, user:{email,id,is2FAEnabled,name} }`

### 4.4 `/api/team/activity` (BLOCO 2)
[OBSERVADO] Shape capturado em `api-shapes-block2.json`.
- `success:boolean`, `data.entries: array|null` (observado `null`).

### 4.5 `/api/team/invites` e `/api/team/permissions` (BLOCO 2)
[OBSERVADO] Ambos retornaram `404` com body `{ "error": "Not Found", "success": false }`.
[OBSERVADO] Convites/permissões parecem vir de `/api/team/members` (`data.invitations`, `data.members[].permissions`, `data.members[].scopes`). [NÃO OBSERVADO] endpoints separados ativos.

### 4.6 Outros endpoints observados no dump de rede (gateways page)
[OBSERVADO] `GET /api/conversas/resumo` (200, polling frequente; shape já visto em capturas anteriores: `{success,data:{naoLidas,novas,esperando,maisAntigaEm}}` mascarado).
[OBSERVADO] `GET /api/suporte/novidade` (200), `GET /api/awards` (200), `GET /api/pendencias/resumo` (200), `GET /api/auth/me` (200) — presentes no dump; bodies não extraídos como shape detalhado nesta passada (prioridade bloco 2). [NÃO OBSERVADO] shapes completos desses 4.

## 5. Componentes/UI (observado)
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
[NÃO OBSERVÁVEL — BLOCO 9] Lista/tabela populada (conta sem perfis).


### 5.3 `/integracoes/biolink` (BLOCO 5, 2026-12-15)
[OBSERVADO] Header: H1 "Bio Link" + subtitulo "Crie paginas de bio personalizaveis com seus links".
[OBSERVADO] Acoes: botao "Criar Bio Link" (tambem no empty state).
[OBSERVADO] Empty state: "Nenhum Bio Link criado" + "Crie seu primeiro bio link para compartilhar seus links em um so lugar" + CTA.
[OBSERVADO] Nenhum formulario/lista visivel (estado vazio). Nenhum secret/key exposto.
[NAO OBSERVADO] Form de criacao/edicao (nao clicado para nao alterar estado).
[OBSERVADO] Screenshot: `screenshots/34-biolink-top.png`.

### 5.2 `/integracoes/checkout` (BLOCO 5, 2026-12-15)
[OBSERVADO] H1: "Checkouts". Subtexto: "Seus checkouts já criados seguem funcionando até 31 de outubro de 2026".
[OBSERVADO] Banner de migração (accent amarelo/warning): "Criação de novos checkouts encerrada" + "O checkout agora é o SharkCheckout" + texto sobre criar conta em `sharkautomacoes.com`, taxa "4% + R$ 0,50 por venda aprovada, sem mensalidade, com área de membros e afiliados" + aviso de desligamento em 31/10/2026. CTA: "Criar conta no SharkCheckout" (link externo).
[OBSERVADO] 3 cards de resumo: "TOTAL DE VIEWS" = 0, "TOTAL DE VENDAS" = 0, "RECEITA TOTAL" = "R$ 0,00".
[OBSERVADO] Empty state: "Nenhum checkout" + "O checkout do SharkBot foi descontinuado e não aceita mais novas páginas. Crie os seus no SharkCheckout." + CTA "Ir para o SharkCheckout" (link).
[OBSERVADO] Nenhum formulário/botão de criação local de checkout visível (produto descontinuado para criação).
[NÃO OBSERVADO] Lista/detalhe de checkouts existentes (estado vazio).
[OBSERVADO] Endpoint adicional observado na rede desta rota: `GET /api/custom-domains` (200) retornando domínios customizados (mascarados) com campos de status/ssl/validação Cloudflare.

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

## 6. Estados de UI (BLOCO 4)
[OBSERVADO] Dashboard: estado vazio de atividade ("Nenhuma atividade / Aguardando eventos...") — screenshot `02-dashboard-scrolled.png`.
[OBSERVADO] Financeiro: "Nenhum registro encontrado" (evidência `14-financeiro*.png`) — estado vazio de tabela/lista.
[OBSERVADO] Disparador: "Nenhum botão adicionado" — evidência `29-disparador-*`.
[OBSERVADO] Team activity API retornou `entries:null` (vazio).
[OBSERVADO] Gateways: ClavePay/LovePag com selo "Em breve" e estilo opaco/disabled (`31-gateways-bottom.png`).
[NÃO OBSERVADO] Loading (throttling Slow 3G + reload) para `/financeiro`, `/bots`, `/fluxos`: não executado nesta retomada porque o tool `browse` disponível não expõe controle de throttling/offline do DevTools; tentar via UI poderia alterar contexto sem garantia de captura. Pendente com DevTools/CDP throttling.
[NÃO OBSERVADO] Erro (Offline + reload) para `/financeiro`, `/bots`, `/fluxos`: mesma limitação de ferramenta (sem controle de rede/offline no browse). Pendente.
[NÃO OBSERVÁVEL] Tabela populada em /financeiro, /bots, /fluxos (conta sem dados; sem ação para gerar dados).

## 7. Design tokens (BLOCO 3)
[OBSERVADO] Fonte: `dashboard-metrics.json`.
- Viewport amostra: 2560x1440, DPR 1.
- Sidebar: width `288px`, height `1440px`, fixed, bg `rgb(5,5,5)`, border-right `rgba(255,255,255,0.08)`.
- Topbar: height `96px`, sticky, bg transparente, border-bottom `0px` (cor base `rgba(255,255,255,0.08)`), backdrop-filter none.
- Main container: width `2248px`, max-width `none`, padding `32px` (lg), class `p-3 md:p-4 lg:p-8`.
- Content grid: `grid`, max-width `1920px`, template cols `465px 465px 465px 465px` (4 cols), gap `20px`, padding-bottom `32px`.
- Tipografia: body `inter/system-ui...`, 16px/24px; cards/labels 12-14px; valores 24px/600; ícones lucide 16-24px.
- Paleta: body bg `#050505`, body text `#ffffff`, card bg `#0a0a0a` / `#1a1a1c`, border `#ffffff14`/`rgba(255,255,255,0.08)`, muted `#999999/#a1a1aa`, success `#05df72/#00c950/#22c55e`, warning/yellow `#f0b100/#fdc700`, danger `#fb2c36/#82181a`, focus ring `rgba(59,130,246,0.5)`.
- Radius: card `12px`, botão `8px`, pill/full `9999px+` (3.35544e+07px observado), pequenos `4px`.
- Shadow: cards `none` observado.
- Spacing: grid gap `20px`, card padding `12px` (p-3), main padding `32px`.
[INFERIDO] Breakpoints Tailwind observáveis por classes (`md`, `lg`) mas valores px exatos de breakpoint não medidos por resize nesta passada (limitação de tempo). [DESIGN DECISION — BLOCO 9] medição por resize não capturada; resto por Tailwind na implementação.


### 7.3 Complemento bloco 5 (integrações / disparador)

- [OBSERVADO] `/disparador` validado com evidência de rede/UI (ver 5.3) e endpoints em `traffic-map.json` (`/api/disparador/broadcasts`, `/api/whatsapp/instancias`, `/api/conversas/resumo`, `/api/montagem/modelos`, `/api/repost`, `/api/suporte/novidade`, `/api/whatsapp/labels`).
- [OBSERVADO] `/integracoes/conexoes` evidência parcial de rede (`/api/whatsapp/instancias`) + screenshots 30-conexoes-*.
- [OBSERVADO] `/integracoes/trackeamento` e `/integracoes/checkout` mapeados (seções 5.1/5.2) com entradas em `traffic-map.json`.
- [OBSERVADO] `/integracoes/biolink` presente em `traffic-map.json` (bloco 5).
- [NÃO OBSERVADO] Captura de rede/DOM dedicada para `/integracoes/utmfy`, `/integracoes/pixel/meta`, `/integracoes/pixel/google`, `/integracoes/pixel/tiktok`, `/integracoes/api` — rotas confirmadas apenas por `nav.json`. `/integracoes/webhooks` e `/integracoes/roleta` já capturados no BLOCO 5 (ver 3.8/3.9/5.4/5.5).
- [NÃO OBSERVADO] Mutations (POST/PUT/DELETE) das rotas de integração acima, exceto o que já constar em `traffic-map.json`.

<!-- BLOCO5-INTEGRACAO-SEC7 -->
### 7.4 Complemento BLOCO 10 (integração docs)
- [OBSERVADO] Integração documental complementar (sem reescrita): rotas `/integracoes/*` e `/disparador` refletidas nas seções 2/3 e no `traffic-map.json` apenas onde há evidência em disco.
- [OBSERVADO] `/conexoes` incluída no mapa por evidência parcial (`/api/conversas/resumo` polling).
- [NÃO OBSERVADO] Sem captura/dump dedicado para `/integracoes/roleta`, `/integracoes/utmfy`, `/integracoes/pixel/*`, `/integracoes/api`; nenhuma entrada inventada no traffic-map.

## 8. Lacunas / pr��ximos passos (status atualizado BLOCO 7/9)
- [RESOLVIDO — BLOCO 7] `GET /api/integrations/gateways`: chamada NÃO apareceu no dump de rede da página `/integracoes/gateways` (apenas polling conversas/suporte/novidades/awards/pendencias/auth). Nenhum HTML salvo da rota e nenhuma string `MonkPay`/`self.__next_f` encontrada nos artefatos do workspace. Catálogo observado via DOM/UI e consolidado em `gateways-inventory.json` + `gateways-catalog-shape.json` (shape inferido por evidência visual). Campo `acessoAntecipado`: [NÃO OBSERVADO].
- [DESIGN DECISION — BLOCO 9] loading/erro: não capturado nesta auditoria; será definido na implementação.
- [DESIGN DECISION — BLOCO 9] breakpoints: tokens Tailwind observáveis (`md`, `lg`) mas valores px exatos não medidos por resize; resto por Tailwind na implementação.
- [NÃO OBSERVÁVEL — BLOCO 9] tabela/lista populada em `/integracoes/trackeamento`: conta sem perfis; estado vazio capturado.
- [NÃO OBSERVADO — BLOCO 9] "Mercado Pago Cartão": modal de configuração não aberto; variante não capturada como card separado (somente "Mercado Pago PIX" observado).
- [PENDENTE] BLOCO 4: capturar "Outras opções" (expandir) na Criar conta de saque / Saque em PIX (shape completo das opções + payloads de submit).
- [OBSERVADO/PARCIAL] BLOCO 5: `/integracoes/trackeamento`, `/integracoes/checkout`, `/integracoes/biolink`, `/integracoes/webhooks`, `/integracoes/roleta`, `/integracoes/api`, `/disparador` capturados em modo read-only (screenshots + rede mascarada; UI JSONs). Restrições atendidas: sem revelar chave API, sem teste de roleta, sem finalizar checkout, sem salvar biolink, sem enviar/disparar, sem copiar URL de webhook. Pendências menores: DOM detalhado do disparador nesta passada parcial; bottom screenshot nomeado 38-disparador-bottom.png não confirmado; normalização estrutural de seções duplicadas no SPEC.
- [PARCIAL] BLOCO 6: `traffic-map.json` consolidado com rotas capturadas (gateways/dashboard/team + integrações BLOCO 5 + api/disparador específicos). Ainda contém lacunas de shapes completos para endpoints globais não extraídos em todas as rotas e para rotas não auditadas fora do escopo BLOCO 5. Marcado [OBSERVADO]/[NAO OBSERVADO] por entrada.
- [PENDENTE] Shapes completos para `/api/suporte/novidade`, `/api/awards`, `/api/pendencias/resumo`, `/api/auth/me` e demais endpoints das rotas faltantes.

