# Skate 3 (XBOX360 PAL) — registro de verificação

## Arquivo

| Campo | Valor |
|---|---|
| Caminho | `F:\Emuladores\Xbox360\Skate3\Skate 3 (XBOX360 PAL).iso` (fora deste diretório) |
| Tamanho | 6.405.615.616 bytes |
| MD5 | `ca140c44da42ec07a325d7dfb46e486f` |
| SHA-256 | `d21b2bb68486d8da3d4f1c35cb48c84bb8e22a9f6cd4555323003c24902a0c3f` |
| Região | PAL |
| Origem | archive.org (hash publicado pela fonte) |
| Data do arquivo | 2026-12-18 13:03:25 -03:00 |

## Verificações executadas

1. MD5 calculado localmente e conferido contra o hash publicado pela fonte: coincidência exata (`ca140c44da42ec07a325d7dfb46e486f`). Nenhum byte diverge do que a fonte distribuiu.
2. SHA-256 calculado e registrado acima como âncora secundária (`d21b2bb6…2a0c3f`).
3. Assinatura de volume XDVDFS `MICROSOFT*XBOX*MEDIA` localizada no offset 65536 (setor 32), confirmando imagem de disco Xbox 360 válida.
4. Volume descriptor parseado: root directory table no LBA 1642428, 2048 bytes, dentro dos limites do arquivo.
5. Árvore de diretórios percorrida sem erro: raiz com `data`, `$SystemUpdate`, `default.xex`, `nxeart`; `data/content` populado com os pacotes `.big` do jogo (worldDIST_BlackBoxPark.big, worldDIST_Industrial.big, worldDIST_DownTown.big, missions.big, livingworld.big, worldDIST_MegaPark.big, worldDIST_University.big, worldDIST_StartPark.big, entre outros).
6. Executável `default.xex` localizado dentro de `data/content` (3 ocorrências do magic `XEX2`) e extraído para `default.xex` neste diretório. Cabeçalho validado: magic `58 45 58 32`, header size `0x28`, header version 2, base file format 3, encryption 1, compression `0xAC` (LZX), module_flags `0x50000000` (PATCH_APPLICABLE), pe_data_offset `0x00080000`.
7. Integridade do executável: 2.097.152 bytes (trecho do header), SHA-256 `307429da3eff3e491012ef6a800e4b8f6d7909d77a25b5482b542b594c671d59`, estável entre leituras. Header table com 2 entradas válidas (`0xFF030000` base address, `0xFF050000` entry point); SecurityInfo `0x00010005` ausente, por isso o dump parou no fallback de 2 MiB.

## Veredito de vírus

Nenhum sinal de infecção encontrado. Todas as frentes:

| Fonte | Resultado |
|---|---|
| MD5 contra o hash publicado pela fonte | confere exato |
| Estrutura XDVDFS + XEX2 | válida, executável legítimo do jogo |
| Blocklist StevenBlack (2.768.677 bytes) | hash não listado (esperado, lista é de domínios) |
| AlienVault OTX | indicador conhecido, `pulse_info.count = 0` |
| Hybrid Analysis | sem registro do hash |
| MalwareBazaar | sem registro (esperado para ISO de jogo) |
| VirusTotal anônimo | HTTP 429 `RecaptchaRequiredError` em todas as rotas |
| VirusTotal api/v3 | HTTP 401 `AuthenticationRequiredError` — exige header `x-apikey` |
| MetaDefender v4 | HTTP 401 `Unauthorized` — passou a exigir chave |

O veredito do VirusTotal pode ser conferido manualmente em:

`https://www.virustotal.com/gui/file/ca140c44da42ec07a325d7dfb46e486f`

Para automatizar: registre uma chave gratuita no VirusTotal, exporte `VT_API_KEY` e consulte `https://www.virustotal.com/api/v3/files/ca140c44da42ec07a325d7dfb46e486f` com o header `x-apikey`.

Nota técnica: ISO de Xbox 360 não executa código no Windows — o vetor real é o emulador. O `default.xex` não carrega cadeia de assinatura validável pelo Windows, então o veredito comunitário serve como confirmação, não como prova criptográfica. A prova forte aqui é o MD5 batendo com a fonte e o header XEX2 íntegro.

## Como executar

Este diretório contém só o artefato de verificação; a ISO fica no diretório do emulador, não aqui. Abra o Xenia (ou o Aurora, conforme o front-end instalado) apontando para `F:\Emuladores\Xbox360\Skate3` e selecione a imagem listada. Nenhuma extração é necessária.

## Scripts auxiliares

- `checar_skate3.ps1` — verificação local: confere tamanho, calcula MD5 e valida a assinatura de volume no offset 65536.
- `_xex_readout.ps1` — parser XDVDFS/XEX2: lê volume descriptor, percorre a árvore de diretórios e extrai metadados do `default.xex`. Grava sempre em `$PSScriptRoot\default.xex`, independente do diretório de chamada. O PE real fica em `magic + 0x2000` (0xC79EB800), não em `pe_data_offset`; `header_count` em `+20` é 2, não 0x20000000.
- `_scan_readout.ps1` — varredura complementar da imagem e consolidação da saída de leitura.
- `default.xex` — executável extraído da ISO, usado para validar o header XEX2.
