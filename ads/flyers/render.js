const { chromium } = require('playwright');
const fs = require('fs');
const F = JSON.parse(fs.readFileSync(__dirname + '/flyers.json', 'utf8'));
const P = JSON.parse(fs.readFileSync(__dirname + '/portraits.json', 'utf8'));
const img = p => 'data:image/jpeg;base64,' + fs.readFileSync(__dirname + '/' + p.local).toString('base64');
const esc = s => String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/\n/g,'<br>');
const icons = `
<svg viewBox="0 0 48 48" width="54" height="54"><rect x="2" y="9" width="44" height="30" rx="9" fill="#FF0000"/><path d="M20 17 L32 24 L20 31 Z" fill="#fff"/></svg>
<svg viewBox="0 0 48 48" width="54" height="54"><defs><linearGradient id="ig" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#FEDA75"/><stop offset=".35" stop-color="#FA7E1E"/><stop offset=".65" stop-color="#D62976"/><stop offset="1" stop-color="#4F5BD5"/></linearGradient></defs><rect x="3" y="3" width="42" height="42" rx="12" fill="url(#ig)"/><rect x="12" y="12" width="24" height="24" rx="7" fill="none" stroke="#fff" stroke-width="3"/><circle cx="24" cy="24" r="5.5" fill="none" stroke="#fff" stroke-width="3"/><circle cx="32" cy="16" r="1.8" fill="#fff"/></svg>
<svg viewBox="0 0 48 48" width="54" height="54"><circle cx="24" cy="24" r="21" fill="#1877F2"/><path d="M26.5 38V26.5h3.8l.6-4.5h-4.4v-2.8c0-1.3.4-2.2 2.2-2.2h2.3v-4a30 30 0 0 0-3.4-.2c-3.4 0-5.7 2-5.7 5.8V22H18v4.5h3.9V38z" fill="#fff"/></svg>`;
const html = f => {
  const sci = f.kind.startsWith('SCIENCE'); const por = P[f.id]; const cap=t=>t.charAt(0).toUpperCase()+t.slice(1); const dense=!!f.rule;
  const body = f.rule
    ? `<table class="rules">${f.rule.map(([n,t])=>`<tr><td class="n">${n}</td><td>${esc(t)}</td></tr>`).join('')}</table>`
    : `<div class="formula">${esc(f.formula)}</div>`;
  return `<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@800;900&family=Inter:wght@500;600;700;800&display=swap" rel="stylesheet"><style>
*{box-sizing:border-box;margin:0}body{width:1080px;height:1350px;font-family:Inter,sans-serif;background:#F7F8FC;color:#0B2470;display:flex;flex-direction:column;overflow:hidden}
.top{background:linear-gradient(120deg,#0B2470,#1F45C8);color:#fff;padding:34px 60px 30px;position:relative}body.hp .top{min-height:330px}
.brand{font-weight:800;letter-spacing:.12em;font-size:23px;text-transform:uppercase;color:#F5B70A}.brand span{display:block;color:#fff;letter-spacing:.03em;text-transform:none;font-weight:600;font-size:24px;margin-top:4px}
.tag{display:inline-block;margin-top:22px;background:${sci?'#F28C28':'#F5B70A'};color:#0B2470;font-weight:800;letter-spacing:.14em;font-size:22px;padding:8px 20px;border-radius:30px}
.num{position:absolute;right:60px;top:30px;font-family:'Playfair Display',serif;font-size:96px;font-weight:900;color:rgba(255,255,255,.14)}
body.hp h1{max-width:680px}.idn{margin-left:14px;font-weight:800;font-size:22px;color:rgba(255,255,255,.55)}.por{position:absolute;right:50px;top:26px;width:250px;text-align:center}.ph{width:230px;height:230px;margin:0 auto;border-radius:50%;border:7px solid #F5B70A;background-size:cover;background-position:center 18%;box-shadow:0 8px 24px rgba(0,0,0,.35)}.pn{margin-top:10px;font-weight:800;font-size:22px;color:#fff;line-height:1.15}.pn small{display:block;font-weight:600;font-size:18px;color:#F5B70A}body.hp main{gap:15px;padding-top:24px}body.hp .box{font-size:30px;padding:15px 24px}body.hp .formula{font-size:52px;padding:22px 28px}body.hp .try{padding:15px 24px;font-size:29px}body.hp footer{margin-top:16px;padding:14px 60px}body.hp .rules{font-size:26px}.credit{font-size:15px;color:#6b7393;text-align:center;padding:0 0 10px;background:#fff}
h1{font-family:'Playfair Display',serif;font-weight:900;font-size:66px;line-height:1.06;margin-top:16px;max-width:900px}
main{flex:1;min-height:0;padding:30px 60px 0;display:flex;flex-direction:column;gap:22px}
.formula{background:#fff;border:4px solid #0B2470;border-bottom:12px solid #F5B70A;border-radius:24px;padding:30px 34px;font-size:60px;font-weight:800;text-align:center;line-height:1.2}
.rules{width:100%;border-collapse:separate;border-spacing:0 6px;font-size:28px;font-weight:600}.rules td{background:#fff;padding:7px 20px}.rules td.n{width:92px;text-align:center;background:#0B2470;color:#F5B70A;font-weight:800;border-radius:14px 0 0 14px;font-size:34px}.rules td:last-child{border-radius:0 14px 14px 0}
.box{background:#fff;border-radius:20px;padding:22px 28px;font-size:33px;line-height:1.36;font-weight:500;border-left:10px solid #1F45C8}.box b{display:block;font-size:20px;letter-spacing:.14em;color:#F28C28;margin-bottom:6px}
.why{border-left-color:#F5B70A}.hist{border-left-color:#F28C28;font-style:italic}
.try{margin-top:auto;background:#0B2470;color:#fff;border-radius:20px;padding:20px 28px;font-size:31px;font-weight:700;display:flex;gap:16px;align-items:center}.try span{background:#F5B70A;color:#0B2470;border-radius:12px;padding:6px 14px;font-size:22px;letter-spacing:.1em;font-weight:800;white-space:nowrap}
body.dense .box{font-size:28px;padding:16px 24px}body.dense h1{font-size:60px}footer{margin-top:24px;background:#fff;border-top:8px solid #F5B70A;padding:20px 60px;display:flex;align-items:center;justify-content:space-between}
.icons{display:flex;gap:16px;align-items:center}.icons em{font-style:normal;font-weight:700;font-size:24px;margin-left:6px;color:#0B2470}
.site{font-weight:800;font-size:38px;color:#0B2470}
</style></head><body class="${dense?'dense':''} ${por?'hp':''}">
<div class="top"><div class="brand">Tools for Mastering Mathematics &amp; Science<span>from AmosTheMathGuy</span></div>${por?`<div class="por"><div class="ph" style="background-image:url(${img(por)})"></div><div class="pn">${esc(por.name)}<small>${esc(por.dates)}</small></div></div>`:`<div class="num">#${f.id}</div>`}<span class="tag">${f.kind}</span><span class="idn">#${f.id}</span><h1>${esc(f.title)}</h1></div>
<main>${body}
<div class="box"><b>EXAMPLE</b>${esc(f.example)}</div>
${f.why?`<div class="box why"><b>${/^Tip/.test(f.why)?'TIP':/^Why it matters/.test(f.why)?'WHY IT MATTERS':'WHY IT WORKS'}</b>${esc(cap(f.why.replace(/^Why (it works|it matters): ?/,'').replace(/^Tip: /,'')))}</div>`:''}
${f.history?`<div class="box hist"><b>FROM HISTORY</b>${esc(f.history)}</div>`:''}
<div class="try"><span>TRY IT</span>${esc(f.try)}</div></main>
<footer><div class="icons">${icons}<em>AmosTheMathGuy</em></div><div class="site">AmosTheMathGuy.com</div></footer>${por?`<div class="credit">Image: ${esc(por.name)}, public domain, via Wikimedia Commons</div>`:''}
</body></html>`;
};
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
const only=process.argv[2];
for(const f of F){ if(only&&f.id!==only)continue; await p.setContent(html(f),{waitUntil:'networkidle'});
 const over=await p.evaluate(()=>document.querySelector('footer').getBoundingClientRect().bottom>1351 || document.querySelector('main').scrollHeight>document.querySelector('main').clientHeight+2);
 await p.screenshot({path:`${__dirname}/png/TMM_flyer_${f.id}.png`}); console.log(f.id,over?'OVERFLOW':'ok');}
await b.close();})();
