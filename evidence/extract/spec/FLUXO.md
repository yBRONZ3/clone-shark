# FLUXO.md — máquina de estados do lado do lead

Escopo: comportamento do bot observável pelo lead. Fonte: exclusivamente os 21 arquivos de `extract/mcp/docs/guia/` (dump literal em `H:\Temp\opencode\cs_all.txt`, numeração de linha do dump) + `catalogo_de_blocos` para taxonomia.

Regras de leitura deste documento:
- Todo estado e toda transição cita arquivo e linha do dump. Sem fonte → DESCONHECIDO (seção 10).
- Identificador literal preservado (`paid`, `not_paid`, `accepted`, `declined`, `yes`, `no`, `success`, `timeout`, `timeoutMinutes`, `notPaidTimeoutMinutes`).
- `E.` = estado. `T.` = transição. `H.` = hipótese de teste black-box.
- Onde o guia descreve o mecanismo mas não o nome do estado interno, o nome canônico abaixo é derivação direta do trecho, não invenção.

---

## 1. Enumeração de estados

### 1.1 Entrada e apresentação

| ID | Nome canônico | Condição de entrada | Condição de saída | Fonte |
|---|---|---|---|---|
| E01 | `START` | Lead envia `/start` ao bot (`start`: "O /start do lead começa por este bloco") | Bloco `start` dispara `padrao` para o primeiro bloco do funil | catalogo_de_blocos L1 (`start`); como_funciona L260 |
| E02 | `APRESENTACAO` | Chegada ao primeiro bloco de comunicação | Termina de enviar o bloco (saída única, `padrao`) | fluxo_avancado L512; avancado_simples L57 |
| E03 | `MENSAGEM_INICIAL_BASICO` | Modo básico: `/start` entrega `initial` | Lead toca botão principal ou botão de plano | fluxo_basico L548; fluxo_que_vende L774 |
| E04 | `MINI_APP` | `initial.miniApp` configurado | Mini App fecha e a oferta aparece | fluxo_basico L549 |
| E05 | `PREVIA` | Lead toca o botão de prévias | Mídias somem após N segundos e entra a mensagem de conversão | fluxo_basico L550 |
| E06 | `OFERTA_IA_ABERTURA` | Modo IA: `/start` ("No /start o bot manda a abertura") | Primeira mensagem do lead vira turno da IA | modo_ia L1187 |

### 1.2 Espera por reação

| ID | Nome canônico | Condição de entrada | Condição de saída | Fonte |
|---|---|---|---|---|
| E07 | `AGUARDANDO_CLIQUE` | Bloco `buttons` ou Mensagem Composta com botão de funil enviado | Clique em botão (`(id do botão)`) ou `timeout` | catalogo_de_blocos (`buttons`, `timeout` "só existe se timeoutMinutes for maior que zero"); avancado_simples L65 |
| E08 | `AGUARDANDO_RESPOSTA` | Bloco `user_input` enviado ("espera o lead responder") | Resposta (`success`) ou `timeout` | catalogo_de_blocos (`user_input`) |
| E09 | `AGUARDANDO_GATILHO` | Bloco `condition` ativo, "conforme o lead reagiu ou não dentro de um prazo" | Reação dentro do prazo (`yes`) ou prazo esgotado (`no`) | catalogo_de_blocos (`condition`) |
| E10 | `AGUARDANDO_PAGAMENTO` | Bloco `charge`/`pix`/`card_payment` gerou a cobrança | Gateway aprova (`paid`) ou prazo `notPaidTimeoutMinutes` esgota (`not_paid`) | catalogo_de_blocos (`charge`); avancado_simples L112 |
| E11 | `AGUARDANDO_OFERTA` | Bloco `upsell`/`downsell`/`order_bump` apresentado | Aceite ou recusa/prazo | catalogo_de_blocos (`upsell`, `downsell`, `order_bump`) |
| E12 | `ESPERA_TEMPO` | Bloco `wait`, `typing` ou `smart_delay` | Tempo decorrido (`padrao`) | catalogo_de_blocos (`wait`, `typing`, `smart_delay`) |
| E13 | `ESPERA_OCULTA` | Lead parado sem bloco de espera; mensagem durante espera é descartada | Só o tempo libera | fluxo_avancado L518 ("Mensagem do lead durante uma espera é ignorada") |

