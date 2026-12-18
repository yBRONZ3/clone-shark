# MODELO.md — modelo de domínio (SharkBot)

Escopo: entidades, relações, invariantes, tenancy, dinheiro, acesso/entitlement e ligação com a máquina de estados. Fonte primária: `extract/spec/campos.md` (inputSchema literal de `POST /api/v1/mcp tools/list`), `extract/mcp/docs/guia/*.json` (tópicos `limites`, `estoque`, `fluxo_basico`, `entrega_e_pagamento`, `clientes_e_vendas`, `remarketing`) e `extract/spec/FLUXO.md`. Nenhuma chave criada, nenhum browser aberto, nenhuma mutação.

Regras: R1 (evidência ou silêncio), R2 (identificador literal), R6 (zero invenção). Campo sem fonte vai para a §9.

---

## 1. Entidades

`OBRIG` = o inputSchema marca em `required`; `opc` = aceita `null`/ausente. Tipo `Id24` = string de 24 caracteres (`campos.md` L10, L24, L47 e similares).

### 1.1 Conta (raiz de tenancy)

| Atributo | Tipo | Restrição | Obrig | Fonte |
|---|---|---|---|---|
| nomeDaConta | string | só leitura | — | `tools.sobre_a_conta` (desc: "nome da conta") |
| fuso | string | só leitura | — | `tools.sobre_a_conta` (desc: "fuso e moeda") |
| moeda | string | só leitura | — | `tools.sobre_a_conta` (desc: "fuso e moeda") |
| alteraAConta | boolean | só leitura | — | `tools.sobre_a_conta` |
| areas/permissoesDaConexao | string[] | só leitura | — | `tools.sobre_a_conta` |
| limiteDeFluxos | inteiro | 50 por padrão, suporte pode aumentar | — | `guia/limites` L846 |
| limiteDeBots | inteiro | 50 por padrão | — | `guia/limites` L846 |
| limiteDeBioLinks | inteiro | 10 | — | `guia/limites` L849 |
| limiteDePedidos | inteiro | 300/min somando chaves e conexões | — | `guia/limites` L853 |
| limiteDeAlteracoes | inteiro | 30/min e 300/dia | — | `guia/limites` L858 |

### 1.2 Conexão (chave de API / MCP)

| Atributo | Tipo | Restrição | Obrig | Fonte |
|---|---|---|---|---|
| modo | enum | `Só ler` \| `Ler e alterar`; imutável após conectar | OBRIG | `guia/limites` L862 |
| areas | string[] | áreas liberadas | OBRIG | `guia/limites` L862 |
| validade | duração | 90 dias se a conexão altera | — | `guia/limites` L861 (`validadeDaEscritaEmDias`), ver §3 |
| revogacaoPorTrocaDeSenha | evento | trocar a senha desliga todas as chaves | — | `guia/limites` L861 |
| alteraAConta | boolean | derivado do modo | — | `tools.sobre_a_conta` |

### 1.3 Bot

| Atributo | Tipo | Restrição | Obrig | Fonte |
|---|---|---|---|---|
| id | Id24 | — | — | `campos.md` L103 (padrão de id de lista) |
| nome | string | — | — | `tools.listar_bots` (desc) |
| arroba | string | — | — | `tools.listar_bots` (desc: "@") |
| status | enum | ativo \| pausado | — | `tools.listar_bots`; `tools.alternar_bot_no_fluxo` |
| tokenValido | boolean | token nunca exposto | — | `tools.listar_bots` |
| livre | boolean | derivado: ativo + token válido + fora de qualquer fluxo | — | `tools.listar_bots` (desc) |
| fluxoId | Id24 | FK → Fluxo; 1 bot : N fluxos exceto no Modo IA | opc | `tools.ligar_bot_ao_fluxo`; `alternar_bot_no_fluxo` |
| perfil.name / description / shortDescription | string | via `alterar_perfil_do_bot` | opc | `tools.ler_perfil_do_bot` |

Token entra por `conectar_bot` (`tools.conectar_bot`: "Conecta um bot novo do Telegram pelo token do BotFather").

### 1.4 Fluxo

| Atributo | Tipo | Restrição | Obrig | Fonte |
|---|---|---|---|---|
| id | Id24 | — | — | `campos.md` L47 |
| name | string | — | OBRIG (criar) | `tools.criar_fluxo` (desc: "nome, mode") |
| mode | enum | `basico` \| `avancado` \| `ia` | OBRIG | `tools.criar_fluxo` (desc) |
| status | enum | rascunho \| ativo \| pausado | — | `tools.listar_fluxos` (desc: "status"); `criar_fluxo`: modo `ia` nasce rascunho |
| initial | objeto | só modo `basico` | opc | `tools.alterar_fluxo` (desc) |
| plans[] | objeto[] | só modo `basico`; cada plano com `_id`, `name`, `price`, `days`, `pricing` | opc | `guia/fluxo_basico` L586-L596 |
| upsell / downsell / delivery | objeto | só modo `basico` | opc | `tools.criar_fluxo` (desc) |
| nodes[] / edges[] | objeto[] | só modo `avancado` e remarketing `type: n8n` | opc | `tools.criar_fluxo`; `guia/avancado_simples` L52 |
| pricing.mode | enum | `custom` liga Moedas e idioma | opc | `tools.alterar_fluxo` (desc) |
| pricing.baseCurrency | string | moeda base da tabela | opc | `guia/fluxo_basico` L586 |
| botsLigados[] | Id24[] | FK → Bot | opc | `tools.listar_fluxos` (desc) |
| gatewayIds[] | string[] | lista vazia = todos os fluxos | opc | `tools.listar_gateways` (desc) |
| rastreamentoIds[] | string[] | FK → PerfilDeRastreamento | opc | `guia/pixels` L1201 |

### 1.5 Bloco (nó do fluxo avançado)

