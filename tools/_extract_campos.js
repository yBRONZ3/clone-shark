const fs=require('fs');
const base='H:/Temp/opencode/clone-shark/extract';
fs.mkdirSync(base+'/spec',{recursive:true});
const j=JSON.parse(fs.readFileSync(base+'/mcp/tools-list.json','utf8'));
const tools=j.result.tools.slice().sort((a,b)=>a.name.localeCompare(b.name));
const lines=[];
lines.push('# MCP tools — spec de campos (extraído de tools/list)');
lines.push('');
lines.push('Total: '+tools.length+' tools');
lines.push('Fonte: POST /api/v1/mcp tools/list (2026-12-16, chave read-only)');
lines.push('');
for(const t of tools){
  const sch=t.inputSchema||{};
  const props=sch.properties||{};
  const req=new Set(sch.required||[]);
  const desc=(t.description||'').replace(/\s+/g,' ').trim();
  const descFirst=desc.split(/(?<=\.)\s/)[0].slice(0,260);
  const ann=t.annotations||{};
  const flags=[];
  if(ann.readOnlyHint) flags.push('readOnly');
  if(ann.destructiveHint) flags.push('destructive');
  if(ann.idempotentHint) flags.push('idempotent');
  if(desc.startsWith('ALTERA A CONTA')) flags.push('ALTERA');
  lines.push('## '+t.name);
  lines.push('- desc: '+descFirst);
  if(flags.length) lines.push('- flags: '+flags.join(', '));
  const keys=Object.keys(props);
  if(!keys.length){ lines.push('- args: (nenhum)'); lines.push(''); continue; }
  lines.push('- args:');
  for(const k of keys){
    const v=props[k]||{};
    let typ=v.type;
    if(Array.isArray(typ)) typ=typ.join('|');
    if(!typ && v.enum) typ='enum';
    if(!typ) typ='?';
    let extra='';
    if(v.enum) extra += ' enum='+v.enum.slice(0,12).map(x=>JSON.stringify(x)).join('|');
    if(v.items) extra += ' items=' + ((v.items && v.items.type) ? v.items.type : JSON.stringify(v.items).slice(0,80));
    if(v.description) extra += ' — '+String(v.description).replace(/\s+/g,' ').slice(0,200);
    lines.push('  - '+k+': '+typ+(req.has(k)?' [OBRIG]':'')+extra);
  }
  lines.push('');
}
fs.writeFileSync(base+'/spec/campos.md', lines.join('\n'));
console.log('ok', tools.length);
