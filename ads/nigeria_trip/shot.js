const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const p = await b.newPage({viewport:{width:1080,height:1920}});
 for (const [q,out] of JSON.parse(process.argv[2])) { await p.goto('file://'+__dirname+'/card.html?'+q); await p.waitForTimeout(700); await p.screenshot({path:out}); }
 await b.close(); })();
