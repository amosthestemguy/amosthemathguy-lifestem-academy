const {chromium}=require('playwright');const fs=require('fs');const {execSync}=require('child_process');
const C=JSON.parse(execSync(`python3 -c "from clips import *;import json;print(json.dumps([[c[0],c[1],c[2][0][3]==0] for c in C]))"`));
const b64=f=>'data:image/png;base64,'+fs.readFileSync(f).toString('base64');const logo=b64('logo.png'),dark=b64('logo_dark.png'),amos=b64('amos.png');
const css=`*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;background:#1F1F1F;color:#fff;font-family:Barlow;position:relative;overflow:hidden}b{color:#FFD21F;font-weight:inherit}
.l{position:absolute;left:64px;top:84px;width:200px}.by{position:absolute;right:64px;top:128px;text-align:right;font:600 34px Barlow;color:#d9d9d9}
h1{position:absolute;left:64px;right:64px;top:222px;height:196px;display:flex;align-items:center;font:800 96px/0.98 'Barlow Condensed'}h1 span{display:block;text-wrap:balance}
.tg{position:absolute;left:0;right:0;top:1612px;text-align:center;font:600 34px Barlow;color:#cfcfcf}`;
const hl=s=>s.replace(/\*(.*?)\*/g,'<b>$1</b>');
(async()=>{const br=await chromium.launch();const p=await br.newPage({viewport:{width:1080,height:1920}});
for(const [id,h,v] of C){await p.setContent(`<style>${css}</style><img class=l src="${logo}"><div class=by>Amos Tarfa</div><h1><span>${hl(h)}</span></h1>${v?`<img src="${amos}" style="position:absolute;left:400px;top:500px;width:280px;height:280px;border-radius:50%;border:8px solid #FFD21F;object-fit:cover;background:#444">`:''}<div class=tg>Preparing students for <b>LIFE</b> in the age of AI</div>`);await p.evaluate(()=>document.fonts.ready);
const o=await p.evaluate(()=>{const s=document.querySelector('h1 span');return s.getBoundingClientRect().height});if(o>200)console.log('TALL',id,o);await p.screenshot({path:`../cards/${id}.png`});}
await p.setContent(`<style>${css}body{background:#FFD21F;color:#1F1F1F}</style><div style="height:1920px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:70px;padding-bottom:140px"><img src="${dark}" style="width:640px"><div style="font:800 92px/1.02 'Barlow Condensed';text-align:center;width:860px;text-wrap:balance">Preparing students for LIFE in the age of AI</div></div>`);await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:'../cards/end.png'});
await br.close()})();
