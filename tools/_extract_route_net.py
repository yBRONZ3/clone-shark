import json, re, sys, os

SENSITIVE_HEADER_NAMES = {
    'cookie','set-cookie','authorization','x-api-key','x-auth-token','x-csrf-token',
    'x-xsrf-token','x-access-token','x-refresh-token','x-supabase-auth'
}
SENSITIVE_KEY_RE = re.compile(r'(token|secret|password|passwd|authorization|cookie|api[_-]?key|pix|cpf|cnpj|email|phone|telefone|whatsapp|documento|taxid|webhook.?url|endpoint.?secret|signature|hmac|bearer|address|wallet)', re.I)

def mask_value(v, key_hint=None):
    if v is None:
        return None
    if isinstance(v, bool):
        return v
    if isinstance(v, (int, float)):
        if isinstance(v, int) and abs(v) > 10**6:
            return "[REDACTED:number]"
        return v
    if isinstance(v, str):
        if key_hint and SENSITIVE_KEY_RE.search(key_hint):
            return f"[REDACTED:{key_hint[:30]}]"
        if re.search(r'[A-Za-z0-9_\-]{20,}\.[A-Za-z0-9_\-]{10,}', v):
            return "[REDACTED:jwt-like]"
        if re.search(r'https?://[^\s]*[?&](token|key|secret)=', v, re.I):
            return "[REDACTED:url-with-secret]"
        if len(v) > 200:
            return v[:120] + f"...[TRUNCATED len={len(v)}]"
        return v
    if isinstance(v, list):
        if len(v) == 0: return []
        # keep shape but limit
        sample = [mask_value(v[0], key_hint)]
        if len(v) > 1:
            sample.append(f"...(+{len(v)-1} items)")
        return sample
    if isinstance(v, dict):
        out = {}
        for k, val in v.items():
            if SENSITIVE_KEY_RE.search(k):
                out[k] = "[REDACTED]" if not isinstance(val, (dict, list)) else mask_value(val, k)
            else:
                out[k] = mask_value(val, k)
        return out
    return str(type(v))

def shape_of(v):
    if v is None: return None
    if isinstance(v, bool): return "boolean"
    if isinstance(v, int): return "number(int)"
    if isinstance(v, float): return "number(float)"
    if isinstance(v, str): return f"string(len={len(v)})"
    if isinstance(v, list):
        if len(v) == 0: return {"type":"array","items":"empty"}
        return {"type":"array","items": shape_of(v[0]), "len": len(v)}
    if isinstance(v, dict):
        return {k: shape_of(val) for k, val in v.items()}
    return str(type(v))

def extract_query(url):
    if '?' not in url: return ""
    q = url.split('?',1)[1]
    # mask sensitive query params
    parts = []
    for p in q.split('&'):
        if '=' in p:
            k,v = p.split('=',1)
            if SENSITIVE_KEY_RE.search(k):
                parts.append(k+"=[REDACTED]")
            else:
                parts.append(k+"="+(v if len(v)<60 else v[:30]+"...[REDACTED]"))
        else:
            parts.append(p)
    return '&'.join(parts)

