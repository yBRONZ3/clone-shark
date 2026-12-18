const fs=require('fs');
const p='H:/Temp/opencode/clone-shark/_net_conexoes.txt';
const t=fs.readFileSync(p,'utf8');
const i=t.indexOf('{"active"');
if(i<0){console.log('no'); process.exit(0);}
const j=JSON.parse(t.slice(i));
const apis=j.exchanges.filter(e=>{try{return new URL(e.request.url).pathname.startsWith('/api/')}catch{return false}}).map(e=>({
  m:e.request.method,
  u:new URL(e.request.url).pathname + (new URL(e.request.url).search||''),
  s:e.response?.status,
  req:e.request.body?.text?(()=>{try{return JSON.parse(e.request.body.text)}catch{return (e.request.body.text||'').slice(0,300)}})():undefined,
  res:e.response?.body?.text?(()=>{try{return JSON.parse(e.response.body.text)}catch{return (e.response.body.text||'').slice(0,300)}})():undefined
}));
fs.writeFileSync('H:/Temp/opencode/clone-shark/conexoes-api.json', JSON.stringify(apis,null,2));
console.log('count', apis.length);
for (const a of apis) console.log(a.m, a.s, a.u);
