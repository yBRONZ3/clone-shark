const fs = require('fs');
const p = process.argv[2];
const raw = fs.readFileSync(p, 'utf8');
const htmlKey = raw.indexOf('{"html":"');
const rscKey = raw.lastIndexOf('","rscScripts":');
const urlKey = raw.lastIndexOf(',"url":"');
const end = raw.lastIndexOf('}');
console.log(JSON.stringify({htmlKey, rscKey, urlKey, end, len: raw.length, tail: raw.slice(-200)}));
