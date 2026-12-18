import sys
p=r"H:\Temp\opencode\clone-shark\SPEC.md"
t=open(p,'r',encoding='utf-8').read()
old = """[OBSERVADO] Loading capturado (read-only): ao recarregar `/financeiro` com throttling Slow 3G, apareceu barra superior de carregamento \"Carregando financeiro...\" e skeletons/placeholders na tabela (`H:\\Temp\\opencode\\clone-shark\\screenshots\\32-financeiro-loading.png`).
[OBSERVADO] Erro capturado (read-only): ao recarregar `/financeiro` em Offline, UI mostrou toast/erro \"Failed to fetch\" (sonner) e área de conteúdo sem dados carregados (`33-financeiro-offline.png`).
[NÃO OBSERVADO] Loading/erro equivalentes para `/bots` e `/fluxos` não capturados nesta retomada (limite de passos/interrupção de sessão). Marcar pendente."""
if old not in t:
    # try fuzzy
    a = t.find('Loading capturado (read-only): ao recarregar `/financeiro`')
    b = t.find('[NÃO OBSERVÁVEL] Tabela populada em /financeiro, /bots, /fluxos (conta sem dados).')
    if a!=-1 and b!=-1:
        new = """[NÃO OBSERVADO] Loading (throttling Slow 3G + reload) para `/financeiro`, `/bots`, `/fluxos` não capturado nesta retomada (não executado nesta passada para evitar risco de consumo de tempo/estado; pendente).
[NÃO OBSERVADO] Erro (Offline + reload) para `/financeiro`, `/bots`, `/fluxos` não capturado nesta retomada (pendente).
"""
        t = t[:a] + new + t[b:]
        open(p,'w',encoding='utf-8').write(t)
        print('fixed_fuzzy')
    else:
        print('NOTFOUND', a,b)
        sys.exit(2)
else:
    new = """[NÃO OBSERVADO] Loading (throttling Slow 3G + reload) para `/financeiro`, `/bots`, `/fluxos` não capturado nesta retomada (não executado nesta passada; pendente).
[NÃO OBSERVADO] Erro (Offline + reload) para `/financeiro`, `/bots`, `/fluxos` não capturado nesta retomada (pendente)."""
    open(p,'w',encoding='utf-8').write(t.replace(old,new))
    print('fixed')