### 1.3 Pagamento e ofertas

| ID | Nome canônico | Condição de entrada | Condição de saída | Fonte |
|---|---|---|---|---|
| E14 | `COBRANCA_GERADA` | Cobrança emitida no gateway ativo | Ver E10 | criar_e_editar L290; entrega_e_pagamento L405 |
| E15 | `ORDER_BUMP_OFERECIDO` | Bloco `order_bump` ou `orderBumps.initial` na hora de pagar | `accepted` (soma o item) / `declined` (cobra só o plano) | catalogo_de_blocos; avancado_simples L85 |
| E16 | `UPSELL_OFERECIDO` | Compra paga e etapa de upsell habilitada | `accepted`/`declined`; próxima etapa só após recusa ou compra da anterior | catalogo_de_blocos; fluxo_basico L577, L827 |
| E17 | `DOWNSELL_OFERECIDO` | Lead deu /start e não comprou, ou gerou cobrança e não pagou (`downsellPix`) | `accepted` ou prazo esgotado (`declined`, sem botão de recusar) | fluxo_que_vende L787; catalogo_de_blocos (`downsell`) |

### 1.4 Entrega e pós-venda

| ID | Nome canônico | Condição de entrada | Condição de saída | Fonte |
|---|---|---|---|---|
| E18 | `ENTREGA` | Saída `paid` de cobrança aprovada | Bloco `action`/`add_to_group` conclui e segue `padrao` | avancado_simples L78; catalogo_de_blocos (`action`, `add_to_group`) |
| E19 | `ENTREGUE_AGUARDANDO_ESTOQUE` | Venda paga sem item disponível (reserva vencida) | Reposição de estoque libera o item, por ordem de pagamento | estoque L456 |
| E20 | `ASSINATURA_ATIVA` | Plano com prazo pago | Vencimento dispara aviso, expiração e saída do grupo | entrega_e_pagamento L400; fluxo_que_vende L825 |
| E21 | `ACESSO_EM_GRUPO` | Entrega em grupo/canal aceita, situações `pending`/`active`/`left`/`removed`/`expired` | Saída, remoção ou expiração | clientes_e_vendas L214-216 |

### 1.5 Estados de erro e de parada

| ID | Nome canônico | Condição de entrada | Condição de saída | Fonte |
|---|---|---|---|---|
| E22 | `ESGOTADO` | Lead clica comprar e não há item: vê "esgotado", nenhuma cobrança é gerada | Reposição de estoque | estoque L455, L484 |
| E23 | `SEM_GATEWAY` | Nenhum gateway ativo: o fluxo não cobra | Gateway ativado no painel | entrega_e_pagamento L407 |
| E24 | `PAGO_SEM_ACESSO` | Pagamento aprovado, bot sem permissão de convidar | Bot promovido a administrador | entrega_e_pagamento L399, L411-415 |
| E25 | `FUNIL_PAUSADO_POR_HUMANO` | Equipe responde manualmente no chat | 1 hora depois, a IA/funil volta | modo_ia L1190; erros_comuns L435 |
| E26 | `BLOQUEADO` | `bloquear_cliente`: "o bot para de atender" e ofertas agendadas são canceladas | Desbloqueio | clientes_e_vendas L199 |
| E27 | `BOT_SEM_FLUXO` | Bot recebe `/start` e não está em fluxo ativo: não responde | Bot ligado a fluxo ativo | erros_comuns L424 |
| E28 | `BOT_TOKEN_INVALIDO` | Token trocado no BotFather ou bot banido | Token novo colado no painel | erros_comuns L425; entrega_e_pagamento L415 |
| E29 | `MIDIA_AUSENTE` | Arquivo sumiu ou excede o limite do Telegram: mídia não aparece | Mídia reenviada no painel | erros_comuns L431 |
| E30 | `PRECO_INVALIDO` | Oferta com preço zerado ou abaixo de R$ 1,00: oferta não cobra | Preço corrigido | erros_comuns L427; fluxo_basico L571 |
| E31 | `SEM_CREDITO_IA` | Modo IA sem crédito: bot não liga | Recarga no painel | modo_ia L1181 |

