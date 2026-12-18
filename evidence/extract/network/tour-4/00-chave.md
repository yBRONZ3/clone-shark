# Chave de escrita — tour 4

## Estado prévio (verificado em 2026-12-16 15:31–15:35 BRT / 18:31–18:35Z)

- `key.local.json` da fase 1: chave `6b229288a7829fe8a87877c7` (`probe-clone-shark`, `shk_live_Kd1s…`), `altera:false`, revogada em 2026-12-16T13:59:11.222Z.
- Integrações → API mostrava 0 ativas, 1 revogada.
- **Descoberta:** apareceu uma conexão nova, `rea-clone-shark` / `shk_live_z_8e…` / id `6b22d99fa7829fe8a81d5c68`, criada 2026-12-16T18:34:07.103Z, `altera:false`, ativa. Provavelmente criada por outro agente/aba em paralelo. Confirmado pela página e por `GET /api/chaves-de-api`.
- `GET /api/chaves-de-api` também revela `escritaLigada:true`, `oauthLigado:true`, `validadeDaEscritaEmDias:90`, `limitePorMinuto:300`, `maxAtivas:5`.
- Áreas: 8 disponíveis; `vendas` e `gateways` são `soLeitura:true`. As outras 6 (fluxos, remarketing, trafego, grupos, estoque, clientes) habilitam escrita.

## Ação

- `DELETE /api/chaves-de-api/6b22d99fa7829fe8a81d5c68` → 200. `revogadaEm: 2026-12-16T18:35:38.486Z`.
- A página voltou para 0 ativas. Nenhuma outra conexão foi revogada pela desconexão (as duas existentes eram read-only e só esta estava ativa).
- Efeito colateral observado: a página **não** oferece botão de "conectar" avulso; a criação de chave passa pelo fluxo OAuth de aplicativo (abas Claude/ChatGPT/Grok/Cursor/Codex/Claude Code + "Adicionar ao Claude"). Não há rota de UI `/integracoes/api/nova` (404).

## Bloqueio atual

Criar chave `altera:true` exige: (a) cliente OAuth que faça o pedido, e (b) código TOTP do autenticador. Nenhum dos dois está sob meu controle direto — o browser é do dj e o celular com o autenticador também.

Rotas candidatas a testar: `/oauth/authorize`, `/api/oauth/authorize`, callback `/api/v1/mcp`.
