// Self-marking practice. Every question is made from a seed, so a set can be marked again later and always gives the same result.
// The question makers are in practice-a.js to practice-i.js: five for each lesson, easiest first (a to d Volume 1, e Primary, f and g SS, h Early Years, i Nursery). A set asks each one twice.
const PRACTICE=(()=>{
const VERSION=1,BANK={};
const rng=s=>()=>{s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
const gcd=(a,b)=>b?gcd(b,a%b):Math.abs(a),lcm=(a,b)=>a*b/gcd(a,b),D=v=>+(+v).toFixed(8);
// Numbers as people read them: commas and a real minus sign
const N=v=>typeof v==='number'?(D(v)<0?'−':'')+Math.abs(D(v)).toLocaleString('en-US',{maximumFractionDigits:8}):String(v).replace(/-/g,'−'),P=v=>v<0?`(${N(v)})`:N(v),$=v=>'$'+(Number.isInteger(D(v))?N(v):Math.abs(v).toLocaleString('en-US',{minimumFractionDigits:2,maximumFractionDigits:2}));
const mt=s=>/^[\d.,]+$/.test(s)?`<mn>${s}</mn>`:/^[a-z]$/.test(s)?`<mi>${s}</mi>`:`<mtext>${s}</mtext>`;
const fr=(a,b)=>`<math><mfrac>${mt(String(a))}${mt(String(b))}</mfrac></math>`,rt=(a,k)=>`<math>${k?`<mroot>${mt(String(a))}<mn>${k}</mn></mroot>`:`<msqrt>${mt(String(a))}</msqrt>`}</math>`,mx=(w,a,b)=>w+fr(a,b),up=e=>`<sup>${N(e)}</sup>`,sub=e=>`<sub>${e}</sub>`;
const low=(a,b)=>{const g=gcd(a,b)*(b<0?-1:1);return b/g===1?String(a/g):`${a/g}/${b/g}`};
// A fraction in lowest terms, ready to show
const F=(a,b)=>{const[p,q]=low(a,b).split('/');return q?(p<0?'−':'')+fr(Math.abs(p),q):N(+p)};
const X='<i>x</i>',Y='<i>y</i>',v_=v=>`<i>${v}</i>`;
const co=(c,v)=>v?(c===1?'':c===-1?'−':N(c))+v:N(c),T=(c,v='')=>c===0?'':c<0?` − ${co(-c,v)}`:` + ${co(c,v)}`,lin=(a,b,v=X)=>a?co(a,v)+T(b):N(b),quad=(a,b,c,v=X)=>co(a,v+up(2))+T(b,v)+T(c);
const ones='zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split(' '),tens='  twenty thirty forty fifty sixty seventy eighty ninety'.split(' ');
const words=k=>k<20?ones[k]:k<100?tens[k/10|0]+(k%10?'-'+ones[k%10]:''):k<1000?ones[k/100|0]+' hundred'+(k%100?' '+words(k%100):''):k<1e6?words(k/1000|0)+' thousand'+(k%1000?', '+words(k%1000):''):words(k/1e6|0)+' million'+(k%1e6?', '+words(k%1e6):'');
const yn=b=>({a:b?'Yes':'No',o:['Yes','No'],fix:1}),NAMES=['Ada','Musa','Lena','Diego','Mei','Ravi','Sara','Kofi','Emma','Tunde','Yuki','Omar'];
// Pictures
const INK='#101f4d',BLUE='#1B3A8A',ORG='#E87722',PALE='#cdd6ec',svg=(w,h,l,g)=>`<svg class="grid" viewBox="0 0 ${w} ${h}" role="img" aria-label="${l}"><g font-size="14" fill="${INK}">${g}</g></svg>`,tx=(x,y,s,m='middle')=>`<text x="${x}" y="${y}" text-anchor="${m}" font-weight="600">${s}</text>`,ln=(d,c=INK,w=2,f='none')=>`<path d="${d}" stroke="${c}" stroke-width="${w}" fill="${f}"/>`;
const clock=(h,m)=>{const p=(a,r)=>[110+r*Math.sin(a*Math.PI/180),110-r*Math.cos(a*Math.PI/180)].map(v=>v.toFixed(1)).join(' ');let g=`<circle cx="110" cy="110" r="100" fill="#fff" stroke="${INK}" stroke-width="4"/>`;for(let i=1;i<=12;i++){const[x,y]=p(i*30,82).split(' ');g+=`<text x="${x}" y="${+y+6}" text-anchor="middle" font-size="18" font-weight="700">${i}</text>`}
 g+=ln(`M110 110L${p(h%12*30+m/2,48)}`,BLUE,8)+ln(`M110 110L${p(m*6,74)}`,ORG,5)+`<circle cx="110" cy="110" r="6"/>`;return svg(220,220,`A clock. The short hand is ${m?'past':'on'} the ${h}. The long hand is on the ${m/5||12}.`,g)};
const plane=(pts,lines=[])=>{const s=22,o=132,at=v=>o+v*s;let g='';for(let i=-5;i<=5;i++)g+=ln(`M${at(i)} 11V253M11 ${at(i)}H253`,PALE,1);for(const i of[-5,-3,-1,1,3,5])g+=`<text x="${at(i)}" y="${o+15}" text-anchor="middle" font-size="12">${N(i)}</text><text x="${o-6}" y="${at(-i)+4}" text-anchor="end" font-size="12">${N(i)}</text>`;g+=ln(`M${o} 6V258M6 ${o}H258`);
 lines.forEach(([m,b],k)=>{const e=[-5.4,5.4].flatMap(x=>[[x,m*x+b]]).concat(m?[-5.4,5.4].map(y=>[(y-b)/m,y]):[]).filter(q=>Math.abs(q[0])<=5.41&&Math.abs(q[1])<=5.41).sort((a,c)=>a[0]-c[0]);g+=ln(`M${at(e[0][0])} ${at(-e[0][1])}L${at(e[e.length-1][0])} ${at(-e[e.length-1][1])}`,k?ORG:BLUE,3)});
 pts.forEach(([x,y,l])=>g+=`<circle cx="${at(x)}" cy="${at(-y)}" r="6" fill="${ORG}"/><text x="${at(x)+(x===-1?-20:9)}" y="${at(-y)+(y===-1?20:-8)}" font-size="16" font-weight="700" stroke="#fff" stroke-width="4" paint-order="stroke">${l}</text>`);
 return svg(264,264,[...pts.map(([x,y,l])=>`Point ${l} is ${Math.abs(x)} ${x<0?'left':'right'} and ${Math.abs(y)} ${y<0?'down':'up'} from the center`),...lines.map(([m,b])=>`A straight line through (0, ${b}) and (1, ${m+b})`)].join('. '),g)};
const bars=(ls,vs,step,unit)=>{const top=Math.ceil(Math.max(...vs)/step)*step,h=v=>180-150*v/top;let g='';for(let v=0;v<=top;v+=step)g+=ln(`M40 ${h(v)}H300`,PALE,1)+tx(34,h(v)+5,v,'end');ls.forEach((l,i)=>{const w=250/ls.length,x=45+i*w;g+=`<rect x="${x+w*.15}" y="${h(vs[i])}" width="${w*.7}" height="${180-h(vs[i])}" fill="${BLUE}"/>`+tx(x+w/2,198,l)});return svg(310,206,`Bar chart of ${unit}. ${ls.map((l,i)=>l+' '+vs[i]).join(', ')}`,g+ln('M40 24V180H304'))};
const path=(pts,mx_,my,sx,sy,lx,ly)=>{const x=v=>44+240*v/mx_,y=v=>180-150*v/my;let g='';for(let v=0;v<=my;v+=sy)g+=ln(`M44 ${y(v)}H284`,PALE,1)+tx(38,y(v)+5,v,'end');for(let v=0;v<=mx_;v+=sx)g+=ln(`M${x(v)} 30V180`,PALE,1)+tx(x(v),197,v);return svg(300,222,`Line graph. ${lx} across, ${ly} up. Points: ${pts.map(p=>`(${p})`).join(', ')}`,g+ln('M44 24V180H290')+ln('M'+pts.map(p=>x(p[0])+' '+y(p[1])).join('L'),ORG,4)+tx(164,216,lx)+tx(6,16,ly,'start'))};
const ray=(k,open,right)=>{const x=v=>150+(v-k)*32;let g=ln('M10 40H290')+ln(right?`M150 40H284M274 32L286 40L274 48`:`M150 40H16M26 32L14 40L26 48`,ORG,5);for(let v=k-4;v<=k+4;v++)g+=ln(`M${x(v)} 34V46`)+tx(x(v),66,N(v));return svg(300,76,`Number line. ${open?'Open':'Filled'} circle at ${k}, arrow to the ${right?'right':'left'}`,g+`<circle cx="150" cy="40" r="7" fill="${open?'#fff':ORG}" stroke="${ORG}" stroke-width="3"/>`)};
const rtri=(a,b,c)=>svg(290,190,`Right triangle. Short sides ${a} and ${b}. Longest side ${c}`,ln('M50 20V150H250Z',BLUE,3,'#f1f4fc')+ln('M50 134H66V150',BLUE,2)+tx(42,90,a,'end')+tx(150,172,b)+tx(166,78,c,'start'));
const ell=(w,h,a,b)=>{const s=Math.min(200/w,130/h),u=[40,20];return svg(300,190,`L-shape. Left side ${h}, bottom ${w}, top ${a}, right side ${b}. All corners are right angles`,ln(`M${u[0]} ${u[1]}h${a*s}v${(h-b)*s}h${(w-a)*s}v${b*s}h${-w*s}z`,BLUE,3,'#f1f4fc')+tx(u[0]-6,u[1]+h*s/2+5,h+' m','end')+tx(u[0]+w*s/2,u[1]+h*s+18,w+' m')+tx(u[0]+a*s/2,u[1]-6,a+' m')+tx(u[0]+w*s+6,u[1]+(h-b/2)*s+5,b+' m','start'))};
// Two parallel lines cut by a third. Angles a b / c d at the top crossing, e f / g h at the bottom one, a is top left.
const par=()=>svg(300,210,'Two parallel lines cut by a slanted line. Top crossing: a top left, b top right, c bottom left, d bottom right. Bottom crossing: e top left, f top right, g bottom left, h bottom right',ln('M20 65H280M20 145H280',BLUE,3)+ln('M198 15L102 195',ORG,3)+tx(152,56,'a')+tx(196,56,'b')+tx(140,84,'c')+tx(184,84,'d')+tx(110,136,'e')+tx(154,136,'f')+tx(98,164,'g')+tx(142,164,'h'));
const u={gcd,lcm,D,N,P,$,fr,rt,mx,up,sub,low,F,X,Y,v_,co,T,lin,quad,words,yn,NAMES,clock,plane,bars,path,ray,rtri,ell,par,H:'Write your answer as a fraction.',HS:'Write a fraction in lowest terms.'};
// Question i (0 to 4) of a lesson. Twin 0 or 1 gives a different version.
function make(id,seed,i,twin,tag=0){const s=[...id].reduce((h,c)=>Math.imul(h,31)+c.charCodeAt(0)|0,7);let q,ok;const key=q=>q.q+(q.o&&!q.fix?[...q.o].sort():''),one=twin?make(id,seed,i,0,tag):{},first=twin?key(one):'';
 for(let k=0;k<300;k++){const f=rng((seed^Math.imul(s,131)^Math.imul(i*2+twin+1+tag*10,7919)^Math.imul(k,104729))|0);for(let j=0;j<4;j++)f();const r=(a,b)=>a+Math.floor(f()*(b-a+1));r.of=x=>x[r(0,x.length-1)];r.nz=(a,b)=>{let v=0;while(!v)v=r(a,b);return v};r.mix=x=>{x=[...x];for(let j=x.length-1;j>0;j--){const m=r(0,j);[x[j],x[m]]=[x[m],x[j]]}return x};r.some=(k,a,b)=>r.mix([...Array(b-a+1).keys()].map(v=>v+a)).slice(0,k);
  q=BANK[id][i](r);if(!q)continue;q.a=String(typeof q.a==='number'?D(q.a):q.a);if(q.o){q.o=[...new Set([q.a,...q.o.map(String)])];q.o=q.fix?['Yes','No']:r.mix(q.o)}ok=q;if(q.q!==one.q||k>60&&key(q)!==first)break}
 q=ok;q.i=i;return q}
// Reads 3/4, 1 3/4, 0.75, 1,250, −6, $40, 25%, x = 7. Returns null when it is not a number.
function read(s){s=String(s).trim().replace(/[−–—]/g,'-').replace(/^[a-z]\s*=\s*/i,'').replace(/^(-?)\s*[$₦]\s*/,'$1').replace(/\s*(%|°|sq(uare)? ?(cm|m)|[ckm]?m([²³]|\^?[23])?|km\/h|m\/s|k?g|m?l|liters?|degrees|dollars|cents|percent|days?|weeks?|hours?|minutes?|years?)\.?$/i,'').replace(/,(?=\d{3}(\D|$))/g,'').replace(',','.').replace(/^-\s+/,'-').trim();
 let m;if(m=s.match(/^(-?)(\d+)\s+(\d+)\s*\/\s*(\d+)$/))return+m[4]?(m[1]?-1:1)*(+m[2]+m[3]/m[4]):null;
 if(m=s.match(/^(-?\d+)\s*\/\s*(-?\d+)$/))return+m[2]?m[1]/m[2]:null;return/^-?(\d+\.?\d*|\.\d+)$/.test(s)?+s:null}
const plain=s=>String(s).toLowerCase().replace(/[\s,]/g,'').replace(/^0(?=\d:)/,'');
const right=(q,x)=>x!=null&&(q.o?x===q.a:q.t?plain(x)===plain(q.a):read(x)!=null&&Math.abs(read(x)-read(q.a))<1e-9);
// What to tell a student before marking: '' when the answer can be marked
const check=(q,x)=>{if(q.o)return'';if(!String(x).trim())return'Type your answer first.';if(q.t)return'';if(read(x)==null)return'Type a number, such as 12, −5, 0.75 or 3/4.';
 if(q.s&&right(q,x)){const m=String(x).match(/(\d+)\s*\/\s*(\d+)/);if(m&&gcd(+m[1],+m[2])>1)return'Your fraction has the right value. Now write it in lowest terms.'}return''};
// Which maker each question uses. A full set is 0 0 1 1 2 2 3 3 4 4. A set of missed skills asks each one twice, with new numbers.
const plan=p=>p.only?p.only.flatMap(i=>[[i,0],[i,1]]):[0,1,2,3,4].flatMap(i=>[[i,0],[i,1]]);
function run(p){const pl=plan(p),done=pl.slice(0,p.ans.length).map(([i,t],k)=>{const q=make(p.id,p.seed,i,t),x=p.ans[k];return{q,x,ok:right(q,x)}});const nx=pl[done.length];return{done,of:pl.length,score:done.filter(d=>d.ok).length,next:nx?make(p.id,p.seed,nx[0],nx[1]):null,missed:[...new Set(done.filter(d=>!d.ok).map(d=>d.q.i))]}}
const show=q=>q.d||(q.o||q.t?q.a:q.a.includes('/')?F(...q.a.split('/').map(Number)):N(+q.a));
return{VERSION,BANK,u,add:(id,...m)=>BANK[id]=m,make,read,right,check,run,show}})();
if(typeof module!=='undefined'){globalThis.PRACTICE=PRACTICE;module.exports=PRACTICE}
