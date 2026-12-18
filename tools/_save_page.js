const fs = require('fs');
const p = process.argv[2];
const raw = fs.readFileSync(p, 'utf8');
let d = JSON.parse(raw);
// tool output may be wrapped
if (d && d.html === undefined && d.content) d = d.content;
if (typeof d === 'string') d = JSON.parse(d);
const name = (d.url || 'page').replace(/[^a-z0-9]+/gi, '_').replace(/^_+|_+$/g, '') || 'root';
fs.mkdirSync('H:/Temp/opencode/clone-shark/extract/html', { recursive: true });
fs.mkdirSync('H:/Temp/opencode/clone-shark/extract/rsc', { recursive: true });
fs.writeFileSync('H:/Temp/opencode/clone-shark/extract/html/' + name + '.html', d.html || '', 'utf8');
fs.writeFileSync('H:/Temp/opencode/clone-shark/extract/rsc/' + name + '.json', JSON.stringify(d.rscScripts || []), 'utf8');
console.log(JSON.stringify({ name, htmlLen: (d.html||'').length, rscCount: (d.rscScripts||[]).length }));
