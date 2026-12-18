const fs=require('fs');
const base='H:/Temp/opencode/clone-shark/extract';
fs.mkdirSync(base+'/network',{recursive:true});
const files=[
  'C:/Users/User/AppData/Roaming/ai.larpcode.desktop.dev/xdg/data/opencode/tool-output/tool_27f072478001HMvu0LalpgFI9t',
  'C:/Users/User/AppData/Roaming/ai.larpcode.desktop.dev/xdg/data/opencode/tool-output/tool_27f0605f9001sbfH2qww3JNGWi'
];
const urls=[];
for(const f of files){
  const t=fs.readFileSync(f,'utf8');
  const m=t.match(/https:\/\/sharkbot\.com\.br\/api\/[^\"\s,\\]+/g)||[];
  for(const u of m) urls.push(u.replace(/\\+$/,''));
}
const uniq=[...new Set(urls)].sort();
const map={};
for(const u of uniq){
  try{
    const x=new URL(u); const k=x.pathname;
    if(!map[k]) map[k]={path:k, examples:[]};
    if(map[k].examples.length<3 && !map[k].examples.includes(u)) map[k].examples.push(u);
  }catch{}
}
const out=Object.values(map).sort((a,b)=>a.path.localeCompare(b.path));
fs.writeFileSync(base+'/network/api-endpoints-observed.json', JSON.stringify({capturedAt:new Date().toISOString(), count:out.length, endpoints:out}, null, 2));
console.log('endpoints', out.length);
