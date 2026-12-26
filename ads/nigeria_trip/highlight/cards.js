const { chromium } = require('playwright');
const L = {
 E:['Students writing the GEN Math exam','Yola, Adamawa State · October 2026'],
 A:['Students arriving for the tournament','33 schools from across Adamawa State'],
 F:['Students, teachers and families in the hall','Yola, Adamawa State · October 2026'],
 M:['Working through the problems','Teachers and volunteers at the competition'],
 L:['Students touring the library','Yola, Adamawa State · October 2026'],
 S:['Every participant recognised on stage','“You are already a winner.”'],
 W1:['1st place: Restoration High School','112 points'],
 W3:['3rd place winner','“When you fear maths, maths fears you too.”'],
 H:['Students heading home, inspired','The GEN Math community keeps growing'],
};
const html = (t,s)=>`<html><head><link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@800&family=Inter:wght@500;700;800&display=swap" rel="stylesheet"><style>
*{margin:0;box-sizing:border-box}body{width:1920px;height:930px;overflow:hidden;font-family:Inter,sans-serif;
background:radial-gradient(circle at 80% 20%,#2C5BD8 0,#1A3FAE 35%,#0B2470 100%);color:#fff;position:relative}
.bar{position:absolute;left:0;right:0;bottom:0;height:14px;background:linear-gradient(90deg,#F5B70A 0 70%,#F28C28 70% 100%)}
.ring{position:absolute;right:-160px;top:-160px;width:620px;height:620px;border:28px solid rgba(245,183,10,.18);border-radius:50%}
.ring2{position:absolute;left:-120px;bottom:-200px;width:520px;height:520px;border:22px solid rgba(242,140,40,.16);border-radius:50%}
.wrap{position:absolute;left:150px;right:150px;top:50%;transform:translateY(-50%)}
.k{display:inline-block;background:#F28C28;color:#fff;font-weight:800;letter-spacing:.14em;font-size:28px;padding:12px 26px;border-radius:40px;text-transform:uppercase}
h1{font-family:'Playfair Display',serif;font-size:104px;line-height:1.08;margin:42px 0 26px;max-width:1500px}
.rule{width:220px;height:10px;background:#F5B70A;border-radius:6px;margin-bottom:30px}
p{font-size:44px;font-weight:500;color:#F7E3A6}
.priv{position:absolute;right:60px;bottom:44px;font-size:24px;color:rgba(255,255,255,.75);font-weight:600}
</style></head><body><div class="ring"></div><div class="ring2"></div><div class="wrap"><span class="k">Gauss-Euler-Newton (GEN) Math Competition 2026</span>
<h1>${t}</h1><div class="rule"></div><p>${s}</p></div><div class="priv">Student faces kept private</div><div class="bar"></div></body></html>`;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:930}});
for(const [k,[t,s]] of Object.entries(L)){await p.setContent(html(t,s),{waitUntil:'networkidle'});await p.screenshot({path:`card_${k}.png`});}
await b.close();})();
