import {readFileSync} from 'node:fs';
const s=readFileSync('src/data/library.ts','utf8');const refs=[...s.matchAll(/source\('([^']+)'\)/g)].map(x=>x[1]);
for(const p of refs){if(!/^\d{1,2}\/\d{1,3}(?:\/\d{1,3})?$/.test(p))throw Error('Malformed source path '+p)}
console.log('Validated '+refs.length+' source URL path forms. Human scriptural review still required.');