### 1.6 Terminais

| ID | Nome canônico | Condição de entrada | Fonte |
|---|---|---|---|
| E32 | `FIM_SEM_LIGACAO` | Saída sem ligação: "o lead para ali" | fluxo_avancado L514; avancado_simples L134 |
| E33 | `FIM_ENTREGUE` | Entrega concluída sem etapa seguinte | avancado_simples L78 |
| E34 | `FIM_RECUSOU_TUDO` | `declined` da última oferta sem ligação | avancado_simples L134 |
| E35 | `FIM_NAO_PAGOU_ULTIMA` | `not_paid` da última cobrança sem ligação | avancado_simples L134 |

---

## 2. Tabela de transições

Formato: `de → para | gatilho | efeito colateral | fonte`.

### 2.1 Fluxo normal

| # | De → Para | Gatilho | Efeito colateral | Fonte |
|---|---|---|---|---|
| T01 | — → E01 | `/start` no bot | Bloco `start` aciona `padrao` | catalogo_de_blocos (`start`) |
| T02 | E01 → E02 | `padrao` do `start` | Envia o primeiro bloco do funil | catalogo_de_blocos; avancado_simples L54 |
| T03 | E02 → E02 | Bloco de saída única concluído | Sem `sourceHandle` na ligação | avancado_simples L57 |
| T04 | E03 → E07 | Mensagem inicial com botões de plano | Lead vê os preços nos botões | fluxo_que_vende L774 |
| T05 | E07 → E14 | Clique em botão de plano (`(id do botão)`) | Cobrança emitida no gateway ativo | avancado_simples L77; criar_e_editar L290 |
| T06 | E14 → E10 | Cobrança gerada | `notPaidTimeoutMinutes` inicia contagem (5 a 15 no desenho recomendado) | avancado_simples L77, L112 |
| T07 | E10 → E18 | `paid` | Nada entre pagamento e entrega | avancado_simples L78 |
| T08 | E18 → E33 | `padrao` do bloco `action` sem ligação | Entrega concluída | catalogo_de_blocos (`action`); avancado_simples L134 |
| T09 | E10 → E17 | `not_paid` | Entra a recuperação (Downsell) | avancado_simples L79 |
| T10 | E07 → E17 | `timeout` do bloco de botões | Recuperação de quem não clicou | avancado_simples L79, L123 |

### 2.2 Ofertas

| # | De → Para | Gatilho | Efeito colateral | Fonte |
|---|---|---|---|---|
| T11 | E15 → E14 | `accepted` | Cobrança com preço somado (plano + bump) | avancado_simples L85 |
| T12 | E15 → E14 | `declined` | Cobrança só do plano | avancado_simples L85 |
| T13 | E17 → E14 | `accepted` | Cobrança com o preço menor da oferta | avancado_simples L79 |
| T14 | E17 → E34/E17 | `declined` (prazo esgotado) | Próxima tentativa ou fim | avancado_simples L79 |
| T15 | E16 → E14 | `accepted` | Cobrança da etapa de upsell | fluxo_basico L576-577 |
| T16 | E16 → E16/E34 | `declined` | Só então a etapa seguinte é liberada | fluxo_basico L827 |
| T17 | E33 → E16 | Entrega concluída e upsell habilitado | Oferta extra vem depois da entrega, nunca no lugar dela | fluxo_humanizado L712 |

