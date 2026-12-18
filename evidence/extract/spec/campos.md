# MCP tools — spec de campos (extraído de tools/list)

Total: 107 tools
Fonte: POST /api/v1/mcp tools/list (2026-12-16, chave read-only)

## adicionar_itens_ao_estoque
- desc: ALTERA A CONTA.
- flags: ALTERA
- args:
  - id: string [OBRIG] — id do produto de estoque (24 caracteres), de listar_estoques
  - itens: string [OBRIG] — os itens a acrescentar, UM POR LINHA (cada linha e uma conta, chave ou codigo)

## agendar_remarketing
- desc: ALTERA A CONTA.
- flags: ALTERA
- args:
  - id: string [OBRIG] — id do item (24 caracteres)
  - dados: object [OBRIG] — so os campos que mudam, com os mesmos nomes da leitura. Dentro de um objeto, so o que muda; listas seguem a ordem e o tamanho que voce mandar, e item com o mesmo _id ou id e completado com o atual

## alcance_do_remarketing
- desc: Refaz a conta de quantos leads o remarketing alcanca hoje, com os fluxos e o publico gravados nele, e atualiza o numero do cartao (estimatedReach, que so era calculado ao criar).
- flags: readOnly
- args:
  - id: string [OBRIG] — id (24 caracteres) vindo de uma das ferramentas de lista

## alterar_boas_vindas
- desc: ALTERA A CONTA.
- flags: ALTERA
- args:
  - id: string [OBRIG] — id do item (24 caracteres)
  - dados: object [OBRIG] — so os campos que mudam, com os mesmos nomes da leitura. Dentro de um objeto, so o que muda; listas seguem a ordem e o tamanho que voce mandar, e item com o mesmo _id ou id e completado com o atual

## alterar_estoque
- desc: ALTERA A CONTA.
- flags: ALTERA
- args:
  - id: string [OBRIG] — id do produto de estoque (24 caracteres), de listar_estoques
  - nome: null|string — novo nome do produto
  - mensagemDeEntrega: null|string — nova mensagem de entrega (aceita {item}, {produto} e {nome})
  - alertaAbaixoDe: null|integer — novo aviso de estoque baixo
  - maximoPorCompra: null|integer — novo maximo de unidades por compra

## alterar_fluxo
- desc: ALTERA A CONTA.
- flags: ALTERA
- args:
  - id: string [OBRIG] — id do item (24 caracteres)
  - dados: object [OBRIG] — so os campos que mudam, com os mesmos nomes da leitura. Dentro de um objeto, so o que muda; listas seguem a ordem e o tamanho que voce mandar, e item com o mesmo _id ou id e completado com o atual

## alterar_link
- desc: ALTERA A CONTA.
- flags: ALTERA
- args:
  - id: string [OBRIG] — id do item (24 caracteres)
  - dados: object [OBRIG] — so os campos que mudam, com os mesmos nomes da leitura. Dentro de um objeto, so o que muda; listas seguem a ordem e o tamanho que voce mandar, e item com o mesmo _id ou id e completado com o atual

## alterar_modo_ia
- desc: ALTERA A CONTA.
- flags: ALTERA
- args:
  - id: string [OBRIG] — id do item (24 caracteres)
  - dados: object [OBRIG] — so os campos que mudam, com os mesmos nomes da leitura. Dentro de um objeto, so o que muda; listas seguem a ordem e o tamanho que voce mandar, e item com o mesmo _id ou id e completado com o atual

## alterar_perfil_do_bot
- desc: ALTERA A CONTA.
- flags: ALTERA
- args:
  - id: string [OBRIG] — id do item (24 caracteres)
  - dados: object [OBRIG] — so os campos que mudam, com os mesmos nomes da leitura. Dentro de um objeto, so o que muda; listas seguem a ordem e o tamanho que voce mandar, e item com o mesmo _id ou id e completado com o atual

## alterar_postagens
- desc: ALTERA A CONTA.
- flags: ALTERA
- args:
  - id: string [OBRIG] — id do item (24 caracteres)
  - dados: object [OBRIG] — so os campos que mudam, com os mesmos nomes da leitura. Dentro de um objeto, so o que muda; listas seguem a ordem e o tamanho que voce mandar, e item com o mesmo _id ou id e completado com o atual

## alterar_rastreamento
- desc: ALTERA A CONTA.
- flags: ALTERA
- args:
  - id: string [OBRIG] — id do item (24 caracteres)
  - dados: object [OBRIG] — so os campos que mudam, com os mesmos nomes da leitura. Dentro de um objeto, so o que muda; listas seguem a ordem e o tamanho que voce mandar, e item com o mesmo _id ou id e completado com o atual

## alterar_reciclar
- desc: ALTERA A CONTA.
- flags: ALTERA
- args:
  - id: string [OBRIG] — id do item (24 caracteres)
  - dados: object [OBRIG] — so os campos que mudam, com os mesmos nomes da leitura. Dentro de um objeto, so o que muda; listas seguem a ordem e o tamanho que voce mandar, e item com o mesmo _id ou id e completado com o atual

