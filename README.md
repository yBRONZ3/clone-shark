# clone-shark

Reconhecimento somente leitura do painel **SharkBot** (`sharkbot.com.br`), feito por observação de tráfego de rede, DOM renderizado e payloads RSC em sessão autenticada. O resultado é uma spec funcional com lacunas marcadas, um mapa de tráfego rota × método × shape, e o corpus de evidência bruta que sustenta cada afirmação.

O método é explícito porque o valor do repositório é a rastreabilidade: nenhuma afirmação da spec existe sem um arquivo em `evidence/` que a comprove. Onde não houve observação, o item está marcado `[NÃO OBSERVADO]` — e continua assim.

## Estado

`SPEC.md` v0.2, complemento da sessão de 2026-12-15. Cobertura: 25 rotas capturadas, 30 endpoints observados, 107 tools do servidor MCP catalogadas. Fila de aprofundamento em `PLANO-FASES-F11.md`, 17 fases em sequência contínua (11 → 27) — é por onde o trabalho segue.

## Método

1. Sessão autenticada no browser real, captura passiva de rede por rota.
2. Extração de DOM renderizado e payload RSC do Next para cada rota.
3. Dump do servidor MCP (`/api/v1/mcp`): handshake, catálogo de tools, docs e samples.
4. Sanitização de tokens, cookies e PII antes de gravar.
5. Consolidação em `SPEC.md` e `spec/traffic-map.json` com marcação `[OBSERVADO]` / `[NÃO OBSERVADO]`.

## Estrutura

```
SPEC.md                  spec funcional v0.2, com lacunas declaradas
PLANO-FASES-F11.md       fila de 17 fases (11 → 27)
PLANO-REPO.md            como este repositório foi montado
MANIFESTO.md            origem, tamanho e SHA-256 de cada arquivo
spec/
  traffic-map.json       rota × método × shape × status, entrada por entrada
  nav.json               30 rotas do sidebar capturadas
  mcp-guia-concatenado.txt  guia do servidor MCP, concatenado
  mcp-docs-dump.txt      dump bruto dos docs MCP
evidence/
  network/               dumps de rede, UI JSON e shapes por rota (33)
  screenshots/           69 capturas numeradas por rota
  extract/
    html/                25 HTML renderizados
    rsc/                 25 payloads RSC do Next
    mcp/                 handshake, tools-list, docs, samples (56)
    spec/                campos, FLUXO, MODELO
    network/             endpoints observados, tour-4
    raw/                 stacktrace, requests crus, nota de bloqueio
    assets_manifest.json 71 URLs de chunk remoto
  api-tests/             corpo de testes de API: login, PATCH e 10 casos de borda
tools/                   38 scripts de extração, merge e sanitização
skate3/                  artefato de emulador, fora do escopo do alvo
```

## Pontos de entrada

| Quero | Vou em |
|---|---|
| Entender o alvo | `SPEC.md` seções 2 a 5 |
| Ver o contrato de uma rota | `spec/traffic-map.json` |
| Ver o que a API devolve | `evidence/network/<rota>-network.json` |
| Ver a tela | `evidence/screenshots/` |
| Ver o servidor MCP | `evidence/extract/mcp/tools-list.json` |
| Ver validação de campo | `evidence/api-tests/s1.json` … `s10.json` |
| Saber o próximo passo | `PLANO-FASES-F11.md`, fase 11 |

## Segredos

Tudo o que está versionado é credencial de laboratório, já expirada ou revogada.

| Item | Valor | Estado |
|---|---|---|
| Chave MCP `probe-clone-shark` | `shk_live_Kd1s…` | revogada em 2026-12-16T13:59:11Z |
| Token de sessão 1 | `7eceee0d…` | expirado |
| Token de sessão 2 | `3bc33c3d…` | expirado |
| Conta de teste | `apollo@sharkclone.dev` | laboratório |

A chave completa está no próprio `evidence/extract/mcp/key.local.json`, que o `.gitignore` mantém fora do commit; para consulta sem abrir o arquivo, o SHA-256 de cada evidência está em `MANIFESTO.md`.

## Lacunas conhecidas

- Shapes completos de `/api/suporte/novidade`, `/api/awards`, `/api/pendencias/resumo` e `/api/auth/me` não extraídos.
- `extract/assets`, `extract/css`, `extract/js` e `extract/js-pretty` estão vazios: os chunks são referenciados por URL em `assets_manifest.json`, não baixados.
- Bottom screenshot da rota `/disparador` não confirmado.
- Nenhum envio, disparo, cobrança ou alteração de estado foi executado durante a captura.

## Reproduzir

Os scripts em `tools/` operam sobre os arquivos já presentes e rodam com Python 3.11+ e Node 20+. Foram escritos na origem contra os JSONs crus na raiz do diretório de trabalho; aqui eles ficam em `tools/` e esperam ser chamados da raiz do repositório, onde os artefatos que leem estão em `evidence/` e `spec/`. São utilitários de sessão, não um pipeline encadeado: cada um resolve uma extração, merge ou sanitização pontual.

Os 38 arquivos em `tools/` foram parseados com o analisador do PowerShell e o interpretador Python (`py_compile`) sem erro de sintaxe.

## Anexo: Skate 3

`skate3/` guarda o artefato de verificação da ISO `Skate 3 (XBOX360 PAL)` — sem relação com o SharkBot, mantido no mesmo diretório por ser trabalho da mesma sessão. A ISO fica em `F:\Emuladores\Xbox360\Skate3\`; os scripts conferem tamanho, MD5 `ca140c44da42ec07a325d7dfb46e486f` e header XEX2. O `default.xex` está fora do git por peso; o `skate3/README.md` tem o registro completo.

## Publicar

```sh
gh repo create clone-shark --public --source=. --remote=origin --push
```

Sem o `gh` autenticado, crie o repositório vazio na web e depois:

```sh
git remote add origin https://github.com/<usuario>/clone-shark.git
git push -u origin main
```

O primeiro commit já está feito (`b953b35`) com 332 arquivos e 22,1 MB de payload.