### 2.3 Esperas e condições

| # | De → Para | Gatilho | Efeito colateral | Fonte |
|---|---|---|---|---|
| T18 | E09 → E09+`yes` | Lead respondeu/clicou dentro do prazo | — | catalogo_de_blocos (`condition`) |
| T19 | E09 → `no` | Prazo esgotado sem reação | Insistência; máximo 2 ou 3 | catalogo_de_blocos; fluxo_humanizado L693 |
| T20 | E08 → `success` | Resposta a tempo | Resposta guardada em variável `{user_input}` | catalogo_de_blocos; fluxo_avancado L521 |
| T21 | E08 → `timeout` | Prazo esgotado | Segue pelo `timeout` | catalogo_de_blocos (`user_input`) |
| T22 | E12 → `padrao` | Tempo decorrido | — | catalogo_de_blocos (`wait`, `smart_delay`) |
| T23 | E07 → E09 | Gatilho logo após bloco com botões | O prazo do clique vira o prazo do Gatilho | fluxo_avancado L523 |

### 2.4 Retomada e entrega atrasada

| # | De → Para | Gatilho | Efeito colateral | Fonte |
|---|---|---|---|---|
| T24 | E10 → E18 | Pagamento aprovado depois de o lead já ter andado | Plataforma acha o bloco de pagamento pelo plano e segue `paid` | fluxo_avancado L519 |
| T25 | E19 → E18 | Reposição de estoque | Venda aguardando é entregue, por ordem de pagamento | estoque L456, L474 |
| T26 | E22 → E14 | Item volta a existir após o clique | Cobrança volta a ser gerável | estoque L455 |

### 2.5 Erro

| # | De → Para | Gatilho | Efeito colateral | Fonte |
|---|---|---|---|---|
| T27 | E01 → E27 | `/start` em bot sem fluxo ativo | Bot não responde | erros_comuns L424 |
| T28 | E27 → E02 | Bot ligado a fluxo ativo | — | erros_comuns L424 |
| T29 | E02 → E28 | Token trocado no BotFather ou bot banido | Bot para de responder | erros_comuns L425 |
| T30 | E14 → E23 | Sem gateway ativo | Nada é cobrado | entrega_e_pagamento L407 |
| T31 | E14 → E30 | Preço zerado/abaixo de R$ 1,00 | Oferta não cobra | erros_comuns L427 |
| T32 | E18 → E24 | Bot sem permissão de convidar no grupo | Comprador paga e não recebe | entrega_e_pagamento L399 |
| T33 | E24 → E21 | Bot promovido a administrador com convite | Acesso pendente é gerado | entrega_e_pagamento L413-414 |
| T34 | E02 → E29 | Arquivo sumiu ou grande demais | Mídia não aparece na mensagem | erros_comuns L431 |
| T35 | E06 → E25 | Equipe responde manualmente | Funil pausa 1 hora, IA não responde | modo_ia L1190 |
| T36 | E25 → E06 | 1 hora decorrida | IA volta a responder | modo_ia L1190; erros_comuns L435 |
| T37 | E06 → E31 | Bot ligado sem crédito de IA | Ligação recusada com o que falta | modo_ia L1181 |
| T38 | Qualquer → E26 | `bloquear_cliente` | Bot para de atender, ofertas agendadas canceladas | clientes_e_vendas L199 |
| T39 | E26 → E02 | Desbloqueio | — | clientes_e_vendas L199 |

### 2.6 Assinatura e acesso

| # | De → Para | Gatilho | Efeito colateral | Fonte |
|---|---|---|---|---|
| T40 | E20 → E21 | Aviso antes do vencimento e expiração | Mensagem de expiração, saída do grupo, oferta de renovação | entrega_e_pagamento L400; fluxo_que_vende L825 |
| T41 | E21 → E21 | `reenviar_acesso` | Convite novo de uso único | clientes_e_vendas L218 |
| T42 | E21 → E21 (`removed`/`expired`) | `remover_acesso` ou vencimento | Não devolve dinheiro | clientes_e_vendas L216, L219 |