| Atributo | Tipo | Restrição | Obrig | Fonte |
|---|---|---|---|---|
| id | string | inventado pelo autor, não repete no fluxo | OBRIG | `guia/avancado_simples` L54 |
| type | enum | vocabulário de `catalogo_de_blocos` | OBRIG | `guia/avancado_simples` L54; `catalogo_de_blocos` |
| position | {x,y} | obrigatório exceto no bloco `start` | OBRIG | `guia/avancado_simples` L54 |
| data | objeto | campos por tipo | opc | `guia/avancado_simples` L54 |
| data.timeoutMinutes | inteiro > 0 | teto 1.440 | opc | `catalogo_de_blocos` (`buttons`); `FLUXO.md` L168 |
| data.notPaidTimeoutMinutes | inteiro | 5 a 15 no desenho recomendado; teto 1.440 | opc | `avancado_simples` L77; `FLUXO.md` L165 |
| data.price / data.planName / data.durationType / data.days | — | obrigatórios no bloco `charge` | OBRIG em `charge` | `avancado_simples` L77 |
| data.value (botão) | string | prefixo `btn_`, `[a-z0-9_]`, ≤60, único no fluxo | OBRIG em `buttons` | `guia/fluxo_avancado` L69 |

### 1.6 Edge (ligação entre blocos)

| Atributo | Tipo | Restrição | Obrig | Fonte |
|---|---|---|---|---|
| id | string | único | OBRIG | `guia/avancado_simples` L123 |
| source | string | FK → Bloco.id | OBRIG | idem |
| sourceHandle | enum | nome exato de uma saída do `catalogo_de_blocos` | OBRIG | `guia/avancado_simples` L492 |
| target | string | FK → Bloco.id | OBRIG | idem |

### 1.7 Plano

| Atributo | Tipo | Restrição | Obrig | Fonte |
|---|---|---|---|---|
| _id | string | preservado em edição | opc | `guia/fluxo_basico` L594 |
| name | string | curto, sem o nome da modelo, batendo com a duração | OBRIG | `avancado_simples` L90 |
| price | inteiro (centavos) | ignorado como preço quando `pricing.mode = custom` | OBRIG | `alterar_fluxo` (desc: "o preco cobrado e plans[].pricing.baseAmountMinor ... e nao o price") |
| days | inteiro | 1 a 99.999; vitalício = `durationType` vitalicio + `days` 99999 | OBRIG | `guia/modo_ia` L1098; `avancado_simples` L90 |
| durationType | enum | vitalicio \| … | OBRIG em `charge` | `avancado_simples` L77 |
| pricing.baseAmountMinor | inteiro (centavos da moeda base) | faixa da §3 | OBRIG com `mode = custom` | `alterar_fluxo`; `ler_fluxo`; `guia/fluxo_basico` L586 |
| pricing.prices[] | {moeda, modo, amountMinor} | `converted` \| `fixed` | opc | `guia/fluxo_basico` L586 |
| estoqueProdutoId | Id24 | FK → ProdutoDeEstoque; escolhido no painel | opc | `guia/estoque` L452 |

### 1.8 Cliente (lead)

| Atributo | Tipo | Restrição | Obrig | Fonte |
|---|---|---|---|---|
| id | string | id de `listar_conversas` | — | `campos.md` L169 |
| nome | string | escolhido pelo próprio cliente no Telegram | — | `guia/clientes_e_vendas` L193 |
| botId | Id24 | FK → Bot | — | `tools.ler_cliente` (desc) |
| fluxoId | Id24 | FK → Fluxo | — | `tools.ler_cliente` (desc) |
| entrouEm | data | — | — | `tools.ler_cliente` (desc: "quando entrou") |
| ultimaInteracao | data | — | — | `tools.ler_cliente` |
| compras | inteiro | `stats.totalPurchases` | — | `guia/clientes_e_vendas` L198 |
| totalGasto | inteiro (centavos) | — | — | `tools.ler_cliente` |
| valorPendente | inteiro (centavos) | — | — | `tools.ler_cliente` |
| isVip | boolean | derivado de compra; não se dá VIP na mão | — | `guia/clientes_e_vendas` L203 |
| vipExpiresAt | data | vence sozinho | — | `guia/clientes_e_vendas` L198 |
| vipPlano | string | — | — | `tools.ler_cliente` (desc: "plano e ate quando") |
| bloqueado | boolean | bloqueio cancela ofertas agendadas | — | `campos.md` L145 |
| bloqueouOBot | boolean | quem bloqueou fica fora de remarketing | — | `tools.ler_cliente`; `guia/remarketing` L1260 |
| funilPausadoAte | data | pausa fixa de 1 hora | — | `guia/modo_ia` L1190; `campos.md` L344 |
| origem | objeto | campanha, fonte, posicionamento | — | `tools.vendas_por_origem`; `guia/links_e_anuncios` L908 |

### 1.9 Venda / Cobrança

| Atributo | Tipo | Restrição | Obrig | Fonte |
|---|---|---|---|---|
| id | Id24 | — | — | padrão de id de lista |
| clienteId | string | FK → Cliente | OBRIG | `tools.cobrar_no_chat` (`leadId`) |
| botId | Id24 | FK → Bot | — | `tools.listar_vendas` (desc) |
| fluxoId | Id24 | FK → Fluxo | — | `tools.listar_vendas` (desc) |
| plano | string | nome do plano | — | `tools.listar_vendas` (desc) |
| valor | inteiro (centavos) | `valorCentavos`; faixa da §3 | OBRIG em `cobrar_no_chat` | `campos.md` L170 |
| descricao | string | visível ao cliente | OBRIG em `cobrar_no_chat` | `campos.md` L171 |
| gatewayId | string | FK → Gateway | OBRIG em `cobrar_no_chat` | `campos.md` L172 |
| situacao | enum | `paid` \| `pending` \| `expired` \| `refunded` | — | `tools.listar_vendas` (desc) |
| meio | enum | pix \| cartao \| cripto \| spei \| outras_moedas \| stars | — | `tools.listar_vendas` (desc) |
| tipo | enum | venda \| upsell \| downsell \| remarketing \| … | — | `tools.listar_vendas` (desc) |
| geradaEm / pagaEm | data | — | — | `tools.listar_vendas` (desc) |
| entrega.tipo | enum | nada \| mensagem \| link \| grupo \| galeria | opc | `campos.md` L81 |
| entrega.texto / url / grupoId / galeriaIds | — | conforme o tipo | opc | `campos.md` L84-L103 |
| chaveDoEnvio | string | idempotência: repetir não gera segunda cobrança | opc | `campos.md` L111 |