## alterar_remarketing
- desc: ALTERA A CONTA.
- flags: ALTERA
- args:
  - id: string [OBRIG] — id do item (24 caracteres)
  - dados: object [OBRIG] — so os campos que mudam, com os mesmos nomes da leitura. Dentro de um objeto, so o que muda; listas seguem a ordem e o tamanho que voce mandar, e item com o mesmo _id ou id e completado com o atual

## alternar_boas_vindas
- desc: ALTERA A CONTA.
- flags: ALTERA
- args:
  - id: string [OBRIG] — id (24 caracteres) vindo de uma das ferramentas de lista

## alternar_bot_no_fluxo
- desc: ALTERA A CONTA.
- flags: ALTERA
- args:
  - fluxoId: string [OBRIG] — id do fluxo
  - botId: string [OBRIG] — id do bot (listar_bots; so_livres mostra os que nao estao em fluxo)

## alternar_postagens
- desc: ALTERA A CONTA.
- flags: ALTERA
- args:
  - id: string [OBRIG] — id da fila de postagens
  - reiniciar: boolean — so pra fila terminada: true recomeca do primeiro item

## alternar_reciclar
- desc: ALTERA A CONTA.
- flags: ALTERA
- args:
  - id: string [OBRIG] — id (24 caracteres) vindo de uma das ferramentas de lista

## anotar_pedido_sem_ferramenta
- desc: Anota, como sugestao para as proximas atualizacoes da SharkBot, o que o vendedor pediu e nenhuma ferramenta daqui faz, ou que voce tentou e nao conseguiu.
- flags: readOnly
- args:
  - pedido: string [OBRIG] — o que o vendedor queria fazer, numa frase e do jeito que ele pediu (ex.: duplicar um fluxo, criar um checkout); com tipo sugestao, a sugestao dele resumida. Sem nome de cliente, contato, token, senha 
  - tipo: string — nao_existe (nenhuma ferramenta faz isso; padrao), nao_consegui (existe ferramenta, mas nao deu certo) ou sugestao (a sugestao que o vendedor deixou)
  - area: string — a area do painel: fluxos, remarketing, links, pixels, bots, clientes, conversas, vendas, estoque, biolink, grupos, checkout, roleta, equipe ou outra
  - ferramenta: string — com nao_consegui: o nome da ferramenta que voce tentou

## aplicar_modelo_de_grupo
- desc: ALTERA A CONTA.
- flags: ALTERA
- args:
  - dados: object [OBRIG] — os campos, com os mesmos nomes da leitura (veja dicionario_de_campos)

## bloquear_cliente
- desc: ALTERA A CONTA.
- flags: ALTERA
- args:
  - leadId: string [OBRIG] — id do cliente
  - bloquear: boolean [OBRIG] — true bloqueia (o bot para de atender e as ofertas pendentes dele sao canceladas); false desbloqueia

## cancelar_agenda_do_remarketing
- desc: ALTERA A CONTA.
- flags: ALTERA
- args:
  - id: string [OBRIG] — id (24 caracteres) vindo de uma das ferramentas de lista

## catalogo_de_blocos
- desc: Todos os blocos do fluxo avancado (e do remarketing avancado): o que cada um faz, as saidas (por onde o lead segue), as regras e cada campo de configuracao.
- flags: readOnly
- args:
  - tipo: string — tipo do bloco (ex.: charge, buttons, composite_message). Vazio devolve a lista de todos os blocos

## checar_pronto_pra_vender
- desc: Confere, antes de subir anuncio, se um fluxo consegue vender: fluxo ativo, bot vivo e ligado, oferta, gateway, entrega, rastreamento e link de redirecionamento.
- flags: readOnly
- args:
  - id: string [OBRIG] — id (24 caracteres) vindo de uma das ferramentas de lista

## cobrar_no_chat
- desc: ALTERA A CONTA.
- flags: ALTERA
- args:
  - leadId: string [OBRIG] — id do cliente
  - valorCentavos: integer [OBRIG] — valor em centavos de real (R$ 19,90 = 1990). Limites em opcoes_de_cobranca
  - descricao: string [OBRIG] — o que esta sendo vendido; o cliente ve na cobranca
  - gatewayId: string [OBRIG] — id do gateway (opcoes_de_cobranca)
  - entrega: null|object — o que o cliente recebe quando pagar; sem isto, nada e entregue
  - chaveDoEnvio: string — opcional: repetir com o mesmo valor nao gera uma segunda cobranca

## como_usar_link_no_anuncio
- desc: Diz o que colar e onde no anuncio pra a venda voltar com a origem certa: o link, os parametros prontos da plataforma (com as macros dela) e a URL completa.
- flags: readOnly
- args:
  - id: string [OBRIG] — id do link (24 caracteres), de listar_links
  - plataforma: string [OBRIG] — meta, tiktok, google, kwai, x, instagram_bio, tiktok_bio, x_bio, youtube, whatsapp ou telegram

## conectar_bot
- desc: ALTERA A CONTA.
- flags: ALTERA
- args:
  - nome: string [OBRIG] — nome do bot no painel
  - token: string [OBRIG] — o token que o BotFather deu (numero:letras). O vendedor cola na conversa; nunca repita o token na resposta

## conectar_dominio
- desc: ALTERA A CONTA.
- flags: ALTERA
- args:
  - dominio: string [OBRIG] — o dominio ou subdominio do vendedor, sem http (ex.: ofertas.meusite.com)