---

## 3. Temporizadores

| Campo | Duração | Ao expirar | Configurável | Fonte |
|---|---|---|---|---|
| `timeoutMinutes` (botões) | inteiro > 0 | Saída `timeout`; sem valor > 0 a saída não existe | Sim | catalogo_de_blocos (`buttons`) |
| `notPaidTimeoutMinutes` | 5 a 15 no desenho recomendado | Saída `not_paid` → recuperação | Sim | avancado_simples L77; catalogo_de_blocos (`charge`) |
| Prazo de Gatilho | 1 min nas primeiras perguntas; 2–5 min no meio; depois 2, 5, 10 min nas insistências | Saída `no` → insistência | Sim | fluxo_humanizado L692-693 |
| `timeoutMinutes` (downsell) | exemplo 30 | Saída `declined` (não há botão de recusar) | Sim | catalogo_de_blocos (`downsell`); avancado_simples L115 |
| Prazo máximo geral | 1.440 min (24 h) em Gatilho, Botões, Downsell e `not_paid` | — | Teto | fluxo_avancado L520; avancado_simples L88 |
| `wait` (Atraso) | fixo | Segue `padrao` | Sim | catalogo_de_blocos (`wait`) |
| `smart_delay` | sorteado entre mínimo e máximo, por lead | Segue `padrao` | Sim | catalogo_de_blocos (`smart_delay`) |
| `typing` | duração do "digitando..." | Segue `padrao` | Sim | catalogo_de_blocos (`typing`) |
| Reserva de estoque | cerca de meia hora | Item volta à lista | DESCONHECIDO se ajustável | estoque L455 |
| `offerTtlMinutes` (IA) | 5 a 1.440 | Oferta da IA vence | Sim | modo_ia L1099 |
| `inactivityFollowUp.delaySeconds` (IA) | 30 s a 7 dias | Resgate de silêncio | Sim | modo_ia L1104, L1153 |
| Downsell básico `delay` | 5 min a 1 dia, somando a partir do /start | Próxima etapa | Sim | fluxo_que_vende L789-805 |
| Pausa por humano | 1 hora fixa | IA volta | Não | modo_ia L1190 |
| Etapas de resgate IA | até 7 a mais | Cada uma dispara após o próprio atraso | Sim | modo_ia L1153 |

---

## 4. Taxonomia de blocos → estados

| Tipo (`catalogo_de_blocos`) | Produz | Consome | Fonte |
|---|---|---|---|
| `start` | E01 | — | catalogo |
| `composite_message` | E02 | E02; se tiver botão de funil, E07 | catalogo; avancado_simples L57 |
| `message` | E02 | E02 | catalogo |
| `media` | E02 | E02 | catalogo |
| `typing` | E12 | E12 | catalogo |
| `buttons` | E07 | E07 | catalogo |
| `user_input` | E08 | E08 | catalogo |
| `location` | E02 | E02 | catalogo |
| `wait` | E12 | E12 | catalogo |
| `smart_delay` | E12 | E12 | catalogo |
| `condition` | E09 | E09 | catalogo |
| `randomizer` | divisão A/B sem estado próprio | E02 | catalogo |
| `goto` | — (pulo direto) | — | catalogo |
| `charge` | E14 → E10 | E10 | catalogo |
| `pix` (antigo) | E14 → E10 | E10 | fluxo_avancado L504; catalogo |
| `card_payment` (antigo) | E14 → E10 | E10 | fluxo_avancado L504; catalogo |
| `order_bump` | E15 | E15 | catalogo |
| `upsell` | E16 | E16 | catalogo |
| `downsell` | E17 | E17 | catalogo |
| `add_to_group` | E18, E21 | E18 | catalogo |
| `action` | E18 | E18 | catalogo |
| `comment` | — (não é enviado a ninguém) | — | fluxo_avancado L503 |