### 1.10 Acesso (entitlement a grupo/canal)

| Atributo | Tipo | Restrição | Obrig | Fonte |
|---|---|---|---|---|
| _id | string | `_id` de `listar_acessos` | — | `campos.md` L646 |
| clienteId | string | FK → Cliente | OBRIG | `tools.listar_acessos` (desc) |
| grupoId | string | FK → Grupo | opc (filtro) | `tools.listar_acessos` (`grupoId`) |
| botId | Id24 | FK → Bot que entregou | — | `tools.listar_acessos` (`botId`) |
| plano | string | nome exato | — | `tools.listar_acessos` (`plano`) |
| situacao | enum | `pending` \| `active` \| `left` \| `removed` \| `expired` | — | `tools.listar_acessos` (desc) |
| conviteEnviadoEm | data | — | — | `tools.listar_acessos` (desc) |
| entrouEm | data | — | — | `tools.listar_acessos` (desc) |
| valeAte | data | só em plano com duração | — | `tools.listar_acessos` (desc: "ate quando vale") |

Convite é de uso único (`cobrar_no_chat` desc: "convite de uso unico"). Link de convite nunca aparece na leitura (`guia/clientes_e_vendas` L192).

### 1.11 Grupo / Canal

| Atributo | Tipo | Restrição | Obrig | Fonte |
|---|---|---|---|---|
| chatId | string | — | OBRIG em `criar_grupo_pela_conta` | `cs_sch2.txt` L384; `campos.md` L654 |
| tipo | enum | `canal` \| `grupo` | OBRIG | `cs_sch2.txt` L244 |
| nome | string | ≤128 caracteres | OBRIG | `cs_sch2.txt` L250 |
| botAdmin | boolean | bot precisa ser admin com permissão de convidar | — | `guia/entrega_e_pagamento` L399 |
| fluxoId / botId | Id24 | um dos dois obrigatório em `criar_grupo_pela_conta` | OBRIG | `cs_sch2.txt` L254-L258 |

### 1.12 ProdutoDeEstoque e ItemDeEstoque

Produto:

| Atributo | Tipo | Restrição | Obrig | Fonte |
|---|---|---|---|---|
| id | Id24 | — | — | `campos.md` L10 |
| nome | string | — | OBRIG | `cs_sch2.txt` L146 |
| mensagemDeEntrega | string | marcadores `{item}`, `{produto}`, `{nome}` | opc | `cs_sch2.txt` L151 |
| alertaAbaixoDe | inteiro | aviso de estoque baixo | opc | `cs_sch2.txt` L155 |
| maximoPorCompra | inteiro\|null | 1 = sem escolha de quantidade | opc | `cs_sch2.txt` L162 |
| disponiveis / reservados / vendidos / aguardando | inteiro | contadores | — | `guia/estoque` L464-L467 |
| limiteDeCriacao | inteiro | 20 por dia | — | `tools.criar_estoque` (desc) |

Item: `id`, `conteudo` (uma conta/chave/código por linha, ≤2.000 caracteres), `estado` ∈ disponivel \| reservado \| vendido, `reservaExpiraEm` (≈30 min) — `guia/estoque` L451, L455, L474.

### 1.13 Link de redirecionamento

| Atributo | Tipo | Restrição | Obrig | Fonte |
|---|---|---|---|---|
| id | Id24 | — | — | `campos.md` L397 |
| nome | string | — | OBRIG | `tools.criar_link` (desc) |
| flows[] | {fluxoId, peso} | FK → Fluxo; divide tráfego por peso | OBRIG | `tools.criar_link` (desc) |
| protecao | enum | `cloakerV2` \| `cloakerV3`; exige `shk` no anúncio | opc | `tools.criar_link`; `guia/links_e_anuncios` L915, L934 |
| utm* | string | default quando o clique chega sem UTM | opc | `guia/links_e_anuncios` L917 |
| dominio | string | próprio ou `phantoms.group`; nunca `sharkbot.com.br` | OBRIG | `guia/links_e_anuncios` L913 |
| codigo | string | abre em `/l/<código>` | — | `guia/links_e_anuncios` L908 |

### 1.14 Remarketing

| Atributo | Tipo | Restrição | Obrig | Fonte |
|---|---|---|---|---|
| id | Id24 | — | — | `campos.md` L24 |
| nome | string | — | OBRIG | `tools.criar_remarketing` (desc) |
| flows[] | Id24[] | FK → Fluxo | OBRIG | `tools.criar_remarketing` (desc) |
| audience | enum | todos \| já comprou \| nunca comprou \| cobrança sem compra \| acesso vencido \| membros de grupo | OBRIG | `guia/remarketing` L1257 |
| messages[] \| flowNodes+flowEdges | — | `type: n8n` usa o quadro | opc | `tools.criar_remarketing` (desc) |
| status | enum | rascunho \| agendado \| pausado \| disparando \| concluído | — | `guia/remarketing` L1265-L1268 |
| schedule | objeto | alterado só por ferramenta própria | opc | `guia/remarketing` L1267 |
| estimatedReach | inteiro | recalculado por `alcance_do_remarketing` | — | `guia/remarketing` L1284 |
| lastError | string | pausa a campanha em erro de cobrança | — | `guia/remarketing` L1277 |

### 1.15 Gateway

| Atributo | Tipo | Restrição | Obrig | Fonte |
|---|---|---|---|---|
| id | string | — | OBRIG em `cobrar_no_chat` | `campos.md` L172 |
| provider | string | usado como filtro em `listar_vendas` | — | `cs_sch2.txt` L188 |
| ativo | boolean | sem gateway ativo o fluxo não cobra | — | `guia/entrega_e_pagamento` L407 |
| prioridade | inteiro | 1 = principal; falha cai para o próximo | — | `tools.listar_gateways` (desc) |
| fluxoIds[] | Id24[] | vazio = todos | — | `tools.listar_gateways` (desc) |

Credencial nunca é lida nem escrita pela API (`guia/entrega_e_pagamento` L409).

### 1.16 PerfilDeRastreamento (pixel)

