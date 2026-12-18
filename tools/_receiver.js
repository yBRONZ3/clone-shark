const http = require('http');
const fs = require('fs');
const path = require('path');

const base = 'H:/Temp/opencode/clone-shark/extract';
for (const d of ['html','rsc','assets']) fs.mkdirSync(path.join(base,d), {recursive:true});

const manifestPath = path.join(base, 'assets_manifest.json');
const loadManifest = () => { try { return JSON.parse(fs.readFileSync(manifestPath,'utf8')); } catch { return {}; } };
const saveManifest = (m) => fs.writeFileSync(manifestPath, JSON.stringify(m, null, 2));

const receiverHtml = `<!doctype html><meta charset="utf-8"><title>receiver</title>
<body><p id="status">receiver ready</p>
<pre id="out"></pre>
<script>
async function save(payload){
  const res = await fetch('/save', {method:'POST', headers:{'content-type':'application/json'}, body: JSON.stringify(payload)});
  const j = await res.json();
  document.getElementById('status').textContent = 'saved';
  document.getElementById('out').textContent = JSON.stringify(j);
  window.__saved = j;
  return j;
}
window.addEventListener('message', async (ev) => {
  try {
    const d = ev.data;
    if (!d || d.__type !== 'shark_save') return;
    const j = await save(d.payload);
    if (ev.source) ev.source.postMessage({__type:'shark_saved', ok:true, result:j, route:d.payload?.url}, '*');
  } catch(e) {
    document.getElementById('status').textContent = 'error';
    document.getElementById('out').textContent = String(e);
  }
});
(async () => {
  if (location.hash === '#save' && window.name) {
    try {
      document.getElementById('status').textContent = 'saving...';
      const payload = JSON.parse(window.name);
      window.name = '';
      await save(payload);
    } catch(e) {
      document.getElementById('status').textContent = 'error';
      document.getElementById('out').textContent = String(e);
      window.__saveErr = String(e);
    }
  }
})();
</script>`; 

const server = http.createServer((req, res) => {
  if (req.method === 'GET' && (req.url === '/receiver' || req.url.startsWith('/receiver#'))) {
    res.writeHead(200, {'content-type':'text/html; charset=utf-8', 'cache-control':'no-store'});
    return res.end(receiverHtml);
  }
  if (req.method === 'POST' && req.url === '/save') {
    let b = '';
    req.on('data', c => b += c);
    req.on('end', () => {
      try {
        const d = JSON.parse(b);
        const name = (d.url || 'page').replace(/[^a-z0-9]+/gi,'_').replace(/^_+|_+$/g,'') || 'root';
        if (d.html) fs.writeFileSync(path.join(base,'html', name + '.html'), d.html, 'utf8');
        if (d.rscScripts) fs.writeFileSync(path.join(base,'rsc', name + '.json'), JSON.stringify(d.rscScripts), 'utf8');
        if (d.assets && Array.isArray(d.assets)) {
          const m = loadManifest();
          for (const a of d.assets) m[a] = 1;
          saveManifest(m);
        }
        const result = {ok:true, name, htmlLen:(d.html||'').length, rsc:(d.rscScripts||[]).length, assets:(d.assets||[]).length};
        console.log('saved', JSON.stringify(result));
        res.writeHead(200, {'content-type':'application/json'});
        res.end(JSON.stringify(result));
      } catch(e) {
        console.error(e);
        res.writeHead(500); res.end(String(e));
      }
    });
    return;
  }
  if (req.method === 'GET' && req.url === '/manifest') {
    res.writeHead(200, {'content-type':'application/json'});
    return res.end(JSON.stringify(loadManifest()));
  }
  res.writeHead(404); res.end('no');
});
server.listen(8787, '127.0.0.1', () => console.log('receiver listening on http://127.0.0.1:8787/receiver'));
setTimeout(()=>{ console.log('timeout exit'); process.exit(0); }, 60*60*1000);