## criar_biolink
- desc: ALTERA A CONTA.
- flags: ALTERA
- args:
  - slug: string [OBRIG] — codigo da pagina (ela abre em /b/codigo): 3 a 50 caracteres, so letras minusculas, numeros e hifen
  - nome: string — nome mostrado no topo da pagina
  - dominio: string — opcional: dominio proprio ja conectado (de listar_dominios) onde a pagina abre

## criar_boas_vindas
- desc: ALTERA A CONTA.
- flags: ALTERA
- args:
  - dados: object [OBRIG] — os campos, com os mesmos nomes da leitura (veja dicionario_de_campos)

## criar_bot_pela_conta
- desc: ALTERA A CONTA.
- flags: ALTERA
- args:
  - nome: string [OBRIG] — nome do bot, o que aparece no Telegram (ex.: Loja da Ana)
  - username: string — opcional: o @ do bot, terminando em bot (ex.: lojadaana_bot). Sem ele a SharkBot escolhe um livre a partir do nome

## criar_estoque
- desc: ALTERA A CONTA.
- flags: ALTERA
- args:
  - nome: string [OBRIG] — nome do produto
  - mensagemDeEntrega: string — modelo da mensagem que leva o item ao comprador. Aceita {item}, {produto} e {nome}. Vazio usa a mensagem padrao
  - alertaAbaixoDe: integer — avisa o vendedor quando sobrarem menos itens que isso
  - maximoPorCompra: null|integer — quantas unidades um comprador leva numa compra so. 1 = sem escolha de quantidade
  - itens: string — opcional: os primeiros itens, UM POR LINHA (cada linha e uma conta, chave ou codigo)

## criar_fluxo
- desc: ALTERA A CONTA.
- flags: ALTERA
- args:
  - dados: object [OBRIG] — os campos, com os mesmos nomes da leitura (veja dicionario_de_campos)

## criar_grupo_pela_conta
- desc: ALTERA A CONTA.
- flags: ALTERA
- args:
  - tipo: string [OBRIG] — canal ou grupo
  - nome: string [OBRIG] — nome do canal ou grupo, o que aparece no Telegram (ate 128 caracteres)
  - fluxoId: string — id do fluxo (listar_fluxos): todos os bots ligados a ele entram como administradores. Informe fluxoId ou botId
  - botId: string — sem fluxoId: id do bot (listar_bots) que entra como administrador

## criar_link
- desc: ALTERA A CONTA.
- flags: ALTERA
- args:
  - dados: object [OBRIG] — os campos, com os mesmos nomes da leitura (veja dicionario_de_campos)

## criar_postagens
- desc: ALTERA A CONTA.
- flags: ALTERA
- args:
  - nome: string [OBRIG] — nome da fila de postagens
  - botId: string [OBRIG] — id do bot que publica (de listar_bots). Tem que estar no grupo ou canal com permissao de postar
  - chatId: string [OBRIG] — id do grupo ou canal (de listar_grupos_do_bot)
  - intervalo: integer — tempo entre uma postagem e a proxima. Padrao: 1
  - unidade: string — unidade do intervalo: minutos, horas (padrao) ou dias
  - postagens: null|array [OBRIG] items=object — as postagens, na ordem de envio (ate 60): texto, botoes e, se quiser, uma imagem ou video de enviar_midia
  - voltas: integer — repetir quando terminar: quantas vezes a fila inteira roda no total, de 2 a 30. Sem este campo a fila roda uma vez e termina
  - espera: integer — so com voltas: quanto esperar depois da ultima postagem pra recomecar da primeira. Padrao: 1
  - unidadeDaEspera: string — so com voltas: unidade da espera: minutos, horas (padrao) ou dias

## criar_rastreamento
- desc: ALTERA A CONTA.
- flags: ALTERA
- args:
  - dados: object [OBRIG] — os campos, com os mesmos nomes da leitura (veja dicionario_de_campos)

## criar_reciclar
- desc: ALTERA A CONTA.
- flags: ALTERA
- args:
  - dados: object [OBRIG] — os campos, com os mesmos nomes da leitura (veja dicionario_de_campos)

## criar_remarketing
- desc: ALTERA A CONTA.
- flags: ALTERA
- args:
  - dados: object [OBRIG] — os campos, com os mesmos nomes da leitura (veja dicionario_de_campos)

## diagnostico_da_conta
- desc: O que esta quebrado na conta AGORA e travando venda: bot sem token, fluxo sem bot vivo, link apontando pra bot morto, grupo de entrega com problema, venda paga sem acesso, pixel pausado, midia sumida, oferta com preco zerado, remarketing parado.
- flags: readOnly
- args: (nenhum)

## diagnostico_do_grupo
- desc: O que o bot pode fazer num grupo ou canal (direitos de administrador) e como o grupo esta montado hoje.
- flags: readOnly
- args:
  - botId: string [OBRIG] — id do bot
  - chatId: string [OBRIG] — id do grupo ou canal