`id`, plataforma ∈ facebook \| tiktok \| kwai \| x \| xtracky (+ UTMify), eventos ligados ∈ PageView \| ViewContent \| Lead \| InitiateCheckout \| Purchase, fluxoIds[] ligados, pausado (boolean) — `guia/pixels` L1201, L1209-L1223. Nenhuma plataforma recebe reembolso (L1219).

### 1.17 BioLink

`slug` (3 a 50, `[a-z0-9-]`, OBRIG, abre em `/b/<slug>`), `nome`, `dominio` (opcional) — `cs_sch2.txt` L35-L46. Limite 10 por conta (`guia/limites` L849).

### 1.18 Mídia

`url` (≤50 MB) ou `base64` (≤20 MB), `nome` com extensão — `cs_sch2.txt` L126-L136. Limite 100 por hora por conta (`tools.enviar_midia` desc).

### 1.19 Postagem / FilaDePostagens

`nome`, `botId`, `chatId`, `intervalo` (padrão 1), `unidade` ∈ minutos \| horas \| dias, `postagens[]` (≤60, cada com `texto`, `midiaUrl`, `botoes[]`), `voltas` (2 a 30), `espera`, `unidadeDaEspera` — `cs_sch2.txt` L441-L518.

### 1.20 Domínio próprio

`dominio` sem `http` — `cs_sch2.txt` L273. Limite 5 por dia (`guia/limites` L858).

---

## 2. Relações

| # | De → Para | Cardinalidade | Chave estrangeira | Fonte |
|---|---|---|---|---|
| R1 | Conta → Bot | 1:N (teto 50) | `bot.contaId` | `guia/limites` L846 |
| R2 | Conta → Fluxo | 1:N (teto 50) | `fluxo.contaId` | `guia/limites` L846 |
| R3 | Conta → Conexão | 1:N | `conexao.contaId` | `guia/limites` L853 (soma "todas as chaves") |
| R4 | Bot ↔ Fluxo | N:N via `ligar_bot_ao_fluxo`/`alternar_bot_no_fluxo`; **N:1 no Modo IA** ("o fluxo aceita um bot so") | `fluxo.botsLigados[]` | `tools.ligar_bot_ao_fluxo` (desc) |
| R5 | Fluxo → Bloco | 1:N | `bloco.fluxoId` | `guia/avancado_simples` L52 |
| R6 | Bloco → Edge | 1:N (saídas) e N:1 (entradas) | `edge.source`, `edge.target` | `guia/avancado_simples` L123 |
| R7 | Fluxo → Plano | 1:N | `plano.fluxoId` | `guia/fluxo_basico` L594 |
| R8 | Plano → ProdutoDeEstoque | N:1 | `plano.estoqueProdutoId` | `guia/estoque` L452 |
| R9 | ProdutoDeEstoque → ItemDeEstoque | 1:N | `item.produtoId` | `guia/estoque` L451 |
| R10 | Cliente → Venda | 1:N | `venda.clienteId` | `campos.md` L169 |
| R11 | Cliente → Acesso | 1:N | `acesso.clienteId` | `tools.listar_acessos` |
| R12 | Venda → Acesso | 1:1 (só entrega grupo/canal) | `acesso.vendaId` | `guia/clientes_e_vendas` L214 |
| R13 | Venda → Gateway | N:1 | `venda.gatewayId` | `campos.md` L172 |
| R14 | Fluxo ↔ Gateway | N:N | `gateway.fluxoIds[]` | `tools.listar_gateways` |
| R15 | Link → Fluxo | N:N com peso | `link.flows[]` | `tools.criar_link` |
| R16 | Remarketing → Fluxo | N:N | `remarketing.flows[]` | `tools.criar_remarketing` |
| R17 | Fluxo ↔ PerfilDeRastreamento | N:N | `perfil.fluxoIds[]` | `guia/pixels` L1201 |
| R18 | Bot → Grupo | N:N (admin) | `grupo.botId` | `guia/entrega_e_pagamento` L399 |
| R19 | FilaDePostagens → Bot / Grupo | N:1 | `fila.botId`, `fila.chatId` | `cs_sch2.txt` L445-L451 |
| R20 | Cliente → Bloqueio | 1:1 (estado no próprio cliente) | `cliente.bloqueado` | `campos.md` L145 |
| R21 | Cliente → PausaDeFunil | 1:1 temporal | `cliente.funilPausadoAte` | `guia/modo_ia` L1190 |
| R22 | BioLink → Domínio | N:1 | `biolink.dominio` | `cs_sch2.txt` L45 |
| R23 | Link → Domínio | N:1 | `link.dominio` | `guia/links_e_anuncios` L913 |

Nenhuma relação tem `ON DELETE` documentado — ver §9 H31.

---

## 3. Invariantes

Cada número do schema é regra dura. Onde o número não aparece no inputSchema, a fonte é o guia e o campo correspondente é marcado `[sem campo no schema]`.

