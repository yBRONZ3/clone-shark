import json, re, os
base=r'H:\Temp\opencode\clone-shark'
SENSITIVE_KEY_RE = re.compile(r'(token|secret|password|passwd|authorization|cookie|api[_-]?key|pix|cpf|cnpj|email|phone|telefone|whatsapp|documento|taxid|webhook.?url|endpoint.?secret|signature|hmac|bearer|address|wallet)', re.I)
SENSITIVE_HEADER_NAMES = {'cookie','set-cookie','authorization','x-api-key','x-auth-token','x-csrf-token','x-xsrf-token','x-access-token','x-refresh-token','x-supabase-auth'}

def mask_value(v, key_hint=None):
    if v is None: return None
    if isinstance(v, bool): return v
    if isinstance(v, (int,float)):
        if isinstance(v,int) and abs(v)>10**6: return '[REDACTED:number]'
        return v
    if isinstance(v,str):
        if key_hint and SENSITIVE_KEY_RE.search(key_hint): return f'[REDACTED:{key_hint[:30]}]'
        if re.search(r'[A-Za-z0-9_\-]{20,}\.[A-Za-z0-9_\-]{10,}', v): return '[REDACTED:jwt-like]'
        if re.search(r'https?://[^\s]*[?&](token|key|secret|auth)=', v, re.I): return '[REDACTED:url-with-secret]'
        if re.search(r'@[^@\s]+\.[^@\s]+', v): return '[REDACTED:email-like]'
        return v
    if isinstance(v,list): return [mask_value(x) for x in v]
    if isinstance(v,dict):
        out={}
        for k,val in v.items():
            if SENSITIVE_HEADER_NAMES and k.lower() in SENSITIVE_HEADER_NAMES:
                out[k]='[REDACTED:header]'
            elif SENSITIVE_KEY_RE.search(k):
                out[k]=mask_value(val, key_hint=k)
            else:
                out[k]=mask_value(val)
        return out
    return str(v)

for name in ['roleta-network.json','roleta-network-summary.json','webhooks-network.json','webhooks-network-summary.json']:
    p=os.path.join(base,name)
    if not os.path.exists(p):
        print('missing', name); continue
    d=json.load(open(p,'r',encoding='utf-8'))
    json.dump(mask_value(d), open(p,'w',encoding='utf-8'), ensure_ascii=False, indent=2)
    print('resanitized', name)
