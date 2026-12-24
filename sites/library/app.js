// Draws the library from catalog.js, openstax.js and topics.json.
{
const $=s=>document.querySelector(s),esc=s=>String(s??'').replace(/[&<>"']/g,c=>'&#'+c.charCodeAt(0)+';');
const SHEETS='https://toolsformasteringmath.vercel.app/sheets/',pad=n=>String(n).padStart(2,'0');
const TYPE={book:'Free textbook',course:'Full free course',ours:'Book by Amos Tarfa',sheets:'Math worksheets',video:'Our video lessons',read:'Original works and reading',practice:'Practice',lab:'Simulations and tools',exam:'Official exam page'};
const C=COURSES.trim().split('\n').map(l=>{const [id,title,stage,g,sub,ints,desc,res]=l.split('|'),[a,b=a]=g.split('-').map(Number);return{id,title,stage,a,b,sub,ints:ints.split(','),desc,keys:res.split(' ')}});
const byId=Object.fromEntries(C.map(c=>[c.id,c]));
// Every resource as {type,title,from,url,pdf,img}
function item(k,c){
 if(k==='x')return{k:'x'+c.id,type:'exam',title:c.title+' on College Board',from:'College Board',url:c.stage==='ap'?'https://apstudents.collegeboard.org/courses/'+c.id:'https://clep.collegeboard.org/clep-exams/'+c.id.replace(/^clep-/,'')};
 if(k.startsWith('os:')){const s=k.slice(3),o=OPENSTAX[s];return{k,type:'book',title:o[0],from:'OpenStax',url:'https://openstax.org/details/books/'+s,pdf:o[1]}}
 const r=RES[k],amz=r[0]==='ours';return{k,type:r[0],title:r[1],from:r[2],url:amz?'https://www.amazon.com/dp/'+r[3]:r[3],img:amz&&`assets/amz/${r[3]}.jpg`}}
for(const c of C){c.lessons=[];c.res=[];for(const k of c.keys)k.startsWith('w:')?c.lessons=k.slice(2).split(',').map(Number):c.res.push(item(k,c));
 c.types=new Set(c.res.map(r=>r.type));if(c.lessons.length)c.types.add('sheets');
 c.ready=c.types.has('book')||c.types.has('course')}
const lvl=n=>n>12?'college year '+(n-12):'Grade '+n;
const when=c=>c.stage==='clep'?'Any age, when ready':c.a>12?(c.a===c.b?'College year '+(c.a-12):`College years ${c.a-12}–${c.b-12}`):c.b>12?'Grade 12 to college':c.a===c.b?lvl(c.a):`Grades ${c.a}–${c.b}`;
let T=[],topicErr=false;                                  // worksheet lessons
const S={q:'',g:'',sub:'',int:'',typ:'',tab:'c',n:24,road:0};
const store=(k,v)=>{try{if(v===undefined)return JSON.parse(localStorage.getItem('lib-'+k));localStorage.setItem('lib-'+k,JSON.stringify(v))}catch{return null}};
Object.assign(S,store('view')||{},{n:24});if(!ROADS[S.road])S.road=0;
let plan=(store('plan')||[]).filter(i=>byId[i]);

const norm=s=>s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/pre-?calc/g,'precalc').replace(/pre-?algebra/g,'prealgebra').replace(/maths\b/g,'math');
const words=()=>norm(S.q).split(/[^a-z0-9]+/).filter(Boolean);
const stem=w=>w.length>4?w.replace(/(ies|es|s|y)$/,''):w;
const hit=(txt,ws)=>{const t=' '+txt.replace(/[^a-z0-9]+/g,' ');return ws.every(w=>t.includes(' '+stem(w)))};  // matches the start of words
const topicText=c=>c.lessons.map(n=>{const l=T.find(t=>t.n===n);return l?l.title+' '+l.skills.join(' '):''}).join(' ');
function index(){for(const c of C){c.head=norm(c.title);c.txt=norm([c.title,c.desc,STAGES[c.stage],SUBJECTS[c.sub],c.ints.map(i=>INTERESTS[i]).join(' '),c.res.map(r=>r.title+' '+r.from).join(' '),EXTRA[c.id]||'',topicText(c)].join(' '))}}
const inG=c=>!S.g||(S.g==='ap'||S.g==='clep'?c.stage===S.g:c.stage!=='clep'&&c.a<=+S.g&&c.b>=+S.g);
const facets=c=>inG(c)&&(!S.sub||c.sub===S.sub)&&(!S.int||c.ints.includes(S.int));
function found(){const ws=words();return C.filter(c=>facets(c)&&(!S.typ||c.types.has(S.typ))&&hit(c.txt,ws)).map((c,i)=>[ws.length&&hit(c.head,ws)?0:1,i,c]).sort((x,y)=>x[0]-y[0]||x[1]-y[1]).map(x=>x[2])}

const hash=s=>[...s].reduce((h,c)=>(h*31+c.charCodeAt(0))%997,7);
const plural=(n,a,b=a+'s')=>n+' '+(n===1?a:b);
function has(c){const n=t=>c.res.filter(r=>r.type===t).length,o=[];const b=n('book')+n('ours');if(b)o.push(plural(b,'book'));if(n('course'))o.push(plural(n('course'),'full course'));if(c.lessons.length)o.push(plural(c.lessons.length,'worksheet set'));if(!o.length)o.push(plural(c.res.length,'resource'));return o.join(' · ')}
const card=c=>`<button class="card" style="--c:var(--${c.sub})" data-c="${c.id}"><b class="s">${SUBJECTS[c.sub]}</b><h3>${esc(c.title)}</h3><p>${esc(c.desc)}</p><small>${when(c)}<br>${has(c)}</small></button>`;
const links=r=>r.type==='ours'?`<a href="${esc(r.url)}">See on Amazon</a>`:r.type==='exam'?`<a href="${esc(r.url)}">Open</a>`:`${r.pdf?`<a href="${esc(r.pdf)}">Free PDF</a>`:''}<a href="${esc(r.url)}">${r.pdf?'Read online':r.type==='video'?'Watch free':'Open free'}</a>`;
const line=(r,x='')=>`<li><div class="cv">${r.img?`<img src="${r.img}" alt="" loading="lazy">`:''}<div><b>${esc(r.title)}</b><small>${esc(r.from)}${x}</small></div></div><div class="g">${links(r)}</div></li>`;
const topic=(l,s,i)=>{const f=k=>`${SHEETS}L${pad(l.n)}/L${pad(l.n)}-S${pad(i+1)}-${k}.pdf`;return`<li><div><b>${esc(s)}</b><small>${esc(l.title)}</small></div><div class="g"><a href="${f('notes')}">Learn it</a><a href="${f('examples')}">Examples</a><a href="${f('practice')}">Practice</a></div></li>`};

function draw(){
 store('view',{q:S.q,g:S.g,sub:S.sub,int:S.int,typ:S.typ,tab:S.tab,road:S.road});
 const list=found();
 $('#shelf').innerHTML=list.map(c=>{const h=hash(c.id);return`<button class="sp" data-c="${c.id}" title="${esc(c.title)}" style="--c:var(--${c.sub});width:${46+h%4*5}px;height:${76+h%7*4}%"><span>${esc(c.title.replace(/^(AP|CLEP) /,''))}</span><i>${c.stage==='ap'?'AP':c.stage==='clep'?'CLEP':c.a>12?'Yr '+(c.a-12):c.a}</i></button>`}).join('')||'<p class="none">Nothing on this shelf yet. Try a shorter word, or clear the filters.</p>';
 document.querySelectorAll('#grades button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.g===S.g));
 document.querySelectorAll('.tabs button').forEach(b=>b.setAttribute('aria-selected',b.dataset.t===S.tab));
 $('#li').hidden=$('#ls').hidden=$('#lt').hidden=S.tab==='w';
 let rows,html,what,ws=words();
 if(S.tab==='c'){rows=list;what=plural(rows.length,'course');html=`<div class="grid">${rows.slice(0,S.n).map(card).join('')}</div>`}
 else if(S.tab==='r'){const m=new Map;for(const c of C)if(facets(c))for(const r of c.res){if(r.type==='exam'&&S.typ!=='exam')continue;const e=m.get(r.k)||{r,cs:[]};e.cs.push(c.title);e.names=[...(e.names||[]),c.title];e.hit=e.hit||hit(c.txt,ws);m.set(r.k,e)}
  rows=[...m.values()].filter(e=>(!S.typ||e.r.type===S.typ)&&(hit(norm(e.r.title+' '+e.r.from+' '+TYPE[e.r.type]),ws)||e.hit));what=plural(rows.length,'book or resource','books and resources');
  html=`<ul class="list">${rows.slice(0,S.n).map(e=>line(e.r,`<br>${TYPE[e.r.type]} for ${esc(e.names.slice(0,3).join(', '))}${e.cs.length>3?` and ${e.cs.length-3} more`:''}`)).join('')}</ul>`;
  if(S.typ==='sheets')html='<p>Worksheets have their own tab: choose "Math worksheets by topic" above.</p>'}
 else{const ok=new Set(C.filter(c=>inG(c)).flatMap(c=>c.lessons));rows=T.filter(l=>ok.has(l.n)).flatMap(l=>l.skills.map((s,i)=>[l,s,i])).filter(([l,s])=>hit(norm(s+' '+l.title),ws));what=plural(rows.length,'math topic');
  html=T.length?`<p>Each topic has three free PDFs: a page to learn it from, ten worked examples and ten practice problems.</p><ul class="list">${rows.slice(0,S.n).map(r=>topic(...r)).join('')}</ul>`:`<p>${topicErr?'The worksheet list didn’t load. Refresh the page, or <a href="https://toolsformasteringmath.vercel.app/skills.html">open all the worksheets here</a>.':'Loading the worksheet list…'}</p>`}
 if(!rows.length&&(S.tab!=='w'||T.length))html='<p>Nothing matches yet. Try a shorter word, another tab, or clear the filters.</p>';
 const g=$('#grades [aria-pressed=true]').textContent;
 $('#count').textContent=what+(S.q?` for “${S.q}”`:'')+(S.g?` in ${g}`:'');
 $('#out').innerHTML=html;$('#more').hidden=rows.length<=S.n;}

function drawPlan(){store('plan',plan);$('#pl').innerHTML=plan.map(i=>`<li><div><b>${esc(byId[i].title)}</b><small>${when(byId[i])}</small></div><div class="row"><button class="btn b2" data-c="${i}">Open</button><button class="btn b2" data-rm="${i}" aria-label="Remove ${esc(byId[i].title)}">Remove</button></div></li>`).join('')||'<li>Nothing saved yet. Open any course and choose “Add to my plan”.</li>';$('#copy').hidden=!plan.length}
function drawRoad(){document.querySelectorAll('#rp button').forEach((b,i)=>b.setAttribute('aria-pressed',i===S.road));$('#road').innerHTML=ROADS[S.road][1].split(' ').map(i=>`<li><button data-c="${i}">${esc(byId[i].title)}<small>${when(byId[i])}</small></button></li>`).join('');$('#road').scrollLeft=0}

let cur=null;const dlg=$('#dlg');
function open(id){const c=byId[id];if(!c)return;cur=id;
 const groups=['book','course','ours','video','read','practice','lab','exam'].map(t=>[t,c.res.filter(r=>r.type===t)]).filter(g=>g[1].length);
 const next=[...new Set(ROADS.map(r=>r[1].split(' ')).filter(r=>r.includes(id)).map(r=>r[r.indexOf(id)+1]).filter(Boolean))].slice(0,5);
 const ls=c.lessons.map(n=>T.find(t=>t.n===n)).filter(Boolean);
 const h={book:'Free textbooks',course:'Full free courses',ours:'Books by Amos Tarfa',video:'Our video lessons',read:'Original works and reading',practice:'Practice',lab:'Simulations, tools and collections',exam:'About the exam'};
 dlg.style.setProperty('--c',`var(--${c.sub})`);
 dlg.innerHTML=`<div class="dh"><div><h2 id="dt" style="margin:0">${esc(c.title)}</h2><p>${esc(c.desc)}</p><p>${SUBJECTS[c.sub]} · ${when(c)}</p></div><button data-x>Close</button></div><div class="db"><div class="row" style="margin-bottom:20px"><button class="btn" data-add="${id}">${plan.includes(id)?'Remove from my plan':'Add to my plan'}</button></div>${groups.map(([t,rs])=>`<h3>${h[t]}</h3><ul class="list">${rs.map(r=>line(r)).join('')}</ul>`).join('')}${ls.length?`<h3>Math worksheets to print</h3>${ls.map(l=>`<details><summary>${esc(l.title)} (${l.skills.length} topics)</summary><ul class="list">${l.skills.map((s,i)=>topic(l,s,i)).join('')}</ul></details>`).join('')}`:''}
 ${next.length?`<h3>Where it leads</h3><div class="row">${next.map(i=>`<button class="btn b2" data-c="${i}">${esc(byId[i].title)}</button>`).join('')}</div>`:''}<div class="todo"><b>Still to come for this course</b><p>${c.ready?'':'A complete textbook. '}Our own slide deck, workbook, and video and audio lessons.</p></div></div>`;
 if(!dlg.open)dlg.showModal();dlg.scrollTop=0;if(location.hash!=='#'+id)history.replaceState(null,'','#'+id)}
dlg.addEventListener('close',()=>{cur=null;if(byId[location.hash.slice(1)])history.replaceState(null,'','#browse')});
dlg.addEventListener('click',e=>{if(e.target===dlg||e.target.closest('[data-x]'))dlg.close()});

// set up controls
$('#grades').innerHTML=[['','Everything'],...[5,6,7,8,9,10,11,12].map(n=>[n,'Grade '+n]),['ap','AP'],['clep','CLEP'],...[1,2,3,4].map(n=>[12+n,'College year '+n])].map(([v,t])=>`<button type="button" data-g="${v}" aria-pressed="false">${t}</button>`).join('');
const opts=(o,all)=>`<option value="">${all}</option>`+Object.entries(o).map(([k,v])=>`<option value="${k}">${v}</option>`).join('');
$('#sub').innerHTML=opts(SUBJECTS,'Every subject');$('#int').innerHTML=opts(INTERESTS,'Anything');$('#typ').innerHTML=opts(TYPE,'Every type');
$('#rp').innerHTML=ROADS.map((r,i)=>`<button type="button" data-r="${i}">${r[0]}</button>`).join('');
const sync=()=>{$('#q').value=S.q;for(const k of['sub','int','typ'])$('#'+k).value=S[k]};
const go=()=>{S.n=24;$('#shelf').scrollLeft=0;draw()};
$('#q').addEventListener('input',e=>{S.q=e.target.value.trim();go()});
$('#form').addEventListener('submit',e=>{e.preventDefault();$('#browse').scrollIntoView({behavior:'smooth'})});
for(const k of['sub','int','typ'])$('#'+k).addEventListener('change',e=>{S[k]=e.target.value;go()});
$('#clear').onclick=()=>{Object.assign(S,{q:'',g:'',sub:'',int:'',typ:''});sync();go()};
$('#more').onclick=()=>{S.n+=48;draw()};
$('#addroad').onclick=()=>{plan=[...new Set([...plan,...ROADS[S.road][1].split(' ')])];drawPlan();$('#plan').scrollIntoView({behavior:'smooth'})};
$('#copy').onclick=()=>navigator.clipboard.writeText('My learning plan\n'+plan.map((i,n)=>`${n+1}. ${byId[i].title} (${when(byId[i])})`).join('\n')).then(()=>$('#said').textContent='Copied.',()=>$('#said').textContent='Copying was blocked. Select the list and copy it by hand.');
document.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;const d=b.dataset;
 if(d.c)open(d.c);else if(d.g!==undefined){S.g=d.g;go()}else if(d.t){S.tab=d.t;go()}else if(d.r){S.road=+d.r;drawRoad();store('view',{...store('view'),road:S.road})}
 else if(d.rm){plan=plan.filter(i=>i!==d.rm);drawPlan()}else if(d.add){plan=plan.includes(d.add)?plan.filter(i=>i!==d.add):[...plan,d.add];b.textContent=plan.includes(d.add)?'Remove from my plan':'Add to my plan';drawPlan()}});
addEventListener('hashchange',()=>open(location.hash.slice(1)));

const MINDS=[
['They make things','Ahmed Zewail, born in Egypt and winner of the 1999 chemistry prize, built his own apparatus at home as a boy. One study found Nobel scientists almost three times as likely as other scientists to have an art or craft.','Build, draw or play something for 30 minutes on three days.','Zewail’s biography','https://www.nobelprize.org/prizes/chemistry/1999/zewail/biographical/'],
['They learn beside a mentor','Harriet Zuckerman found that 48 of 92 laureates who did their prize work in the United States by 1972 had worked under older laureates. June Huh, 2022 Fields medalist, found his way into mathematics in Heisuke Hironaka’s class.','With a parent’s help, ask someone skilled one good question. Then show them what you did with the answer.','June Huh’s story','https://www.quantamagazine.org/june-huh-high-school-dropout-wins-the-fields-medal-20220705/'],
['They stay with hard problems','Maryam Mirzakhani, from Iran, was the first woman to win the Fields Medal. She called herself slow, stayed with some problems for more than ten years, and thought by drawing on giant sheets of paper.','Give one hard problem 15 minutes a day for five days. Draw it a new way each time.','Mirzakhani’s story','https://www.quantamagazine.org/maryam-mirzakhani-is-first-woman-fields-medalist-20140812/'],
['They write down what they don’t know','Before a big exam, Richard Feynman opened a fresh notebook and titled it “Notebook Of Things I Don’t Know About”. Then he rebuilt physics, one branch at a time. James Gleick tells the story in his book Genius.','List ten things you can’t explain. Work out one of them.','',''],
['They teach themselves, and each other','Warsaw’s university didn’t admit women, so Marie Curie studied in a secret “Floating University”. Later, working as a governess, she taught herself from textbooks and did mathematics by mail with her father.','Gather two friends. Each of you teaches the thing you know best for ten minutes.','Curie’s early years','https://history.aip.org/exhibits/curie/polgirl1.htm'],
['They look for a long time','Barbara McClintock studied maize for decades before her 1983 Nobel Prize. “I don’t feel I really know the story if I don’t watch the plant all the way along.”','Watch one plant, insect or patch of sky for seven days. Sketch it, and add one new detail each day.','McClintock’s story','https://www.nobelprize.org/stories/women-who-changed-science/barbara-mcclintock/']];
$('#ml').innerHTML=MINDS.map(m=>`<div><h3>${m[0]}</h3><p>${m[1]}</p><p class="do"><b>This week:</b> ${m[2]}</p>${m[4]?`<small><a href="${m[4]}">${m[3]}</a></small>`:''}</div>`).join('');
$('#bars').innerHTML=Object.entries(SUBJECTS).map(([k,v])=>{const a=C.filter(c=>c.sub===k),r=a.filter(c=>c.ready).length;return`<div style="--c:var(--${k})"><b>${v}</b><u><i style="width:${r/a.length*100}%"></i></u><span>${r} of ${a.length}</span></div>`}).join('');

index();sync();draw();drawPlan();drawRoad();
fetch('topics.json').then(r=>r.json()).then(t=>{T=t;index();draw();if(cur)open(cur)}).catch(()=>{topicErr=true;draw()});
if(byId[location.hash.slice(1)])open(location.hash.slice(1));
}