def main():
    src = sys.argv[1]
    out_json = sys.argv[2]
    out_sum = sys.argv[3]
    route = sys.argv[4] if len(sys.argv) > 4 else ''
    raw = open(src,'r',encoding='utf-8',errors='ignore').read().strip()
    # the tool output may start with {"active":false,...,"exchanges":[...]} 
    try:
        data = json.loads(raw)
    except Exception as e:
        # try to find first {
        i = raw.find('{')
        data = json.loads(raw[i:])
    exchanges = data.get('exchanges', [])
    summary = []
    api_exchanges = []
    for ex in exchanges:
        req = ex.get('request',{})
        res = ex.get('response',{})
        url = req.get('url','')
        method = req.get('method','')
        status = res.get('status')
        rtype = req.get('resourceType','')
        # skip static assets
        path = url.split('://',1)[-1]
        path = '/' + path.split('/',1)[1] if '/' in path else path
        path_only = path.split('?')[0]
        if any(path_only.startswith(p) for p in ['/icons/','/_next/static/','/images/','/_next/image','/favicon']):
            continue
        if rtype in ('Font','Image','Stylesheet','Script','Media') and '/api/' not in path_only:
            continue
        entry = {
            'route': route,
            'method': method,
            'urlPath': path_only,
            'query': extract_query(url),
            'status': status,
            'resourceType': rtype,
            'requestHeaders': {},
            'responseHeaders': {},
            'requestBodyShape': None,
            'responseBodyShape': None,
            'responseBodyMasked': None,
            'notes': ''
        }
        # headers (mask sensitive)
        for h in req.get('headers',[]):
            name = h.get('name','').lower()
            if name in SENSITIVE_HEADER_NAMES:
                entry['requestHeaders'][name] = '[REDACTED]'
            elif name in ('content-type','accept','x-trpc-source','next-action','next-router-state-tree'):
                entry['requestHeaders'][name] = h.get('value')
        for h in res.get('headers',[]):
            name = h.get('name','').lower()
            if name in SENSITIVE_HEADER_NAMES:
                entry['responseHeaders'][name] = '[REDACTED]'
            elif name in ('content-type','server','x-powered-by'):
                entry['responseHeaders'][name] = h.get('value')
        # bodies
        req_body = req.get('postData') or req.get('body')
        if isinstance(req_body, dict):
            # sometimes {mimeType, text} or {size,mimeType,...}
            text = req_body.get('text')
            if text:
                try:
                    parsed = json.loads(text)
                    entry['requestBodyShape'] = shape_of(parsed)
                    entry['requestBodyMasked'] = mask_value(parsed)
                except:
                    entry['requestBodyShape'] = f"text(len={len(text)})"
            elif 'postData' in req and isinstance(req['postData'], str):
                try:
                    parsed = json.loads(req['postData'])
                    entry['requestBodyShape'] = shape_of(parsed)
                    entry['requestBodyMasked'] = mask_value(parsed)
                except:
                    entry['requestBodyShape'] = 'text'
        elif isinstance(req_body, str):
            try:
                parsed = json.loads(req_body)
                entry['requestBodyShape'] = shape_of(parsed)
                entry['requestBodyMasked'] = mask_value(parsed)
            except:
                entry['requestBodyShape'] = f"text(len={len(req_body)})"

        res_body = res.get('body')
        if isinstance(res_body, dict):
            text = res_body.get('text')
            omitted = res_body.get('omitted')
            if text:
                try:
                    parsed = json.loads(text)
                    entry['responseBodyShape'] = shape_of(parsed)
                    entry['responseBodyMasked'] = mask_value(parsed)
                except:
                    entry['responseBodyShape'] = f"text(len={len(text)})"
                    entry['notes'] += ' response not json;'
            elif omitted:
                entry['notes'] += f" responseBody omitted: {omitted};"
        summary.append(entry)
        if '/api/' in path_only or rtype in ('Fetch','XHR'):
            api_exchanges.append(entry)

    with open(out_json,'w',encoding='utf-8') as f:
        json.dump({'route':route,'source':os.path.basename(src),'totalExchanges':len(exchanges),'relevant':summary}, f, ensure_ascii=False, indent=2)
    # compact summary
    compact = []
    for e in summary:
        compact.append({k:e[k] for k in ['route','method','urlPath','query','status','resourceType'] if k in e})
    with open(out_sum,'w',encoding='utf-8') as f:
        json.dump({'route':route,'count':len(summary),'apiCount':len(api_exchanges),'items':compact,'apiItems':[{'method':e['method'],'path':e['urlPath'],'query':e['query'],'status':e['status'],'requestBodyShape':e['requestBodyShape'],'responseBodyShape':e['responseBodyShape']} for e in api_exchanges]}, f, ensure_ascii=False, indent=2)
    print('total',len(exchanges),'relevant',len(summary),'api',len(api_exchanges))
    for e in api_exchanges:
        print(e['method'], e['status'], e['urlPath'], e['query'][:60])

if __name__ == '__main__':
    main()
