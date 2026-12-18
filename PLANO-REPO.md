# PLANO-REPO — consolidação do repositório `clone-shark`

> Objetivo: transformar `C:\Users\User\Downloads\Clone Shark` no **único** lar do alvo Shark, trazendo para cá tudo que é alvo e deixando de fora o que não é. Ao final, repositório git público com evidência rastreável, sem segredo vivo.

## 1. Regras travadas

1. **Movimentação, nunca cópia.** Cada origem é movida com `Move-Item`; a origem fica vazia e conferida. Nenhum arquivo apagado.
2. **Hash antes e depois.** SHA-256 de cada arquivo registrado no manifesto antes da movimentação e revalidado depois. Divergência para a operação.
3. **Segredo vivo não entra.** Chave de API e tokens de sessão saem do versionamento por `.gitignore` e ficam descritos no README como valor de referência.
4. **Fora do alvo não entra.** Skate 3, artefatos de emulador, scripts descartáveis e lixo de log ficam fora da árvore versionada.
5. **Nada de stub.** Toda pasta do repositório tem conteúdo real ou não existe.
6. **Commit só com árvore verde.** JSON válido, zero segredo rastreável, zero caminho absoluto de `H:\Temp` nos documentos.

## 2. Inventário de origem

| Origem | Arquivos | Bytes | Destino |
|---|---|---|---|
| `H:\Temp\opencode\clone-shark\SPEC.md` | 1 | 35.602 | `spec/SPEC.md` |
| `H:\Temp\opencode\clone-shark\traffic-map.json` | 1 | 43.704 | `spec/traffic-map.json` |
| `H:\Temp\opencode\clone-shark\nav.json` | 1 | 1.347 | `spec/nav.json` |
| `H:\Temp\opencode\clone-shark\*.json` (raiz, 33 arquivos de rede/UI/shape) | 33 | 802.873 | `evidence/network/` |
| `H:\Temp\opencode\clone-shark\guia_concatenado.txt` | 1 | 105.474 | `spec/mcp-guia-concatenado.txt` |
| `H:\Temp\opencode\clone-shark\screenshots\` | 69 | 16.997.200 | `evidence/screenshots/` |
| `H:\Temp\opencode\clone-shark\extract\` | 117 | 3.788.487 | `evidence/extract/` |
| `H:\Temp\opencode\sharkbody\` | 29 | 3.667 | `evidence/api-tests/` |
| `H:\Temp\opencode\clone-shark\_*.py`, `_*.js` | 42 | ~180.000 | `tools/` |

Nenhum descarte ficou para trás: os quatro itens antes classificados como lixo foram movidos para `evidence/raw/` e `spec/mcp-docs-dump.txt`, com hash conferido. As duas origens (`clone-shark` e `sharkbody`) ficaram com **zero arquivos** e as pastas vazias remanescentes foram removidas.

Fora do alvo, permanece em `skate3/`: os oito arquivos do artefato de emulador, sem relação com o alvo.

## 3. Árvore final

```
Clone Shark/
  README.md              visão do alvo, método, estado, segredos referenciados
  SPEC.md                spec funcional v0.2 consolidada
  PLANO-FASES-F11.md     fila de 17 fases (11 → 27)
  PLANO-REPO.md          este plano
  MANIFESTO.md           hash, origem e destino de cada arquivo movido
  .gitignore             segredo vivo, artefato de emulador, lixo
  evidence/
    network/             dumps de rede, UI JSON, shapes por rota
    screenshots/         69 capturas de tela por rota
    extract/
      html/              25 HTML renderizados
      rsc/               25 payloads RSC do Next
      mcp/               handshake, tools-list, docs, samples
      spec/              campos, FLUXO, MODELO
      network/           endpoints observados, tour-4
      assets_manifest.json
    api-tests/           corpo de testes de API (sharkbody)
  spec/
    traffic-map.json     rota × método × shape × status
    nav.json             30 rotas do sidebar
    mcp-guia-concatenado.txt
  tools/                 38 scripts de extração, merge e sanitização
  skate3/                artefato de emulador, fora do escopo do alvo (default.xex fora do git)
```

O `README.md` descreve o alvo e o método; a seção de Skate 3 fica no fim, como anexo claramente separado, e o `default.xex` de 6,6 MB sai do versionamento por `.gitignore` — permanece em disco, só não vai para o repositório. O payload do repo fica em 21,99 MB, dominado pelos 69 PNG de evidência.

## 4. Segredos

| Item | Valor | Estado | Tratamento |
|---|---|---|---|
| Chave MCP `probe-clone-shark` | `shk_live_Kd1s…` | revogada 2026-12-16T13:59:11Z | `.gitignore` em `extract/mcp/key.local.json`; prefixo citado no README |
| Token de sessão 1 | `7eceee0d…` | expirado | `evidence/api-tests/token.txt` versionado (já morto) |
| Token de sessão 2 | `3bc33c3d…` | expirado | dentro de `evidence/api-tests/login.out` |
| Credencial de teste | `apollo@sharkclone.dev` / `shark123` | conta de laboratório | versionada em `evidence/api-tests/login.json` |

## 5. Sequência de execução

1. Congelar hash de toda origem em `MANIFESTO.md` (antes de mover).
2. Criar a árvore de destino e mover por bloco: spec, network, screenshots, extract, api-tests, tools.
3. Revalidar hash de cada arquivo no destino; divergência aborta.
4. Conferir contagem por pasta contra o inventário da seção 2.
5. Escrever `.gitignore`, `README.md` e `MANIFESTO.md`.
6. Validar todo JSON com `ConvertFrom-Json` e todo script com o parser de AST do PowerShell.
7. `git init`, primeiro commit.
8. Push para o GitHub com o remoto informado.

## 6. Critério de fechamento

- 293 arquivos movidos, zero divergência de hash, zero arquivo restante nas duas origens.
- 130 JSON parseando, 42 scripts com zero erro de sintaxe.
- Zero ocorrência de `shk_live_Kd1sBGRVZLVf3Q1nciC` fora de arquivo ignorado.
- `git status` limpo e `git ls-files` sem segredo nem `skate3/`.
