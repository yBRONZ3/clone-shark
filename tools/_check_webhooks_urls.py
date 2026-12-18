import json, re
d=json.load(open('webhooks-network.json','r',encoding='utf-8'))
s=json.dumps(d,ensure_ascii=False)
urls=re.findall(r'https?://[^"\'\\s]+', s)
bad=[u for u in urls if 'sharkbot.com.br' not in u and 'challenges.cloudflare' not in u and 'cdn-cgi' not in u and 'googletagmanager' not in u and 'google' not in u.lower() and 'fbq' not in u.lower()]
print('BAD_COUNT', len(bad))
for u in bad[:20]:
    print(u[:200])