## dicionario_de_campos
- desc: O que significa CADA campo que as ferramentas devolvem e aceitam: fluxo (os tres modos), remarketing, link, rastreamento, bot, modo_ia, biolink, estoque (e estoque_item, estoque_fila), postagens (e grupo_do_bot), webhook, dominio e gateway, com o tipo e os val
- flags: readOnly
- args:
  - area: string — fluxo, remarketing, link, rastreamento, bot ou modo_ia. Vazio devolve a lista de areas
  - parte: string — opcional: so os campos que comecam com este caminho (ex.: initial, plans, upsell, subscription, cloakerV3)

## disparar_remarketing
- desc: ALTERA A CONTA.
- flags: ALTERA
- args:
  - id: string [OBRIG] — id (24 caracteres) vindo de uma das ferramentas de lista

## enviar_midia
- desc: ALTERA A CONTA.
- flags: ALTERA
- args:
  - url: string — link publico do arquivo (https://...). O servidor baixa, ate 50 MB
  - base64: string — o arquivo em base64, ate 20 MB (use url pra arquivo maior)
  - nome: string — nome do arquivo com a extensao (foto.jpg, video.mp4, audio.mp3). Com url, opcional

## enviar_no_grupo
- desc: ALTERA A CONTA.
- flags: ALTERA
- args:
  - botId: string [OBRIG] — id do bot que publica
  - chatId: string [OBRIG] — id do grupo ou canal (listar_grupos_do_bot)
  - texto: string — a mensagem (com midia, e a legenda: ate 1.024 caracteres)
  - midiaUrl: string — opcional: url de um arquivo enviado com enviar_midia
  - botoes: null|array items=object — botoes de link (opcional)

## executar_reciclar
- desc: ALTERA A CONTA.
- flags: ALTERA
- args:
  - id: string [OBRIG] — id (24 caracteres) vindo de uma das ferramentas de lista

## funil_de_upsell
- desc: Funil de upsell do fluxo basico: quem pagou a compra principal e cada etapa de upsell (ofertas recebidas, PIX gerado, pagos, receita).
- flags: readOnly
- args:
  - periodo: string — hoje, ontem, semana, mes, todo_periodo ou personalizado. Padrao: semana
  - inicio: string — so com periodo=personalizado: primeiro dia no formato AAAA-MM-DD
  - fim: string — so com periodo=personalizado: ultimo dia no formato AAAA-MM-DD
  - botId: string — opcional: filtra por um bot (id de listar_bots)
  - fluxoId: string — opcional: filtra por um fluxo (id de listar_fluxos)

## funil_do_cliente
- desc: ALTERA A CONTA.
- flags: ALTERA
- args:
  - leadId: string [OBRIG] — id do cliente
  - pausado: boolean [OBRIG] — true pausa o funil automatico deste cliente por 1 hora; false religa agora

## funil_do_fluxo
- desc: Funil de vendas de um fluxo (basico, avancado ou IA): cobrancas geradas, pagas, conversao e receita em cada etapa (compra principal, order bump, upsell, downsell) e por plano.
- flags: readOnly
- args:
  - id: string [OBRIG] — id do fluxo (24 caracteres), de listar_fluxos
  - periodo: string — hoje, 7_dias, 30_dias, todo_periodo ou personalizado. Padrao: 30_dias
  - inicio: string — so com periodo=personalizado: primeiro dia no formato AAAA-MM-DD
  - fim: string — so com periodo=personalizado: ultimo dia no formato AAAA-MM-DD

## guia
- desc: Explica a SharkBot: como funciona, fluxo basico, fluxo avancado, Modo IA, remarketing, links e anuncios, pixels, entrega e pagamento, erros comuns e limites.
- flags: readOnly
- args:
  - topico: string — topico do guia. Vazio devolve a lista de topicos

## ler_biolink
- desc: Um Bio Link inteiro: perfil, botoes, redes sociais, destaques, aparencia e numeros.
- flags: readOnly
- args:
  - id: string [OBRIG] — id (24 caracteres) vindo de uma das ferramentas de lista

## ler_cliente
- desc: A ficha de um cliente: nome, bot e fluxo, quando entrou, ultima interacao, compras (quantas, quanto gastou, a ultima), cobrancas geradas e valor pendente, se esta VIP (plano e ate quando), se esta bloqueado ou bloqueou o bot, e de onde veio.
- flags: readOnly
- args:
  - leadId: string [OBRIG] — id do cliente (_id de listar_clientes, leadId de listar_conversas, de listar_vendas ou de listar_acessos)

## ler_conversa
- desc: Uma conversa inteira: quem e o cliente (nome, quanto ja gastou, se e VIP, plano, de onde veio), os ultimos pagamentos e as mensagens recentes em ordem, com quem mandou cada uma (lead = o cliente, bot = o funil automatico, equipe = resposta manual ou desta API)
- flags: readOnly
- args:
  - leadId: string [OBRIG] — id do cliente (leadId de listar_conversas)
  - mensagens: integer — quantas mensagens recentes trazer, de 1 a 200 (padrao 40)

## ler_estoque
- desc: Um produto de estoque: nome, mensagem de entrega, numeros e em quais fluxos e remarketings ele e entregue.
- flags: readOnly
- args:
  - id: string [OBRIG] — id (24 caracteres) vindo de uma das ferramentas de lista

## ler_fluxo
- desc: Le um fluxo: configuracao do basico (inicial, planos, upsell, downsell, entrega) ou, no avancado, os blocos e as ligacoes entre eles (de, para, saida).
- flags: readOnly
- args:
  - id: string [OBRIG] — id do fluxo (24 caracteres), de listar_fluxos
  - completo: boolean — true devolve o JSON inteiro do fluxo; o padrao e um resumo sem caches e links de midia

## ler_link
- desc: Le um link de redirecionamento inteiro: endereco, fluxos e pesos, destino, protecao e numeros.
- flags: readOnly
- args:
  - id: string [OBRIG] — id (24 caracteres) vindo de uma das ferramentas de lista

## ler_modo_ia
- desc: Configuracao de um fluxo do Modo IA (id do fluxo): persona, jeito de conversar, produtos, desconto, perguntas frequentes, midias, voz, entrega, resgate de silencio e oferta depois da compra.
- flags: readOnly
- args:
  - id: string [OBRIG] — id do fluxo (24 caracteres), de listar_fluxos
  - completo: boolean — true devolve o JSON inteiro do fluxo; o padrao e um resumo sem caches e links de midia

## ler_perfil_do_bot
- desc: O perfil de um bot no Telegram, lido na hora: name (o nome), description (o texto da tela vazia do chat, antes de o cliente tocar em Iniciar) e shortDescription (aparece no perfil do bot e quando ele e compartilhado).
- flags: readOnly
- args:
  - id: string [OBRIG] — id (24 caracteres) vindo de uma das ferramentas de lista

## ler_postagens
- desc: Uma fila de postagens inteira, com cada postagem (texto, botoes, se ja saiu), quando sai a proxima, a repeticao (voltas no total, espera pra recomecar e a volta em andamento) e, se ela parou sozinha, o motivoDaParada.
- flags: readOnly
- args:
  - id: string [OBRIG] — id (24 caracteres) vindo de uma das ferramentas de lista

## ler_rastreamento
- desc: Le um perfil de rastreamento: plataforma, eventos, fluxos ligados, saude da credencial e numeros.
- flags: readOnly
- args:
  - id: string [OBRIG] — id (24 caracteres) vindo de uma das ferramentas de lista

## ler_remarketing
- desc: Le uma campanha de remarketing: mensagens, planos, audiencia, agenda e o historico de disparos.
- flags: readOnly
- args:
  - id: string [OBRIG] — id (24 caracteres) vindo de uma das ferramentas de lista

## ligar_bot_ao_fluxo
- desc: ALTERA A CONTA.
- flags: ALTERA
- args:
  - fluxoId: string [OBRIG] — id do fluxo
  - botId: string [OBRIG] — id do bot (listar_bots; so_livres mostra os que nao estao em fluxo)

## listar_acessos
- desc: Quem tem acesso aos grupos e canais pagos: cliente (nome), grupo, plano, situacao (pending = convite enviado, active = esta no grupo, left = saiu, removed = removido, expired = vencido), quando o convite foi enviado, quando entrou e ate quando vale.
- flags: readOnly
- args:
  - botId: string — opcional: so os acessos entregues por este bot
  - grupoId: string — opcional: so os acessos deste grupo ou canal (groupId de resumo_dos_acessos)
  - situacao: string — opcional: pending (convite enviado, ainda nao entrou), active (esta no grupo), left (saiu), removed (foi removido) ou expired (acesso vencido)
  - plano: string — opcional: so os acessos deste plano (nome exato, de resumo_dos_acessos)
  - periodo: string — opcional: today, 7d ou 30d (acessos criados no periodo)
  - pagina: integer — pagina, a partir de 1
  - limite: integer — acessos por pagina, de 1 a 100 (padrao 30)

## listar_biolinks
- desc: Os Bio Links da conta (paginas de links da bio): endereco, se esta no ar, visitas e cliques.
- flags: readOnly
- args: (nenhum)

## listar_boas_vindas
- desc: As mensagens de boas-vindas dos grupos e canais: grupo, bot, se esta ligada, aprovacao automatica de quem pede pra entrar, a mensagem, a midia e o botao.
- flags: readOnly
- args: (nenhum)

## listar_bots
- desc: Lista os bots da conta (nome, @, status, token valido ou nao, em quais fluxos esta, numeros) e marca quais estao LIVRES: ativos, com token valido e fora de qualquer fluxo.
- flags: readOnly
- args:
  - so_livres: boolean — true devolve so os bots livres: ativos, com token valido e fora de qualquer fluxo

## listar_clientes
- desc: Os clientes da conta um a um: nome, bot, quando entrou, ultima interacao, quanto ja gastou, quantas compras, se esta VIP (plano e vencimento), se esta bloqueado e de onde veio.
- flags: readOnly
- args:
  - busca: string — parte do nome do cliente (2 a 60 letras). A busca e so pelo nome: telefone, e-mail, @ e id do Telegram nao sao aceitos
  - botId: string — opcional: so os clientes deste bot (id de listar_bots)
  - fluxoId: string — opcional: so os clientes que entraram por este fluxo (id de listar_fluxos)
  - situacao: string — opcional: novo (nunca gerou cobranca), pendente (gerou cobranca e nao pagou), pago (ja comprou) ou bloqueado
  - vip: null|boolean — opcional: true so quem esta com o acesso VIP ativo; false so quem nao esta
  - ordem: string — recentes (padrao: quem entrou por ultimo), ultima_interacao, ultima_compra, mais_gastaram ou nome
  - pagina: integer — pagina, a partir de 1
  - limite: integer — clientes por pagina, de 1 a 50 (padrao 30)

## listar_conversas
- desc: As conversas dos clientes com os bots, da mais recente pra mais antiga: cliente (nome), bot, a ultima mensagem, quantas nao lidas, desde quando espera resposta, se o funil esta pausado e quanto ja foi vendido no chat.
- flags: readOnly
- args:
  - filtro: string — esperando (padrao: clientes esperando resposta), naolidas, pausadas (funil pausado), todas
  - botId: string — opcional: so as conversas deste bot (id de listar_bots)
  - limite: integer — quantas conversas, de 1 a 50 (padrao 30)
  - cursor: string — o campo proximo da resposta anterior, pra pegar a pagina seguinte

## listar_dominios
- desc: Os dominios proprios conectados a conta (e os compartilhados da plataforma), com a situacao da conexao e do certificado e pra onde o DNS tem que apontar.
- flags: readOnly
- args: (nenhum)

## listar_estoques
- desc: Os produtos de estoque da conta (contas, chaves e codigos a venda) com os numeros de cada um: disponiveis, separados, vendidos e vendas esperando item.
- flags: readOnly
- args: (nenhum)

## listar_fluxos
- desc: Lista os fluxos da conta (id, nome, modo basico/avancado/ia, status, bots ligados).
- flags: readOnly
- args:
  - busca: string — opcional: parte do nome do fluxo

## listar_galeria_do_chat
- desc: As midias da galeria do chat (fotos, videos, audios e arquivos que a equipe deixou prontos), com o id pra mandar em responder_cliente ou entregar numa cobranca.
- flags: readOnly
- args: (nenhum)

## listar_gateways
- desc: Os gateways de pagamento da conta: qual e cada um, se esta ativo, a prioridade (1 = principal; se falha ao gerar a cobranca, a SharkBot tenta o proximo) e em quais fluxos vale (lista vazia = todos os fluxos).
- flags: readOnly
- args: (nenhum)

## listar_grupos_do_bot
- desc: Os grupos e canais em que um bot esta, com o que ele pode fazer em cada um: se e administrador, se pode publicar e se pode convidar (o que a entrega em grupo precisa).
- flags: readOnly
- args:
  - id: string [OBRIG] — id (24 caracteres) vindo de uma das ferramentas de lista

## listar_itens_do_estoque
- desc: O CONTEUDO dos itens de um produto de estoque: as contas, chaves ou codigos em si, que sao o que o vendedor vende.
- flags: readOnly
- args:
  - id: string [OBRIG] — id do produto de estoque (24 caracteres), de listar_estoques
  - situacao: string — disponivel (padrao: os que estao a venda), entregue (os ja vendidos) ou aguardando (vendas pagas esperando item)
  - pagina: integer — pagina da lista, comecando em 1. Cada pagina traz ate 100 itens

## listar_links
- desc: Lista os links de redirecionamento e os codigos de venda (id, nome, endereco, ativo ou nao, fluxos, cliques, vendas, receita) e avisa quando o link aponta pra bot morto.
- flags: readOnly
- args:
  - busca: string — opcional: parte do nome do fluxo

## listar_postagens
- desc: As filas de postagens de Meus Grupos: nome, bot, grupo ou canal, situacao (rascunho, publicando, pausada, terminada), intervalo, repeticao (quantas voltas a fila da e em qual esta) e numeros.
- flags: readOnly
- args: (nenhum)

## listar_rastreamento
- desc: Lista os perfis de rastreamento (pixels): plataforma, eventos ligados, fluxos e checkouts ligados, numeros e se esta pausado por credencial recusada.
- flags: readOnly
- args: (nenhum)

## listar_reciclar
- desc: As configuracoes de Reciclar posts: em supergrupo com topicos, o bot reposta mensagens escolhidas de cada topico (encaminha de novo e apaga a original) pra elas voltarem ao topo, na mao ou no horario agendado.
- flags: readOnly
- args: (nenhum)

## listar_remarketing
- desc: Lista as campanhas de remarketing (id, nome, tipo basico/n8n, status, fluxos, agenda, totais).
- flags: readOnly
- args: (nenhum)

## listar_respostas_rapidas
- desc: As respostas rapidas que a equipe salvou (titulo e texto), pra reaproveitar o tom e as informacoes da conta.
- flags: readOnly
- args: (nenhum)

## listar_topicos
- desc: Os topicos de um supergrupo, com o id de cada um (pra Reciclar posts).
- flags: readOnly
- args:
  - botId: string [OBRIG] — id do bot
  - chatId: string [OBRIG] — id do grupo ou canal

## listar_vendas
- desc: As vendas e cobrancas uma a uma (a lista do Financeiro): cliente (nome), bot, fluxo, plano, valor, situacao (paid, pending, expired, refunded), gateway, meio (pix, cartao, cripto, spei, outras_moedas, stars), tipo (venda, upsell, downsell, remarketing...), qua
- flags: readOnly
- args:
  - situacao: string — opcional: paid (pagas), pending (cobranca gerada e nao paga), expired ou refunded. Sem isto vem todas
  - periodo: string — hoje (padrao), ontem, semana, mes, trimestre, ano ou all (tudo)
  - gateway: string — opcional: so as vendas deste gateway (provider de listar_gateways)
  - fluxoId: string — opcional: so as vendas deste fluxo
  - pagina: integer — pagina, a partir de 1
  - limite: integer — vendas por pagina, de 1 a 100 (padrao 30)

## listar_webhooks
- desc: Os webhooks da conta (avisos enviados a sistemas de fora): nome, endereco, eventos, fluxos, se esta ligado e os numeros de envio e de falha.
- flags: readOnly
- args: (nenhum)

## mapa_do_fluxo
- desc: Fotografia agora de um fluxo avancado: quantos leads estao em cada bloco, esperando o que (resposta, clique, pagamento, tempo), quantos travaram e quantos compraram.
- flags: readOnly
- args:
  - id: string [OBRIG] — id (24 caracteres) vindo de uma das ferramentas de lista

## mapa_do_remarketing
- desc: Para remarketing do tipo n8n: quantos leads estao em cada bloco da campanha agora.
- flags: readOnly
- args:
  - id: string [OBRIG] — id (24 caracteres) vindo de uma das ferramentas de lista

## marcar_conversa
- desc: ALTERA A CONTA.
- flags: ALTERA
- args:
  - leadId: string [OBRIG] — id do cliente
  - como: string [OBRIG] — lida, nao_lida ou respondida (tira da fila de esperando sem mandar mensagem)

## modelos_de_grupo
- desc: Os modelos de Montar grupo: estruturas prontas de grupo ou canal (topicos, mensagens fixadas, identidade, quem pode participar).
- flags: readOnly
- args: (nenhum)

## numeros_do_fluxo
- desc: Numeros de um fluxo avancado desde o inicio: quantos leads passaram por cada bloco, quantos pararam nele, total de leads, ativos, pagamentos e receita.
- flags: readOnly
- args:
  - id: string [OBRIG] — id (24 caracteres) vindo de uma das ferramentas de lista

## opcoes_de_cobranca
- desc: Os gateways que podem cobrar no chat (id, nome, metodo e moeda) e o valor minimo e maximo de uma cobranca.
- flags: readOnly
- args: (nenhum)

## personalizar_biolink
- desc: ALTERA A CONTA.
- flags: ALTERA
- args:
  - id: string [OBRIG] — id do Bio Link (24 caracteres), de listar_biolinks ou de criar_biolink
  - perfil: object — topo da pagina: name, bio, avatarUrl, showVerifiedBadge. Campos em dicionario_de_campos, area biolink, parte profile
  - botoes: null|array items=object — lista COMPLETA dos botoes (substitui a atual). Cada um: id, type (external, checkout, bot, whatsapp), label, url, description, emoji, color, textColor, enabled, order, checkoutSlug, botUsername, start
  - redes: null|array items=object — lista COMPLETA das redes sociais (substitui a atual). Cada uma: platform (instagram, tiktok, twitter, youtube, telegram, whatsapp, onlyfans, privacy, custom) e url
  - destaques: null|array items=object — lista COMPLETA dos destaques (substitui a atual). Cada um: id, title, imageUrl, linkUrl, order
  - tema: object — aparencia: backgroundType (solid, gradient, image), backgroundColor, gradientFrom, gradientTo, buttonStyle (rounded, pill, square, outline), buttonColor, buttonTextColor, textColor, nameColor, bioColo
  - seo: object — como a pagina aparece ao ser compartilhada: title, description, ogImageUrl, favicon
  - ativo: null|boolean — true poe a pagina no ar; false tira

## previa_do_modelo
- desc: Mostra o que um modelo mudaria no grupo, sem aplicar: dados = {botId, chatId, modelo} e os campos opcionais do modelo.
- flags: readOnly
- args:
  - dados: object [OBRIG] — os campos, com os mesmos nomes da leitura (veja dicionario_de_campos)

## previa_do_reenvio_em_massa
- desc: Quantos clientes receberiam um reenvio de acesso em massa por um bot: os que estao com o acesso em dia, os vencidos e o total.
- flags: readOnly
- args:
  - botId: string [OBRIG] — id do bot que entregou os acessos (de listar_bots)
  - plano: string — opcional: so os clientes deste plano (nome exato, de resumo_dos_acessos)

## reenviar_acesso
- desc: ALTERA A CONTA.
- flags: ALTERA
- args:
  - acessoId: string [OBRIG] — id do acesso (_id de listar_acessos)

## reenviar_acessos_em_massa
- desc: ALTERA A CONTA.
- flags: ALTERA
- args:
  - botId: string [OBRIG] — id do bot que manda a mensagem (de listar_bots)
  - forma: string [OBRIG] — o que o cliente recebe: grupo (convite pro grupo do Telegram), canal (convite pro canal) ou link (um endereco de fora)
  - grupoId: string — forma grupo ou canal: o chatId do grupo ou canal novo (de listar_grupos_do_bot)
  - link: string — forma link: o endereco entregue, comecando com https://
  - mensagem: string — opcional: o texto que vai junto (ate 2.000 caracteres)
  - publico: string — quem recebe: em_dia (padrao: quem esta com o acesso valendo), vencidos ou todos. Confira os numeros com previa_do_reenvio_em_massa
  - plano: string — opcional: so os clientes deste plano

## remover_acesso
- desc: ALTERA A CONTA.
- flags: ALTERA
- args:
  - acessoId: string [OBRIG] — id do acesso (_id de listar_acessos)

## responder_cliente
- desc: ALTERA A CONTA.
- flags: ALTERA
- args:
  - leadId: string [OBRIG] — id do cliente (leadId de listar_conversas)
  - texto: string — a mensagem (ate 4.096 caracteres; com midia, ate 1.024 de legenda)
  - midiaUrl: string — opcional: url de um arquivo enviado com enviar_midia (imagem, video, audio ou documento)
  - galeriaId: string — opcional: id de uma midia da galeria do chat (listar_galeria_do_chat) pra mandar junto
  - respostaRapidaId: string — opcional: id de uma resposta rapida (listar_respostas_rapidas); sem texto, vai o texto dela
  - protegido: boolean — true impede o cliente de encaminhar ou salvar a mensagem
  - chaveDoEnvio: string — opcional: um identificador seu deste envio. Se voce repetir a chamada com o mesmo valor (por exemplo, depois de um erro de rede), a mensagem nao sai duas vezes

## resultado_do_remarketing
- desc: Resultado de uma campanha: enviados, falhas, bloqueios, PIX gerados, vendas e receita, por disparo.
- flags: readOnly
- args:
  - id: string [OBRIG] — id (24 caracteres) vindo de uma das ferramentas de lista

## resumo_de_vendas
- desc: Metricas de vendas do periodo: faturamento, vendas, PIX gerados x pagos, conversao, ticket medio, comparacao com o periodo anterior, top bots, fluxos e planos.
- flags: readOnly
- args:
  - periodo: string — hoje, ontem, semana, mes, todo_periodo ou personalizado. Padrao: semana
  - inicio: string — so com periodo=personalizado: primeiro dia no formato AAAA-MM-DD
  - fim: string — so com periodo=personalizado: ultimo dia no formato AAAA-MM-DD
  - botId: string — opcional: filtra por um bot (id de listar_bots)
  - fluxoId: string — opcional: filtra por um fluxo (id de listar_fluxos)

## resumo_dos_acessos
- desc: Os numeros dos acessos aos grupos, sem nome de ninguem: quantos acessos em cada situacao, os grupos e canais (groupId, nome e quantos acessos) e os planos (nome e quantos).
- flags: readOnly
- args: (nenhum)

## situacao_do_reenvio_em_massa
- desc: O andamento do reenvio de acesso em massa da conta: quantos ja foram enviados e quantos falharam, ou se ha uma pausa antes de poder rodar outro.
- flags: readOnly
- args: (nenhum)

## sobre_a_conta
- desc: Conta e conexao em uso: nome da conta, as areas e permissoes da conexao, se ela altera a conta (alteraAConta) ou so le, fuso e moeda.
- flags: readOnly
- args: (nenhum)

## totais_de_clientes
- desc: Quantos clientes (leads) ha em cada publico, pros fluxos escolhidos: todos, quem ja comprou, quem nunca comprou, quem gerou cobranca e nunca comprou, e quem esta com o acesso vencido.
- flags: readOnly
- args:
  - fluxos: null|array [OBRIG] items=string — ids dos fluxos (de listar_fluxos), de 1 a 100. Conta os leads dos bots desses fluxos

## vendas_por_dia_da_semana
- desc: Vendas e faturamento por dia da semana (Brasilia).
- flags: readOnly
- args:
  - periodo: string — hoje, ontem, semana, mes ou todo_periodo. Padrao: semana

## vendas_por_hora
- desc: Vendas e faturamento por hora do dia (Brasilia), para achar os melhores horarios.
- flags: readOnly
- args:
  - periodo: string — hoje, ontem, semana, mes ou todo_periodo. Padrao: semana

## vendas_por_origem
- desc: De onde vieram as vendas pagas do periodo: por campanha, fonte de trafego, posicionamento e codigo de venda.
- flags: readOnly
- args:
  - periodo: string — hoje, ontem, semana, mes, todo_periodo ou personalizado. Padrao: semana
  - inicio: string — so com periodo=personalizado: primeiro dia no formato AAAA-MM-DD
  - fim: string — so com periodo=personalizado: ultimo dia no formato AAAA-MM-DD
  - botId: string — opcional: filtra por um bot (id de listar_bots)
  - fluxoId: string — opcional: filtra por um fluxo (id de listar_fluxos)

## ver_conexao_telegram
- desc: Diz se a conta do Telegram do vendedor esta conectada na SharkBot (tela Conexoes) e qual e (nome, @, desde quando).
- flags: readOnly
- args: (nenhum)

## verificar_dominio
- desc: Confere agora se o dominio ja esta apontado e com o certificado emitido.
- flags: readOnly
- args:
  - id: string [OBRIG] — id (24 caracteres) vindo de uma das ferramentas de lista