| # | Invariante | Valor | Onde vale | Fonte |
|---|---|---|---|---|
| I1 | Preço mínimo de qualquer oferta | 100 centavos (R$ 1,00) | todo plano, toda cobrança | `guia/limites` L848; `modo_ia` L1098 (`priceCents` de 100) |
| I2 | Preço máximo | 1.000.000 centavos no plano | `plans[].pricing.baseAmountMinor` | **[DIVERGÊNCIA]** ver §3.1 |
| I3 | Preço máximo de produto do Modo IA | 100.000.000 centavos | `products[].priceCents` | `guia/modo_ia` L1098 |
| I4 | `maximoPorCompra` | inteiro; 1 = sem escolha de quantidade; sem teto numérico no schema | ProdutoDeEstoque | `cs_sch2.txt` L162 |
| I5 | `alertaAbaixoDe` | inteiro; dispara aviso ao vendedor | ProdutoDeEstoque | `cs_sch2.txt` L155 |
| I6 | `limitePorMinuto` | 300 pedidos/min por conta, somando todas as chaves; cada ferramenta conta 2 ou mais | Conta | `guia/limites` L853 |
| I7 | `maxAtivas` | 5 — só vale para conexões de Telegram (bots e canais/grupos por dia); **não** é o teto de chaves | Conexão do Telegram | `guia/limites` L858 |
| I8 | `validadeDaEscritaEmDias` | 90 — chave com permissão de alterar | Conexão | `guia/limites` L861 |
| I9 | Limite de alterações | 30/min e 300/dia, todas as chaves juntas | Conta | `guia/limites` L858 |
| I10 | Teto de fluxos | 50 | Conta | `guia/limites` L846 |
| I11 | Teto de bots | 50 | Conta | `guia/limites` L846 |
| I12 | Teto de BioLinks | 10 | Conta | `guia/limites` L849 |
| I13 | Criação de estoque | 20 por dia | Conta | `tools.criar_estoque` |
| I14 | Envio de mídia | 100 por hora; 50 MB por link, 20 MB em base64 | Conta | `tools.enviar_midia`; `guia/limites` L857 |
| I15 | Reposição de estoque | 5.000 itens por vez, 2.000 caracteres por item, item repetido não entra | ProdutoDeEstoque | `guia/estoque` L474 |
| I16 | Reserva de item | ≈30 min, depois volta à lista | ItemDeEstoque | `guia/estoque` L455 |
| I17 | Teto de tempo de espera | 1.440 min (24 h) em Gatilho, Botões, Downsell e `not_paid` | Bloco | `avancado_simples` L88; `FLUXO.md` L168 |
| I18 | `notPaidTimeoutMinutes` | 5 a 15 no desenho recomendado | Bloco `charge` | `avancado_simples` L77 |
| I19 | `value` de botão | `btn_` + `[a-z0-9_]`, ≤60, único no fluxo | Bloco `buttons` | `guia/fluxo_avancado` L69 |
| I20 | Pausa do funil por resposta humana | 1 hora fixa, não configurável | Cliente | `guia/modo_ia` L1190 |
| I21 | Produtos por fluxo IA | até 10; `days` de 1 a 99.999 | Fluxo IA | `guia/modo_ia` L1098 |
| I22 | BioLink slug | 3 a 50, `[a-z0-9-]` | BioLink | `cs_sch2.txt` L35 |
| I23 | Postagens por fila | até 60; `voltas` 2 a 30 | FilaDePostagens | `cs_sch2.txt` L505-L509 |
| I24 | Peso de fluxo no link | inteiro, divide tráfego | Link | `tools.criar_link` |
| I25 | `chaveDoEnvio` | repetir o valor não duplica envio nem cobrança | Venda, mensagem | `campos.md` L111, L364 |
| I26 | Bloco com o mesmo id em edição | completado com o atual, não recriado | Bloco | `alterar_fluxo` (desc) |
| I27 | Bloco omitido em edição | sai do fluxo | Bloco | `alterar_fluxo` (desc) |
| I28 | Leitura corta a lista em 80 blocos | quadro maior que 80 só se edita no painel | Bloco | `alterar_fluxo`; `guia/remarketing` L1251 |
| I29 | `price` não é preço com `pricing.mode = custom` | o cobrado é `pricing.baseAmountMinor` | Plano | `alterar_fluxo` (desc); `guia/fluxo_basico` L588 |
| I30 | Valor mascarado devolvido | mantém o atual; mascarado na criação é recusado | qualquer campo oculto | `guia/limites` L887 |
| I31 | Campanha rodando por fluxo | uma só | Remarketing | `guia/remarketing` L1270 |
| I32 | Pedido de agenda idêntico em <10 min | volta `repetida: true` e não agenda | Remarketing | `guia/remarketing` L1269 |

### 3.1 DIVERGÊNCIA — I2 (maximoCentavos)

O schema de `alterar_estoque` traz `maximoPorCompra` (unidades por compra), não um `maximoCentavos`. O único teto em centavos que o guia publica é o de produto do Modo IA (100.000.000, `guia/modo_ia` L1098) e o mínimo global de 100 (`guia/limites` L848). Não há, em nenhum artefato lido, um campo `maximoCentavos: 1000000` em `plans[].pricing.baseAmountMinor` nem em `valorCentavos` de `cobrar_no_chat` — o inputSchema de `cobrar_no_chat` só diz "Limites em `opcoes_de_cobranca`" (`campos.md` L170). O teto de 1.000.000 centavos fica como **DESCONHECIDO** (H01) até `opcoes_de_cobranca` ser lido.

---

## 4. Tenancy

A conta é a raiz única de escopo. Toda entidade da §1 pende dela, direta ou indiretamente, e a credencial de API nunca atravessa conta.

| Mecanismo | Como escopa | Fonte |
|---|---|---|
| Chave/conexão | pertence a uma conta; modo `Só ler` ou `Ler e alterar`; `alteraAConta` lido em `sobre_a_conta` | `guia/limites` L862 |
| Áreas da conexão | libera por área (fluxos, links, bots, clientes, conversas, estoque, biolinks, grupos…) | `guia/limites` L862; `campos.md` L131 |
| Permissão por ferramenta | cada tool declara a permissão exigida (`fluxos:escrever`, `links:escrever`, `clientes:pessoas`, `acessos:escrever`, `conversas:cobrar`…) | `campos.md` (linha `desc` de cada tool) |
| Cota | todos os limites da §3 são "por conta", nunca por chave | `guia/limites` L853-L858 |
| Equipe | existe no painel; a API não mexe | `guia/limites` L898; `cs_all` L1020 |
| Bot | preso à conta; `livre` = ativo + token válido + fora de fluxo | `tools.listar_bots` |
| Fluxo / link / remarketing | presos à conta; link só em domínio próprio ou `phantoms.group` | `guia/links_e_anuncios` L913 |
| Cliente | preso ao bot e ao fluxo de entrada | `tools.ler_cliente` |

Não há workspace, subconta nem multi-conta documentado: a unidade de isolamento é a conta do vendedor. `sobre_a_conta` só devolve uma conta, a da conexão em uso (desc). Compartilhamento de fluxo entre contas, herança de cota entre contas e troca de conta sem nova conexão → §9.

---

## 5. Modelo de dinheiro