---

## 5. Ramificação

| Mecanismo | O que avalia | Saídas | Fonte |
|---|---|---|---|
| `condition` (Gatilho) | Reação (resposta ou clique) dentro de prazo; `conditionType` `responded` para resposta | `yes`/`no` | catalogo_de_blocos; fluxo_humanizado L690 |
| `buttons` | Clique por botão; botão de link não avisa o bot | `(id do botão)`/`timeout` | catalogo; fluxo_avancado L522 |
| `charge`/`pix`/`card_payment` | Aprovação do gateway vs. prazo | `paid`/`not_paid` | catalogo |
| `upsell`/`downsell`/`order_bump` | Aceite vs. recusa/prazo | `accepted`/`declined` | catalogo |
| `user_input` | Resposta a tempo vs. prazo | `success`/`timeout` | catalogo |
| `randomizer` | Sorteio ponderado por caminho (teste A/B) | `(id do caminho)` | catalogo |
| Ramificação por moeda/idioma | `pricing.mode` custom, `idiomaFixo` | Cobrança por tabela de moeda; texto por idioma | fluxo_basico L574, L613, L646-647 |

Regra de saída sem ligação: a saída existe no bloco mas o lead para ali (fluxo_avancado L514). Aviso é emitido mas não bloqueia o salvamento (avancado_simples L70).

---

## 6. Caminhos de erro (cada item de `erros_comuns`)

| Sintoma | Estado de entrada | Transição | Fonte |
|---|---|---|---|
| Bot recebe /start e não responde | E01 | → E27; resolve com bot ligado a fluxo ativo | erros_comuns L424 |
| Bot parou do nada | E02 | → E28; token novo no painel | erros_comuns L425 |
| "PIX não gera" | E14 | → E23 se sem gateway, senão recusa do gateway; conferir `diagnostico_da_conta` | erros_comuns L426 |
| Oferta que não cobra | E14/E15/E16/E17 | → E30; corrigir preço | erros_comuns L427 |
| Pagou e não recebeu o acesso | E18 | → E24; bot como administrador com convite | erros_comuns L428 |
| Upsell não dispara | E33 | sem transição para E16: upsell desligado ou preço zerado | erros_comuns L429 |
| Pixel não marca a venda | E18 | venda entregue sem evento de compra no pixel | erros_comuns L430 |
| Mídia não aparece na mensagem | E02 | → E29; reenviar a mídia | erros_comuns L431 |
| Remarketing mandou pra poucos | — | audiência reduzida (bot fora do fluxo, bloqueios, filtros) | erros_comuns L432 |
| Remarketing não inicia | — | campanha concorrente do mesmo fluxo ou espera entre disparos | erros_comuns L433 |
| Venda sem origem nas métricas | E01 | entrada sem link de redirecionamento | erros_comuns L434 |
| Lead parou de receber o funil | E06 | → E25 por resposta manual; volta em 1 hora | erros_comuns L435 |
| Conversa antiga sumiu | — | histórico com retenção limitada | erros_comuns L436 |

---

## 7. Interrupção e retomada

