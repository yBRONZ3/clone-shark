const fs=require('fs');
const p=process.argv[2];
const t=fs.readFileSync(p,'utf8');
const urls = [...new Set((t.match(/https:\/\/sharkbot\.com\.br\/api\/[^\"\s,]+/g)||[]))].sort();
console.log('COUNT', urls.length);
console.log(urls.join('\n'));