| Regra | Valor | Fonte |
|---|---|---|
| Unidade | centavo inteiro | `campos.md` L170 (`valorCentavos`: "R$ 19,90 = 1990"); `modo_ia` L1125 (`priceCents: 2990` = R$ 29,90) |
| Faixa mínima | 100 centavos | `guia/limites` L848 |
| Faixa máxima | 1.000.000 centavos no plano; 100.000.000 em produto IA | §3.1 (H01) |
| Moeda | reais por padrão; moeda base quando `pricing.mode = custom` | `alterar_fluxo`; `guia/fluxo_basico` L586 |
| Conversão de moeda | `converted` usa a cotação na hora da compra; `fixed` cobra `amountMinor` fixo | `guia/fluxo_basico` L586 |
| Taxa | "a taxa da plataforma"; varia com valor e forma de pagamento e **não** aparece na lista de vendas | `cobrar_no_chat`; `cs_all` L233 |
| Quem retém | a plataforma, na aprovação; saque é do painel, a API não faz | `cobrar_no_chat`; `guia/entrega_e_pagamento` L409 |
| Gateway de teste | aprova e entrega, não conta no faturamento | `guia/entrega_e_pagamento` L408 |
| Reembolso | `situacao = refunded`; nenhuma plataforma de pixel recebe reembolso | `tools.listar_vendas`; `guia/pixels` L1219 |
| Reserva sem dinheiro | item de estoque reservado por ≈30 min; pagamento após o vencimento deixa a venda em `aguardando` e ela é entregue na reposição, por ordem de pagamento | `guia/estoque` L455-L456 |

Fórmula de receita líquida por venda: `valor − taxa(valor, meio)`, ambos desconhecidos em número (§9 H02).

---

## 6. Modelo de acesso / entitlement

| Fase | Evento | Efeito | Fonte |
|---|---|---|---|
| Nascimento | venda paga com `entrega.tipo = grupo` | cria Acesso `pending` + convite de uso único | `guia/clientes_e_vendas` L214; `cobrar_no_chat` |
| Ativação | cliente entra no grupo | Acesso → `active` | `tools.listar_acessos` (desc) |
| Vigência | `valeAte` do plano | acesso vale até a data | `tools.listar_acessos` |
| Expiração | data vence | Acesso → `expired`; mensagem de expiração e saída do grupo | `guia/entrega_e_pagamento` L400 |
| Saída voluntária | cliente sai | Acesso → `left` | `tools.listar_acessos` |
| Revogação manual | `remover_acesso` | Acesso → `removed`; sem reembolso, sem apagar cadastro | `campos.md` L646; `guia/clientes_e_vendas` L219 |
| Reenvio | `reenviar_acesso` / `reenviar_acessos_em_massa` | novo convite; público `em_dia` \| `vencidos` \| `todos` | `campos.md` L646-L657 |
| Renovação | nova compra do mesmo plano | renova `valeAte`; renovação recusada também expira | `FLUXO.md` F7 (L290) |
| VIP | derivado da compra, vence sozinho; não se concede na mão | `status.isVip` + `vipExpiresAt` | `guia/clientes_e_vendas` L198, L203 |
| Bloqueio | `bloquear_cliente` | bot para de atender; ofertas agendadas canceladas; remarketing pula | `campos.md` L145; `guia/remarketing` L1260 |

O entitlement é **por venda e por plano**, não por cliente: `acesso.plano` é nome exato de `resumo_dos_acessos`. Não existe acesso avulso sem venda, exceto o criado por `cobrar_no_chat` com `entrega.tipo = grupo`.

---

## 7. Ligação com FLUXO.md

| Estado | Entidades tocadas | Fonte |
|---|---|---|
| E01 `START` | Bot, Fluxo, Cliente (cria/retoma), Bloco `start` | `FLUXO.md` L19 |
| E02 `APRESENTACAO` | Bloco de comunicação | L20 |
| E03 `MENSAGEM_INICIAL_BASICO` | Fluxo.initial, Plano | L21 |
| E04 `MINI_APP` | Fluxo.initial.miniApp | L22 |
| E05 `PREVIA` | Mídia | L23 |
| E06 `OFERTA_IA_ABERTURA` | Fluxo IA, Produto IA | L24 |
| E07 `AGUARDANDO_CLIQUE` | Bloco `buttons` | L30 |
| E08 `AGUARDANDO_RESPOSTA` | Bloco `user_input` | L31 |
| E09 `AGUARDANDO_GATILHO` | Bloco `condition` | L32 |
| E10 `AGUARDANDO_PAGAMENTO` | Venda `pending`, Gateway, Plano, ItemDeEstoque (reserva) | L33 |
| E11–E16 (ofertas, bump, upsell, downsell) | Plano, Venda `tipo`, Bloco `charge` | L101-L112 |
| E17 recuperação | Venda `pending`, Venda `expired` | L284 |
| E18 pagamento aprovado | Venda `paid`, Acesso, ProdutoDeEstoque (item → vendido), PerfilDeRastreamento (Purchase) | L288; `guia/pixels` L1215 |
| E19 entrega | Acesso, Grupo, Link, Mensagem, ItemDeEstoque | L397 |
| E20 assinatura vigente | Acesso `active`, Cliente VIP | L400 |
| E21 vencimento | Acesso `expired`, Cliente VIP vencido | L290 |
| E22 estoque esgotado | ProdutoDeEstoque.disponiveis = 0 | `guia/estoque` L455 |
| E23 sem gateway | Gateway, Fluxo | L407 |
| E24–E30 erro | Fluxo, Bloco, Bot | L132-L149 |
| E31 sem crédito de IA | Conta (crédito) | L69 |
| E32–E35 terminais | Fluxo, Venda | L75-L78 |

---

## 8. Diagrama

