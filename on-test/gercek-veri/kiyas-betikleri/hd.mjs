import { readFileSync } from 'node:fs'; import { createRequire } from 'node:module'; const K='/home/claude/w/kiyas/', J=createRequire(K+'mcp/package.json')('jszip');
const { readWorkbook } = await import(K+'web/js/read.js'), { toTable,findHeader } = await import(K+'web/js/core.js'), { pickSheet, loadXls } = await import(K+'mcp/files.mjs');
const b=pickSheet(await readWorkbook(new Uint8Array(readFileSync('agir/karma_tr_2_b.xlsx')),'x.xlsx',J,loadXls)); const h=findHeader(b.rows); console.log(h,JSON.stringify(b.rows.slice(h-1,h+5)));
