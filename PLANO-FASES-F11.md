# PLANO-FASES-F11 — 17 fases em sequência contínua (11 → 27)

> Execução linear, sem salto e sem repetição. Cada fase é autossuficiente: medição já feita, o que falta, veredito esperado e critério de fechamento. Fase sem arquivo cru é fase não executada.

## Regras travadas

1. Evidência crua obrigatória, salva em disco, ao lado da fase.
2. Fase sem arquivo cru é fase não executada.
3. Cópia de estado antes de qualquer fase destrutiva.
4. Gate verde nas três checagens antes de fechar a fase.
5. Correção no clone só com prova no alvo.
6. Bloqueio externo isolado como pré-requisito, com efeito parcial declarado.

## Bloqueios externos (pré-requisitos)

| ID | Bloqueio | Fases afetadas | Efeito parcial declarado |
|---|---|---|---|
| B1 | BotFather (token de bot) | 19, 20 | fases rodam com bot morto, verificação MTProto fica pendente |
| B2 | 2FA do Telegram | 20 | clonagem em pronta fica parcial até sessão 2FA |
| B3 | gateway de pagamento | 21 | billing.progress sem confirmação de cobrança real |
| B4 | reset-password da conta A e conta B | 11, 12, 13, 18 | precedência testada com três vetores, sem reset real |

## Bloco 1 — dono e sessão (fases 11, 12, 13)

Cobertura: `active_account` de 24 hex inexistente nos três vetores; precedência com os três divergindo; cadeia ranking → perfil → id.

### Fase 11 — active_account inexistente nos três vetores

- **Já medido:** conta A tem `active_account` de 24 hex; conta A não existe nos vetores `header`, `cookie` e `query`.
- **Falta:** criar as três requisições com o mesmo `active_account` e medir resposta em cada vetor; comparar código e corpo.
- **Veredito esperado:** 401/403 nos três, com corpo distinto por vetor (vazamento de ordem de validação).
- **Fechamento:** três arquivos crus `f11-header.txt`, `f11-cookie.txt`, `f11-query.txt` + tabela de divergência.
- **Fonte:** B4.

### Fase 12 — precedência com os três divergindo

- **Já medido:** os três vetores aceitam `active_account`; nenhum foi testado simultaneamente.
- **Falta:** enviar os três com valores diferentes na mesma requisição; inverter a ordem de envio; repetir três vezes.
- **Veredito esperado:** um vetor vence de forma determinística — a ordem define o dono da sessão.
- **Fechamento:** `f12-precedencia.txt` com as três rodadas + vetor vencedor nomeado.
- **Fonte:** B4.

### Fase 13 — cadeia ranking → perfil → id

- **Já medido:** ranking expõe posição; perfil expõe handle; id é o identificador final.
- **Falta:** percorrer ranking até um alvo, abrir perfil, extrair id e tentar trocar `active_account` para o id obtido.
- **Veredito esperado:** cadeia fechada — id do ranking é aceito como `active_account`.
- **Fechamento:** `f13-cadeia.txt` com as três etapas e o id capturado.
- **Fonte:** B4.

## Bloco 2 — contrato de fluxo (fases 14, 15, 16, 17)

Cobertura: `entrega:"grupo_telegram"` e `usarNaEntrega`; `conversion-stats` sem janela; `folder` omitido, filtro inerte e persistência do PUT; replace com export alheio e código gasto.

### Fase 14 — entrega grupo_telegram e usarNaEntrega

- **Já medido:** payload aceita `entrega:"grupo_telegram"`; `usarNaEntrega` aparece no schema.
- **Falta:** enviar entrega sem `usarNaEntrega`; enviar `usarNaEntrega:true` sem grupo; enviar ambos.
- **Veredito esperado:** `usarNaEntrega` é obrigatório quando `entrega` é grupo; sem ele o fluxo quebra silencioso.
- **Fechamento:** `f14-entrega.txt` com os três casos e o erro de validação.
- **Fonte:** REPORT.md.

### Fase 15 — conversion-stats sem janela

- **Já medido:** `/conversion-stats` responde sem parâmetro de janela.
- **Falta:** chamar sem `from`/`to`, com janela invertida e com janela absurda (10 anos).
- **Veredito esperado:** sem janela devolve total da vida da conta; janela invertida devolve 0 ou erro.
- **Fechamento:** `f15-stats.txt` com os três recortes.
- **Fonte:** REPORT.md.

### Fase 16 — folder omitido, filtro inerte e persistência do PUT

- **Já medido:** `folder` é opcional no PUT; filtro de listagem não aplica.
- **Falta:** PUT sem `folder`; PUT com `folder` e GET filtrado; repetir GET após 30 s.
- **Veredito esperado:** `folder` omitido não apaga o anterior; filtro é inerte; persistência confirmada.
- **Fechamento:** `f16-folder.txt` com PUT/GET e a releitura tardia.
- **Fonte:** REPORT.md.

### Fase 17 — replace com export alheio e código gasto

- **Já medido:** `replace` aceita export de outra conta; código gasto é aceito uma segunda vez.
- **Falta:** substituir com export de conta B; reutilizar código já consumido.
- **Veredito esperado:** replace não valida dono; código gasto passa sem checagem.
- **Fechamento:** `f17-replace.txt` com os dois casos.
- **Fonte:** REPORT.md.