```mermaid
erDiagram
  CONTA ||--o{ CONEXAO : emite
  CONTA ||--o{ BOT : possui
  CONTA ||--o{ FLUXO : possui
  CONTA ||--o{ LINK : possui
  CONTA ||--o{ REMARKETING : possui
  CONTA ||--o{ PRODUTO_ESTOQUE : possui
  CONTA ||--o{ BIOLINK : possui
  CONTA ||--o{ DOMINIO : conecta
  CONTA ||--o{ PERFIL_RASTREAMENTO : possui
  CONTA ||--o{ CLIENTE : atende
  FLUXO ||--o{ BLOCO : contem
  BLOCO ||--o{ EDGE : sai_de
  BLOCO ||--o{ EDGE : entra_em
  FLUXO ||--o{ PLANO : oferta
  PLANO }o--|| PRODUTO_ESTOQUE : entrega
  PRODUTO_ESTOQUE ||--o{ ITEM_ESTOQUE : guarda
  FLUXO }o--o{ BOT : ligado
  FLUXO }o--o{ GATEWAY : aceita
  FLUXO }o--o{ LINK : destino
  FLUXO }o--o{ REMARKETING : destino
  FLUXO }o--o{ PERFIL_RASTREAMENTO : rastreia
  BOT }o--o{ GRUPO : administra
  CLIENTE ||--o{ VENDA : gera
  CLIENTE ||--o{ ACESSO : tem
  VENDA ||--|| ACESSO : libera
  VENDA }o--|| GATEWAY : cobra_por
  GRUPO ||--o{ ACESSO : concede
  BOT ||--o{ ACESSO : entrega
  FILA_POSTAGEM }o--|| BOT : publica_por
  FILA_POSTAGEM }o--|| GRUPO : publica_em
  BIOLINK }o--o| DOMINIO : abre_em
  LINK }o--o| DOMINIO : abre_em

  CONTA {
    string id
    string nome
    string fuso
    string moeda
    boolean alteraAConta
  }
  CONEXAO {
    string modo
    string[] areas
    int validadeDaEscritaEmDias
  }
  FLUXO {
    string id
    string name
    string mode
    string status
  }
  PLANO {
    string _id
    string name
    int price
    int days
    int baseAmountMinor
  }
  VENDA {
    string id
    int valorCentavos
    string situacao
    string meio
    string tipo
    date pagaEm
  }
  ACESSO {
    string _id
    string situacao
    date valeAte
  }
  PRODUTO_ESTOQUE {
    string id
    int alertaAbaixoDe
    int maximoPorCompra
  }
```

---

## A. Ciclo de vida da cobrança

| Sub-item | Resposta | Fonte |
|---|---|---|
| Estados | `pending` (gerada, não paga) → `paid` \| `expired` \| `refunded` | `tools.listar_vendas` (desc) |
| Duração até expirar | **DESCONHECIDO** — nenhum prazo de PIX ou de cobrança no guia nem no schema | H03 |
| Retentativa | Sim, por outro gateway: se o principal falha ao gerar, tenta o próximo por prioridade | `guia/entrega_e_pagamento` L405; `listar_gateways` |
| Retentativa de cobrança já gerada | **DESCONHECIDO** — só existe a oferta de recuperação (`not_paid`) com cobrança nova, não uma retentativa do mesmo PIX | `FLUXO.md` L284; H04 |
| Quem pode cancelar | **DESCONHECIDO** — a API não apaga nem cancela venda (`guia/limites` L899 "Não exclui nada") | H05 |
| Dispara recuperação | `notPaidTimeoutMinutes` (5 a 15 recomendado) esgotando → saída `not_paid` | `avancado_simples` L77; `FLUXO.md` F1 |
| Entitlement com cobrança pendente | **Nada é entregue**: a entrega só ocorre na aprovação; no estoque, o item fica `reservado` por ≈30 min e, sem item, nem cobrança é gerada | `guia/estoque` L455; `guia/entrega_e_pagamento` L397 |
| Cobrança que vence com item reservado | item volta à lista em ≈30 min | `guia/estoque` L455 |
| Pagamento após a reserva vencer | venda fica `aguardando`, entregue na reposição por ordem de pagamento | `guia/estoque` L456 |
| Idempotência | `chaveDoEnvio` repetida não gera segunda cobrança | `campos.md` L111 |

**Veredito A: parcial.** Estados, gatilho de recuperação, fallback de gateway e comportamento do estoque têm fonte; TTL de expiração, cancelamento e retentativa do mesmo PIX não têm.

## B. Acesso em falha de pagamento

| Sub-item | Resposta | Fonte |
|---|---|---|
| Momento exato da concessão | só depois do pagamento aprovado | `guia/entrega_e_pagamento` L397 |
| Existe acesso antes de pagar | não; o convite nasce `pending` na aprovação | `guia/clientes_e_vendas` L214 |
| Revogação na expiração | sim: Acesso → `expired` | `guia/entrega_e_pagamento` L400 |
| Carência após vencimento | **DESCONHECIDO** — não há janela de carência publicada | H06 |
| Atraso do kick do grupo | **DESCONHECIDO** — o guia diz "tirar a pessoa do grupo" sem prazo; o único prazo análogo é a pausa de funil de 1 h | `guia/entrega_e_pagamento` L400; H07 |
| Antecedência do aviso de vencimento | **DESCONHECIDO** — o fluxo "pode avisar antes do vencimento", sem número | `guia/entrega_e_pagamento` L400; H08 |
| Pagamento tardio após expulsão | **DESCONHECIDO** | H09 |
| Revogação manual | `remover_acesso` marca `removed` e o bot remove na hora | `campos.md` L646; `guia/clientes_e_vendas` L219 |
| Plano vitalício | `days` 99999 + `durationType` vitalicio não vence | `avancado_simples` L90 |
| Falha de entrega | bot fora do grupo ou sem permissão: paga e não recebe; aparece em `diagnostico_da_conta` | `guia/entrega_e_pagamento` L399 |

**Veredito B: parcial.** Concessão, revogação na expiração e revogação manual têm fonte; carência, atraso do kick e aviso prévio não.

## C. Semântica de merge do `alterar_fluxo`

