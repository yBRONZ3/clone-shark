import json, re

SENSITIVE_KEY_RE = re.compile(r'(token|secret|password|passwd|authorization|cookie|api[_-]?key|pix|cpf|cnpj|email|phone|telefone|whatsapp|documento|taxid|webhook.?url|endpoint.?secret|signature|hmac|bearer|address|wallet|domain|hostname|cloudflare|owner.?id|validation.?target|fallback.?origin)', re.I)

def mask_value(v, key_hint=None):
    if v is None: return None
    if isinstance(v, bool): return v
    if isinstance(v, (int,float)):
        if isinstance(v,int) and abs(v)>10**6: return "[REDACTED:number]"
        return v
    if isinstance(v,str):
        if key_hint and SENSITIVE_KEY_RE.search(key_hint):
            return f"[REDACTED:{key_hint[:30]}]"
        if re.search(r'[A-Za-z0-9_\-]{20,}\.[A-Za-z0-9_\-]{10,}', v): return "[REDACTED:jwt-like]"
        if re.search(r'https?://', v) and re.search(r'(token|key|secret|webhook)', v, re.I): return "[REDACTED:url-with-secret]"
        if len(v) > 200: return v[:120] + f"...[TRUNCATED len={len(v)}]"
        return v
    if isinstance(v,list): return [mask_value(x, key_hint) for x in v]
    if isinstance(v,dict):
        out={}
        for k,val in v.items():
            if SENSITIVE_KEY_RE.search(str(k)):
                if isinstance(val,(dict,list)): out[k]=mask_value(val,k)
                else: out[k]=f"[REDACTED:{str(k)[:30]}]"
            else:
                out[k]=mask_value(val,k)
        return out
    return str(v)

for name in ['biolink-network.json','biolink-network-summary.json','checkout-network.json','checkout-network-summary.json']:
    try:
        d=json.load(open(name,'r',encoding='utf-8'))
    except Exception as e:
        print('skip', name, e)
        continue
    d2 = mask_value(d)
    open(name,'w',encoding='utf-8').write(json.dumps(d2,ensure_ascii=False,indent=2))
    print('resanitized', name)