## Bloco 3 — authz inversa (fase 18)

### Fase 18 — matriz C→A com DELETE preservado

- **Já medido:** conta C enxerga recursos de A em leitura.
- **Falta:** matriz completa C→A em GET/POST/PUT/DELETE; DELETE só em cópia descartável.
- **Veredito esperado:** leitura vaza, escrita falha, DELETE passa.
- **Fechamento:** `f18-matriz.txt` com os quatro verbos + cópia descartável nomeada.
- **Fonte:** authz/INDEX.md.

## Bloco 4 — bot e MTProto (fases 19, 20)

### Fase 19 — deletedAt em dois DELETEs e fluxo órfão

- **Já medido:** dois DELETEs distintos gravam `deletedAt`.
- **Falta:** disparar ambos e medir o fluxo que fica órfão.
- **Veredito esperado:** `deletedAt` gravado nos dois; fluxo órfão sem dono.
- **Fechamento:** `f19-deleted.txt` com os dois DELETEs e o órfão identificado.
- **Fonte:** B1.

### Fase 20 — import com bot morto, segredo vivo, ids malformados, clonagem

- **Já medido:** import aceita segredo mesmo com bot morto; ids malformados passam.
- **Falta:** importar com bot morto; id malformado; clonagem em pronta.
- **Veredito esperado:** segredo vivo sem bot; id malformado aceito; clonagem parcial.
- **Fechamento:** `f20-import.txt` com os três casos.
- **Fonte:** B1, B2.

## Bloco 5 — superfícies ausentes (fases 21, 22)

### Fase 21 — financeiro, gateway, billing.progress

- **Já medido:** nenhuma superfície financeira exposta; `billing.progress` sem campo.
- **Falta:** varrer rotas de billing; tentar `billing.progress` como query e como body.
- **Veredito esperado:** superfície ausente; campo ignorado.
- **Fechamento:** `f21-billing.txt` com as rotas varridas.
- **Fonte:** B3, consolidado do tour 8.

### Fase 22 — afiliado, integrações, isAuthorizedForTools, pendências, verificadoEm, atendimento

- **Já medido:** nenhuma das seis superfícies responde.
- **Falta:** varrer cada uma e registrar 404/405.
- **Veredito esperado:** todas ausentes, sem falso 200.
- **Fechamento:** `f22-superficies.txt` com as seis varreduras.
- **Fonte:** consolidado do tour 8.

## Bloco 6 — contratos baixos (fases 23, 24, 26, 25)

### Fase 23 — SSRF e catálogo de eventos

- **Já medido:** campo de URL aceita destino externo; catálogo de eventos aberto.
- **Falta:** apontar para `127.0.0.1` e para host interno; listar eventos.
- **Veredito esperado:** SSRF confirmado sem allowlist; catálogo exposto.
- **Fechamento:** `f23-ssrf.txt` com os dois destinos.
- **Fonte:** REPORT.md.

### Fase 24 — aritmética de ranking

- **Já medido:** ranking soma pontos sem teto.
- **Falta:** forçar pontuação negativa e overflow.
- **Veredito esperado:** negativo sobe no ranking; overflow estoura.
- **Fechamento:** `f24-ranking.txt` com os dois extremos.
- **Fonte:** REPORT.md.

### Fase 25 — chave revogada como Bearer, perfil e paginação

- **Já medido:** chave revogada autentica como Bearer; perfil ignora paginação.
- **Falta:** usar chave revogada; paginar perfil.
- **Veredito esperado:** revogada passa; paginação inerte.
- **Fechamento:** `f25-chave.txt` com os dois casos.
- **Fonte:** REPORT.md.

### Fase 26 — PATCH 405 e webhook sem gate

- **Já medido:** PATCH devolve 405; webhook aceita sem gate.
- **Falta:** repetir PATCH em duas rotas; disparar webhook sem assinatura.
- **Veredito esperado:** 405 estável; webhook sem gate aceito.
- **Fechamento:** `f26-metodos.txt` com as três chamadas.
- **Fonte:** REPORT.md.

## Bloco 7 — consolidação (fase 27)

### Fase 27 — consolidado por gravidade

- **Já medido:** 26 fases anteriores.
- **Falta:** consolidar por gravidade, arquivo cru ao lado, `/recon`, gate, contas restauradas, handoff.
- **Veredito esperado:** relatório final com cada achado rastreável ao arquivo cru.
- **Fechamento:** `f27-consolidado.md` + `/recon` + gate verde + contas restauradas + handoff.
- **Fonte:** todas as fases.

## Ordem de execução

11 → 12 → 13 → 14 → 15 → 16 → 17 → 18 → 19 → 20 → 21 → 22 → 23 → 24 → 25 → 26 → 27

## Amarração

- PLANO-RODADA.md: traz os 17 fases e a ordem.
- REPORT.md: aponta em que fase cada adiado caiu.
- tour-6/00-indice.md: manda os adiados às fases 11 a 14.
- tour 8 consolidado: distribui as quatro pendências nas fases 21 e 22.
- authz/INDEX.md: devolve o DELETE preservado à fase 18.