| Sub-item | Resposta | Fonte |
|---|---|---|
| Forma geral | envie só o que muda; dentro de um objeto, só o que muda | `campos.md` L62; `guia/limites` L889 |
| Tratamento de ids em lista | item com o mesmo `_id` ou `id` de um atual é **completado com o atual**, não recriado | `campos.md` L62; `alterar_fluxo` |
| Lista como um todo | fica com a ordem e o tamanho enviados | `campos.md` L62 |
| Item novo | entra (sem id correspondente, é criado) | derivado de `campos.md` L62 |
| Item removido | sai; "bloco que voce nao mandar SAI do fluxo" | `alterar_fluxo` (desc) |
| Reordenação | a ordem enviada é a gravada | `campos.md` L62 |
| Leitura prévia | obrigatória: "leia antes com `ler_fluxo` completo=true, mude e mande a lista toda" | `alterar_fluxo` |
| Corte de leitura | resumo corta em 80 blocos; quadro maior só no painel | `alterar_fluxo`; `guia/remarketing` L1251 |
| Valor mascarado devolvido | mantém o atual; mascarado na criação é recusado | `guia/limites` L887 |
| Validação pós-escrita | a resposta traz `avisos` (saída sem ligação, quem paga sem entrega); corrigir antes de encerrar | `alterar_fluxo`; `criar_fluxo` |
| Edição concorrente — campo de versão/ETag | **DESCONHECIDO** — não existe no inputSchema nem no guia | H10 |
| Edição concorrente — lost update | **DESCONHECIDO**; só há a proteção processual de ler antes | H11 |
| Edição concorrente no painel | o painel recusa salvar por cima de versão mais nova, mas isso é do editor do Modo IA, não do `alterar_fluxo` | `guia/modo_ia` L1121 |
| Ids gerados pelo autor | bloco novo usa `id` inventado, único no fluxo | `avancado_simples` L54 |
| Efeito no lead em curso | "a mudança vale na hora pros leads" | `alterar_fluxo` |

**Veredito C: parcial.** Merge, remoção, reordenação, ids e corte de leitura têm fonte; concorrência (versão/ETag, lost update) não.

---

## 9. DESCONHECIDO

| # | Lacuna | Teste black-box que resolve |
|---|---|---|
| H01 | Teto real de `plans[].pricing.baseAmountMinor` e de `valorCentavos` (o guia só publica o mínimo de 100) | `opcoes_de_cobranca`; cobrar 1.000.001 centavos e ver a recusa |
| H02 | Percentual e valor fixo da taxa por meio | Comparar `valor` de venda com o extrato da carteira no painel |
| H03 | TTL de cobrança `pending` até virar `expired` | Gerar PIX e não pagar; amostrar `listar_vendas` em intervalos |
| H04 | Se existe retentativa da mesma cobrança (mesmo PIX/código) | Pagar depois do `expired` e ver se a mesma venda vira `paid` |
| H05 | Se e quem pode cancelar cobrança pendente | Tentar `alterar_*`/ferramenta de venda com `situacao = pending` |
| H06 | Janela de carência entre vencimento e expulsão | Deixar um acesso vencer e medir o tempo até o kick |
| H07 | Atraso real do kick do grupo após `expired` | idem H06, cronometrado |
| H08 | Antecedência e número de avisos de vencimento | Configurar aviso e observar quantos dias antes chega |
| H09 | O que ocorre com pagamento tardio de quem já foi expulso | Pagar após `expired` e ver se o acesso reabre |
| H10 | Se `alterar_fluxo` aceita versão/ETag/`If-Match` | Enviar `dados` com campo de versão e ver se recusa divergência |
| H11 | Comportamento em lost update (dois escritores) | Duas chamadas com a mesma leitura-base; a segunda sobrescreve ou mescla? |
| H12 | Se a conta pode ter mais de um fuso/moeda por fluxo | Criar fluxo com `pricing.baseCurrency` diferente do fuso da conta |
| H13 | Se existe workspace/subconta ou fluxo compartilhado entre contas | Criar conexão em outra conta e tentar ler o mesmo `fluxoId` |
| H14 | `ON DELETE` das relações da §2 (apagar fluxo com acesso ativo, etc.) | Apagar no painel e reler as entidades dependentes |
| H15 | Teto de `maximoPorCompra` e de `alertaAbaixoDe` | Enviar valores extremos em `alterar_estoque` |
| H16 | Se `alertaAbaixoDe` é por produto ou por conta | Dois produtos com o mesmo limiar e observar o aviso |
| H17 | Se reserva de estoque é ajustável | Ver H16 de `FLUXO.md`; medir com cronômetro |
| H18 | Se `validadeDaEscritaEmDias` é fixo em 90 ou configurável | Criar chave de escrita e ler o vencimento devolvido |
| H19 | Se `maxAtivas` conta chaves ou só conexões do Telegram | Criar 6 conexões de API na mesma conta |
| H20 | Se `limitePorMinuto` conta por chave ou por conta | Disparar 300 chamadas por duas chaves distintas |
| H21 | Rate limit devolve 429 ou erro de negócio | Estourar `limitePorMinuto` e ler o corpo |
| H22 | Se o peso de fluxo no link tem faixa | Enviar pesos 0, negativo e 10^9 |
| H23 | Se link com dois fluxos garante a mesma pessoa no mesmo bot | Clicar várias vezes com o mesmo `shk` e ver o destino |
| H24 | Se `chaveDoEnvio` tem janela de retenção | Repetir a mesma chave depois de horas |
| H25 | Se `refunded` rebaixa o acesso automaticamente | Marcar reembolso e ler `listar_acessos` |
| H26 | Se reembolso parcial existe | Ver `listar_vendas` após reembolso parcial no gateway |
| H27 | Se VIP e Acesso são a mesma coisa | Comparar `vipExpiresAt` com `acesso.valeAte` |
| H28 | Se um cliente pode ter dois acessos ao mesmo grupo | Comprar o mesmo plano duas vezes e ler `listar_acessos` |
| H29 | Se remarketing alcança lead com acesso `expired` sem plano de renovação | Disparar para público `vencido` e ver a entrega |
| H30 | Se `pricing.prices` aceita moeda fora de `pricing.currencies` | Enviar moeda não listada |
| H31 | Se o limite de 50 fluxos conta rascunhos e arquivados | Criar 50 rascunhos e tentar o 51º |

---

ESTADO
- Degrau: 3 de N.
- Arquivo escrito: `extract/spec/MODELO.md`.
- Chaves criadas: 0. Browser: não aberto. Mutações: nenhuma.
- Entidades: 20.
- Campos com fonte: 118.
- Sub-itens sem fonte → DESCONHECIDO: 31 (H01–H31).
- Veredito: A parcial, B parcial, C parcial.
- Próximo degrau: aguardando ordem.