| Situação | Comportamento | Fonte |
|---|---|---|
| Lead escreve durante espera | Mensagem ignorada; a espera termina pelo tempo | fluxo_avancado L518 |
| Lead some (modo IA) | Resgate de silêncio após `delaySeconds` (30 s a 7 dias), até 7 etapas | modo_ia L1153 |
| Lead some (humanizado) | Insistências por Gatilho `no`, depois `yes` e `no` religados no mesmo bloco | fluxo_humanizado L693-694 |
| Lead volta e paga depois de andar | Retoma pelo bloco de pagamento achado pelo plano, segue `paid` | fluxo_avancado L519 |
| Lead bloqueia o bot | Não recebe; o envio volta com erro | atendimento L41 |
| Lead é bloqueado pelo vendedor | Bot para de atender; ofertas agendadas canceladas | clientes_e_vendas L199 |
| Lead volta após vencer o acesso | Situação `expired`, renovação soma dias a partir de hoje | clientes_e_vendas L216; fluxo_basico L573 |
| Retomada de downsell após compra | Downsell para sozinho quando a pessoa compra | fluxo_que_vende L787 |
| Reinício pelo `/start` com `/start` único ligado | DESCONHECIDO — `singleStartMode` só é citado | fluxo_basico L567 |
| Lead volta ao mesmo bot depois de E32 | DESCONHECIDO — guia não diz se reusa o ponto de parada | — |

---

## 8. Upsell, downsell, entrega e estoque esgotado

| Item | Estado | Regra própria | Fonte |
|---|---|---|---|
| Upsell | E16 | Opcional; primeira etapa conta da compra; etapa seguinte só após recusa ou compra da anterior | fluxo_basico L827 |
| Downsell | E17 | Só para quem não comprou; para sozinho na compra; esperas somam desde o /start | fluxo_que_vende L787, L790 |
| Downsell de pagamento gerado | E17 (`downsellPix`) | Entra quem gerou cobrança e não pagou, em qualquer meio | fluxo_que_vende L787 |
| Order bump | E15 | Um só por compra; no avançado não soma sozinho, a soma vai na cobrança de `accepted` | fluxo_que_vende L817; avancado_simples L85 |
| Entrega | E18 | Um bloco sempre depois da cobrança em remarketing avançado | remarketing L1248 |
| Grupo temporário | E18/E21 | Convite de uso único; pode remover o lead depois de um tempo | catalogo_de_blocos (`add_to_group`) |
| Estoque esgotado | E22 | Vê "esgotado", nenhuma cobrança gerada | estoque L455 |
| Pago sem item | E19 | Venda espera; reposição entrega por ordem de pagamento | estoque L456 |
| Reserva | — | Item separado por cerca de meia hora no clique | estoque L455 |
| Assinatura | E20 | Aviso, expiração, saída do grupo e renovação | entrega_e_pagamento L400 |

---

## 9. Falha de pagamento

| # | De → Para | Gatilho exato | Efeito colateral | Fonte |
|---|---|---|---|---|
| F1 | E10 → E17 | Prazo `notPaidTimeoutMinutes` esgota | Saída `not_paid`; entra lembrete com passo a passo e oferta menor/desconto com cobrança nova | avancado_simples L79; fluxo_humanizado L707 |
| F2 | E10 → E10 | Gateway principal falha ao gerar | SharkBot tenta o gateway seguinte na ordem | entrega_e_pagamento L405 |
| F3 | E10 → E23 | Nenhum gateway ativo | Fluxo não cobra | entrega_e_pagamento L407 |
| F4 | E10 → E14 | Lead paga no gateway de teste | Aprova e entrega, mas não conta no faturamento | entrega_e_pagamento L408 |
| F5 | E10 → E18 | Pagamento aprovado após troca de bloco | Entrega mesmo atrasado | fluxo_avancado L519 |
| F6 | E14 → E14 | Meio não disponível / situação especial | Sai a mensagem do bot explicando o caso | fluxo_basico L646 |
| F7 | E20 → E21 | Renovação recusada / vencimento | Mensagem de expiração, saída do grupo | entrega_e_pagamento L400 |
| F8 | E17 → E34 | Oferta de recuperação sem aceite no prazo | `declined`, fim se sem ligação | avancado_simples L134 |

Não há no guia estado de "pagamento recusado pelo gateway" separado de falha de geração: DESCONHECIDO se o lead vê motivo.

---

## 10. DESCONHECIDO

