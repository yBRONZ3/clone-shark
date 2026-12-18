import json
p = r'H:\Temp\opencode\clone-shark\traffic-map.json'
d = json.load(open(p,'r',encoding='utf-8'))
def walk(x, depth=0):
    if depth>3: return
    if isinstance(x, dict):
        for k,v in list(x.items())[:12]:
            extra = ''
            if isinstance(v,(list,dict,str)): extra=f' len={len(v)}'
            print('  '*depth + str(k) + ' : ' + type(v).__name__ + extra)
            if k in ('routes','items','pages','entries','data','endpoints','byRoute') and isinstance(v,(list,dict)):
                walk(v, depth+1)
    elif isinstance(x, list):
        print('  '*depth + f'[list len={len(x)}]')
        if x: walk(x[0], depth+1)
walk(d)
# collect route names
routes=[]
if isinstance(d,dict):
    for k in ('routes','items','pages','entries'):
        v=d.get(k)
        if isinstance(v,list):
            for it in v:
                if isinstance(it,dict):
                    r=it.get('route') or it.get('path') or it.get('name')
                    if r: routes.append(r)
    # maybe dict keyed by route
    if not routes:
        for k,v in d.items():
            if isinstance(v,dict) and ('endpoints' in v or 'items' in v or 'apiItems' in v):
                routes.append(k)
print('ROUTES_FOUND=', routes[:60])
