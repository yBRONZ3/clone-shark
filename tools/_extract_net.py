import json, re, sys, os
from collections import Counter

SRC = r"C:\Users\User\AppData\Roaming\ai.larpcode.desktop.dev\xdg\data\opencode\tool-output\tool_27ae2ffd40013X5PgM9zI8LT3C"
OUT = r"H:\Temp\opencode\clone-shark\gateways-network-dump.json"
OUT_SUM = r"H:\Temp\opencode\clone-shark\gateways-network-summary.json"

SENSITIVE_HEADER_NAMES = {
    'cookie','set-cookie','authorization','x-api-key','x-auth-token','x-csrf-token',
    'x-xsrf-token','x-access-token','x-refresh-token'
}
SENSITIVE_KEY_RE = re.compile(r'(token|secret|password|passwd|authorization|cookie|api[_-]?key|pix|cpf|cnpj|email|phone|telefone|whatsapp|documento|taxid|webhook.?url|endpoint.?secret|signature|hmac|bearer)', re.I)

def mask_value(v):
    if v is None:
        return None
    if isinstance(v, bool):
        return v
    if isinstance(v, (int, float)):
        # mask large integers that might be IDs/phones? keep small numbers
        if isinstance(v, int) and abs(v) > 10**6:
            return "[REDACTED:number]"
        return v
    if isinstance(v, str):
        if len(v) == 0:
            return v
        # mask urls with secrets
        if re.search(r'(token|secret|key|signature|password)=', v, re.I):
            return "[REDACTED:url-with-secret]"
        # mask emails
        if re.search(r'^[^@\s]+@[^@\s]+\.[^@\s]+$', v):
            return "[REDACTED:email]"
        # mask long hex/base64-ish tokens
        if len(v) >= 24 and re.search(r'^[A-Za-z0-9_\-\.=+/]+$', v) and re.search(r'[A-Za-z]', v) and re.search(r'[0-9]', v):
            # but keep ISO dates and common strings
            if re.match(r'^\d{4}-\d{2}-\d{2}', v):
                return v
            return "[REDACTED:token]"
        # mask phone-like
        if re.search(r'^\+?\d[\d\s\-\(\)]{8,}\d$', v):
            return "[REDACTED:phone]"
        return v
    if isinstance(v, list):
        return [mask_value(x) for x in v]
    if isinstance(v, dict):
        out = {}
        for k, val in v.items():
            if SENSITIVE_KEY_RE.search(k):
                if isinstance(val, (dict, list)):
                    out[k] = mask_value(val)
                elif isinstance(val, bool):
                    out[k] = val
                elif isinstance(val, (int,float)):
                    out[k] = "[REDACTED:number]" if isinstance(val,int) and abs(val)>10**6 else val
                elif isinstance(val, str):
                    # keep enums/short labels but mask secrets
                    if re.match(r'^(GET|POST|PUT|PATCH|DELETE|active|inactive|enabled|disabled|pending|connected|disconnected|pix|card|boleto|credit_card|debit_card)$', val, re.I):
                        out[k] = val
                    elif len(val) <= 4 and val.isupper():
                        out[k] = val
                    else:
                        out[k] = "[REDACTED]"
                else:
                    out[k] = "[REDACTED]"
            else:
                out[k] = mask_value(val)
        return out
    return str(type(v))

def shape_of(v):
    if v is None: return "null"
    if isinstance(v, bool): return "boolean"
    if isinstance(v, int): return "number"
    if isinstance(v, float): return "number"
    if isinstance(v, str): return "string"
    if isinstance(v, list):
        if not v: return []
        return [shape_of(v[0])]
    if isinstance(v, dict):
        return {k: shape_of(val) for k,val in v.items()}
    return type(v).__name__

def mask_headers(headers):
    out = []
    for h in headers or []:
        name = h.get('name','')
        value = h.get('value','')
        if name.lower() in SENSITIVE_HEADER_NAMES:
            out.append({"name": name, "value": "[REDACTED]"})
        else:
            out.append({"name": name, "value": value})
    return out

def main():
    with open(SRC,'r',encoding='utf-8',errors='ignore') as f:
        data = json.load(f)
    exchanges = data.get('exchanges', [])
    summary = []
    gateways_payload = None
    compact = []
    for ex in exchanges:
        req = ex.get('request',{})
        res = ex.get('response',{})
        url = req.get('url','')
        method = req.get('method','')
        status = res.get('status')
        # parse path
        path = url
        try:
            from urllib.parse import urlsplit
            sp = urlsplit(url)
            path = sp.path
            query = sp.query
        except Exception:
            query = ''
        entry = {
            'id': ex.get('id'),
            'method': method,
            'url': url.replace(re.search(r'(token|key|secret)=[^&]+', url).group(0), '[REDACTED]') if re.search(r'(token|key|secret)=[^&]+', url) else url,
            'path': path,
            'query': ('[REDACTED]' if re.search(r'(token|key|secret|email|phone)', query or '', re.I) else (query or '')),
            'status': status,
            'resourceType': req.get('resourceType'),
            'requestHeadersMasked': mask_headers(req.get('headers',[])),
        }
        # try to extract response body if present in dump (browse network may include body)
        body = res.get('body') or res.get('content',{}).get('text')
        parsed = None
        if body and isinstance(body, str):
            try:
                parsed = json.loads(body)
            except Exception:
                parsed = None
        if parsed is not None:
            entry['responseShape'] = shape_of(parsed)
            entry['responseMasked'] = mask_value(parsed)
            if path == '/api/integrations/gateways':
                gateways_payload = parsed
        else:
            entry['responseShape'] = None
            entry['responseMasked'] = None
            # maybe body not captured; note
        compact.append(entry)
        summary.append({'method':method,'path':path,'status':status,'resourceType':req.get('resourceType')})

    # de-dup summary
    counts = Counter((s['method'],s['path'],s['status']) for s in summary)
    summary_agg = [{'method':m,'path':p,'status':st,'count':c} for (m,p,st),c in counts.most_common()]

    out = {
        'meta': {k:data.get(k) for k in ['active','tab','startedAt','stoppedAt','entryCount','responseCount','failureCount','capturedBodyBytes','truncatedBodyCount','droppedEntryCount']},
        'summary': summary_agg,
        'exchanges': compact,
    }
    with open(OUT,'w',encoding='utf-8') as f:
        json.dump(out,f,ensure_ascii=False,indent=2)

    # gateways specific
    gw_out = {
        'found': gateways_payload is not None,
        'path': '/api/integrations/gateways',
        'responseShape': shape_of(gateways_payload) if gateways_payload is not None else None,
        'responseMasked': mask_value(gateways_payload) if gateways_payload is not None else None,
        'notes': 'Extracted from gateways page network capture. If null, body was not captured in dump; see summary for request presence.'
    }
    with open(OUT_SUM,'w',encoding='utf-8') as f:
        json.dump(gw_out,f,ensure_ascii=False,indent=2)

    print('exchanges', len(exchanges))
    print('gateways_found', gateways_payload is not None)
    for s in summary_agg:
        print(s['count'], s['method'], s['status'], s['path'])

if __name__ == '__main__':
    main()