| # | Lacuna | Teste black-box que resolve |
|---|---|---|
| H01 | Se `buttons` sem `timeoutMinutes` fica esperando para sempre | Bloco de botões sem timeout, não clicar, observar 24 h |
| H02 | Se mensagem do lead durante `user_input` conta como `success` ou é ignorada | Enviar texto durante `wait` antes do Input, ver qual saída dispara |
| H03 | Comportamento de `/start` repetido com `singleStartMode` ligado | Enviar `/start` duas vezes, ver se reinicia ou ignora |
| H04 | Se lead que parou em E32 reinicia no /start | Parar num beco, mandar `/start`, ver onde cai |
| H05 | Duração exata da reserva de estoque e se é ajustável | Esgotar estoque, clicar, cronometrar até o item voltar |
| H06 | O que o lead vê quando o gateway recusa a geração | Forçar gateway inválido, observar a mensagem |
| H07 | Se `randomizer` fixa o caminho por lead ou sorteia a cada passagem | Passar duas vezes pelo mesmo nó, comparar caminho |
| H08 | Se `goto` preserva estado de variáveis coletadas | Preencher Input, usar Go To, ler `{user_input}` depois |
| H09 | Se oferta com preço abaixo de R$ 1,00 é recusada ou apenas não cobra | Criar oferta a R$ 0,50, clicar, ver o que sai |
| H10 | Se bloqueio do vendedor no meio do pagamento cancela a cobrança pendente | Gerar cobrança, bloquear, pagar, ver se entrega |
| H11 | Se downsell dispara para quem já comprou em etapa anterior | Comprar, esperar etapa de downsell, ver se chega |
| H12 | Se upsell dispara depois de entrega por estoque aguardando | Comprar estoque sem item, repor, ver se upsell chega |
| H13 | Se expiração de assinatura remove o lead automaticamente ou só notifica | Deixar plano vencer, conferir situação do acesso |
| H14 | Se `condition` com prazo máximo de 24 h realmente corta em 1.440 min | Configurar 1.441 e ver se salva ou trunca |
| H15 | Se mensagem de resgate da IA reinicia o contador de inatividade | Não responder ao resgate, ver se há segunda etapa no tempo previsto |
| H16 | Se pausa por humano de 1 hora se estende com nova resposta manual | Responder de novo aos 50 min, ver se volta aos 60 ou recomeça |
| H17 | Se lead bloqueado pelo vendedor recebe upsell agendado antes do bloqueio | Agendar upsell, bloquear, ver se chega |
| H18 | Se `order_bump` no básico soma sozinho à cobrança (avançado não soma) | Aceitar bump no básico e conferir valor da cobrança |
| H19 | Se entrega por `link_externo` tem clique rastreado | Entregar link, clicar, ver se há registro |
| H20 | Se venda paga sem item (`aguardando`) tem prazo próprio de desistência | Pagar com estoque zerado, esperar, ver se cancela |
| H21 | Se mídia acima de 20/50 MB bloqueia o envio do bloco inteiro | Enviar arquivo acima do limite, ver se o texto seguinte sai |
| H22 | Se `typing` tem duração configurável e limite | Configurar valores extremos, medir o tempo real |
| H23 | Se Gatilho `no` sem ligação para o lead | Deixar prazo esgotar num `no` sem edge, ver se volta ou para |
| H24 | Se remarketing reativa lead em `FUNIL_PAUSADO_POR_HUMANO` | Disparar remarketing durante a pausa, ver se chega |

---

ESTADO
- Degrau: 2 de N.
- Arquivo escrito: `extract/spec/FLUXO.md`.
- Chaves criadas: 0. Browser: não aberto. Mutações: nenhuma.
- Estados nomeados com fonte: 35 (E01–E35).
- Estados/transições sem fonte → DESCONHECIDO: 24 (H01–H24).
- Transições mais incertas: T24 (retomada por plano após troca de bloco), T26 (item de estoque volta após esgotado), T37 (recusa de ligação sem crédito de IA).
- Próximo degrau: aguardando ordem.
