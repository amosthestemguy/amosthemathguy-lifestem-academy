// Draws the library from catalog.js, openstax.js, topics.json and the files in data/ (built by src/build_portal.mjs).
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
const when=c=>c.stage==='par'?'For parents of children aged 3 to 10':c.stage==='clep'?'Any age, when ready':c.b===16&&c.a<13?`Grade ${c.a} to the end of college`:c.a>12?(c.a===c.b?'College year '+(c.a-12):`College years ${c.a-12}–${c.b-12}`):c.b>12?'Grade 12 to college':c.a===c.b?lvl(c.a):`Grades ${c.a}–${c.b}`;
let SH={shelf:[],years:[]},T=[],IX={},topicErr=false;                                  // worksheet lessons
const S={q:'',g:'',sub:'',int:'',typ:'',tab:'c',n:24,road:0};
const store=(k,v)=>{try{if(v===undefined)return JSON.parse(localStorage.getItem('lib-'+k));localStorage.setItem('lib-'+k,JSON.stringify(v))}catch{return null}};
Object.assign(S,store('view')||{},{n:24});if(!ROADS[S.road])S.road=0;
let plan=(store('plan')||[]).filter(i=>byId[i]);

const norm=s=>s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/pre-?calc/g,'precalc').replace(/pre-?algebra/g,'prealgebra').replace(/maths\b/g,'math');
const words=(q=S.q)=>norm(q).split(/[^a-z0-9]+/).filter(Boolean);
const stem=w=>w.length>4?w.replace(/(ies|es|s|y)$/,''):w;
const hit=(txt,ws)=>{const t=' '+txt.replace(/[^a-z0-9]+/g,' ');return ws.every(w=>t.includes(' '+stem(w)))};  // matches the start of words
const topicText=c=>c.lessons.map(n=>{const l=T.find(t=>t.n===n);return l?l.title+' '+l.skills.join(' '):''}).join(' ');
function index(){for(const c of C){c.head=norm(c.title);c.txt=norm([c.title,c.desc,STAGES[c.stage],SUBJECTS[c.sub],c.ints.map(i=>INTERESTS[i]).join(' '),c.res.map(r=>r.title+' '+r.from).join(' '),EXTRA[c.id]||'',IX[c.id]||'',SH.shelf.filter(b=>b.c.includes(c.id)).map(b=>b.t+' '+b.a).join(' '),topicText(c)].join(' '))}}
const inG=c=>!S.g||(STAGES[S.g]?c.stage===S.g:c.stage!=='clep'&&c.stage!=='par'&&c.a<=+S.g&&c.b>=+S.g);
const facets=c=>inG(c)&&(!S.sub||c.sub===S.sub)&&(!S.int||c.ints.includes(S.int));
function found(){const ws=words();return C.filter(c=>facets(c)&&(!S.typ||c.types.has(S.typ))&&hit(c.txt,ws)).map((c,i)=>[ws.length&&hit(c.head,ws)?0:1,i,c]).sort((x,y)=>x[0]-y[0]||x[1]-y[1]).map(x=>x[2])}

const hash=s=>[...s].reduce((h,c)=>(h*31+c.charCodeAt(0))%997,7);
let UN={};                                                // number of study topics in each mapped course
const plural=(n,a,b=a+'s')=>n+' '+(n===1?a:b);
function has(c){const u=UN[c.id];if(u&&c.stage!=='ms'&&c.stage!=='hs')return plural(u,c.stage==='par'?'lesson':'topic')+' to study';const n=t=>c.res.filter(r=>r.type===t).length,o=[];const b=n('book')+n('ours');if(b)o.push(plural(b,'book'));if(n('course'))o.push(plural(n('course'),'full course'));if(c.lessons.length)o.push(plural(c.lessons.length,'worksheet set'));if(!o.length)o.push(plural(c.res.length,'resource'));return o.join(' · ')}
const card=c=>`<button class="card" style="--c:var(--${c.sub})" data-c="${c.id}"><b class="s">${SUBJECTS[c.sub]}</b><h3>${esc(c.title)}</h3><p>${esc(c.desc)}</p><small>${when(c)}<br>${has(c)}</small></button>`;
const links=r=>r.type==='ours'?`<a href="${esc(r.url)}">See on Amazon</a>`:r.type==='exam'?`<a href="${esc(r.url)}">Open</a>`:`${r.pdf?`<a href="${esc(r.pdf)}">Free PDF</a>`:''}<a href="${esc(r.url)}">${r.pdf?'Read online':r.type==='video'?'Watch free':'Open free'}</a>`;
const line=(r,x='')=>`<li><div class="cv">${r.img?`<img src="${r.img}" alt="" loading="lazy">`:''}<div><b>${esc(r.title)}</b><small>${esc(r.from)}${x}</small></div></div><div class="g">${links(r)}</div></li>`;
const topic=(l,s,i)=>{const f=k=>`${SHEETS}L${pad(l.n)}/L${pad(l.n)}-S${pad(i+1)}-${k}.pdf`;return`<li><div><b>${esc(s)}</b><small>${esc(l.title)}</small></div><div class="g"><a href="${f('notes')}">Learn it</a><a href="${f('examples')}">Examples</a><a href="${f('practice')}">Practice</a></div></li>`};

function draw(){
 store('view',{q:S.q,g:S.g,sub:S.sub,int:S.int,typ:S.typ,tab:S.tab,road:S.road});
 const list=found();
 $('#shelf').innerHTML=list.map(c=>{const h=hash(c.id);return`<button class="sp" data-c="${c.id}" title="${esc(c.title)}" style="--c:var(--${c.sub});width:${46+h%4*5}px;height:${76+h%7*4}%"><span>${esc(c.title.replace(/^(AP|CLEP) /,''))}</span><i>${c.stage==='ap'?'AP':c.stage==='clep'?'CLEP':c.stage==='test'?'TEST':c.stage==='par'?'K–4':c.a>12?'Yr '+(c.a-12):c.a}</i></button>`}).join('')||'<p class="none">Nothing on this shelf yet. Try a shorter word, or clear the filters.</p>';
 document.querySelectorAll('#grades button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.g===S.g));
 document.querySelectorAll('.tabs [data-t]').forEach(b=>b.setAttribute('aria-selected',b.dataset.t===S.tab));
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

function drawPlan(){store('plan',plan);$('#pl').innerHTML=plan.map(i=>`<li><div><b>${esc(byId[i].title)}</b><small>${when(byId[i])}${prog(i)?' · '+prog(i):''}</small></div><div class="row"><button class="btn b2" data-c="${i}">Open</button><button class="btn b2" data-rm="${i}" aria-label="Remove ${esc(byId[i].title)}">Remove</button></div></li>`).join('')||'<li>Nothing saved yet. Open any course and choose “Add to my plan”.</li>';$('#copy').hidden=!plan.length}
function drawRoad(){document.querySelectorAll('#rp button').forEach((b,i)=>b.setAttribute('aria-pressed',i===S.road));$('#road').innerHTML=ROADS[S.road][1].split(' ').map(i=>`<li><button data-c="${i}">${esc(byId[i].title)}<small>${when(byId[i])}</small></button></li>`).join('');$('#road').scrollLeft=0}

// ---------- the course page ----------
// course/x, toc/x and bank/x live inside bundles (same rule as pack() in src/build_portal.mjs)
const bundle=u=>{const [d,n]=u.replace('.json','').split('/');return d==='toc'?['toc',n]:d==='bank'?['bank-'+Math.floor(+n.slice(1)/10),n]:[byId[n].stage==='ap'?'courses-ap':byId[n].stage==='clep'||byId[n].stage==='test'?'courses-exam':'courses',n]};
const memo={},get=u=>u.includes('/')?get(bundle(u)[0]+'.json').then(b=>{const v=b[bundle(u)[1]];if(!v)throw 0;return v}):memo[u]??=fetch('data/'+u).then(r=>{if(!r.ok)throw 0;return r.json()}).catch(e=>{delete memo[u];throw e});
let done=store('done')||{};                               // {course:{n:number of topics,k:{topic:1}}}
const prog=i=>{const d=done[i];return d&&Object.keys(d.k).length?`${Object.keys(d.k).length} of ${d.n} topics done`:''};
const a=(t,u,x='')=>`<a href="${esc(u)}"${x}>${t}</a>`;
const li=(t,f,u,g)=>`<li><div><b>${esc(t)}</b>${f?`<small>${f}</small>`:''}</div><div class="g">${g||a('Open',u)}</div></li>`;
const ERA={anc:'Ancient',med:'Medieval',ren:'Renaissance',enl:'Enlightenment',mod:'Modern'};
const ERAH={anc:'Ancient world, to about AD 400',med:'Middle Ages, about 400 to 1450',ren:'Renaissance and Reformation, about 1450 to 1650',enl:'Enlightenment, about 1650 to 1800',mod:'Modern world, 1800 to today'};
const gbLine=b=>`<li><div><b>${esc(b.t)}</b><small>${esc(b.a)}, ${esc(b.d)}</small></div><div class="g">${b.g?a('Read online','https://www.gutenberg.org/ebooks/'+b.g):''}${b.p?a('PDF',b.p):''}</div></li>`;
const clLine=c=>`<li class="cl"><div><b>${esc(c.t)}</b><small>${esc(c.a)}, ${esc(c.d)}</small><p>${esc(c.who)} <b>We still use:</b> ${esc(c.what)}.</p></div><div class="g">${c.g?a('Read online',c.g):''}${c.p?a('PDF',c.p):''}${a('Their life',c.bio)}</div></li>`;
const qs=b=>encodeURIComponent(b.t.replace(/ \(.*/,'')+' '+b.a.split(/ and |,/)[0]);
const shLine=b=>`<li class="cl"><div><b>${esc(b.t)}</b><small>${esc(b.a)}. Grades ${esc(b.g)}</small><p>${esc(b.w)} <b>Try this:</b> ${esc(b.d)}</p>${b.i?`<small>ISBN ${b.i}</small>`:''}</div><div class="g">${b.u?a('Read free',b.u):''}${a('Order','https://www.amazon.com/s?i=stripbooks&k='+qs(b))}${a('Find in a library','https://search.worldcat.org/search?q='+qs(b))}</div></li>`.replace('Grades Parents','For parents');
let cur=null,view='course';const dlg=$('#dlg');
const w=x=>!x?'':/^Not/.test(x)?'Not on the AP exam':/section/.test(x)?x.replace(' of section','% of its section'):/^Under/.test(x)?'Under 5% of the exam':x+'% of the exam';
const head=(c,sub)=>{dlg.style.setProperty('--c',`var(--${c.sub})`);return`<div class="dh"><div><h2 id="dt" style="margin:0">${esc(c.title)}</h2><p>${sub||esc(c.desc)}</p>${sub?'':`<p>${SUBJECTS[c.sub]} · ${when(c)}</p>`}</div><button data-x>Close</button></div>`};
function sheets(k){return k.map(([l,p,q])=>{const L=T.find(t=>t.n===l);return L?L.skills.map((s,i)=>i+1>=p&&i+1<=q?topic(L,s,i):'').join(''):''}).join('')}
function unit(u,i,id,B){const ok=done[id]?.k[u.t],n=(u.k||[]).reduce((s,[,p,q])=>s+q-p+1,0);
 return`<li class="u"><label title="Mark this topic as learned"><input type="checkbox" data-done="${i}" ${ok?'checked':''} aria-label="I can do this: ${esc(u.t)}"></label><details data-u="${i}"><summary><span>${esc(u.t)}</span>${u.w?`<small>${w(u.w)}</small>`:''}</summary><div class="ub">
 ${u.s?`<b>What to know</b><ul class="know">${u.s.map(s=>`<li>${esc(s)}</li>`).join('')}</ul>`:''}${u.d?`<p class="do"><b>Do this:</b> ${esc(u.d)}</p>`:''}
 ${u.p?`<div class="ps">${u.p.map(([x,y])=>`<div><b>${esc(x)}</b><p>${esc(y)}</p></div>`).join('')}</div>`:''}
 ${u.l?`<b>Study it</b><ul class="list">${u.l.map(x=>li(x.t,esc(x.f)+(x.s?.length?'<br>'+esc(x.s.join(' · ')):''),x.u,x.h)).join('')}</ul>`:''}
 ${u.c&&B?`<b>Read the original</b><ul class="list">${u.c.map(k=>B.cl.find(c=>c.k===k)).map(clLine).join('')}</ul>`:''}
 ${u.g&&B?u.g.map(g=>{const L=B.gb.filter(b=>b.e===g);return`<details><summary>Great Books: ${ERAH[g]} (${L.length})</summary><ul class="list">${L.map(gbLine).join('')}</ul></details>`}).join(''):''}
 ${n?`<details><summary>Our worksheets for this topic (${n})</summary><ul class="list">${sheets(u.k)}</ul></details>`:''}</div></details></li>`}
// What to study: the exam map or our own units; otherwise worksheet lessons and textbook chapters
async function studyList(c){
 if(UN[c.id])return get('course/'+c.id+'.json');
 const topics=c.lessons.map(n=>T.find(t=>t.n===n)).filter(Boolean).map(l=>({t:l.title,k:[[l.n,1,l.skills.length]]}));
 for(const k of c.keys.filter(k=>k.startsWith('os:'))){const b=k.slice(3);let ch;try{ch=await get('toc/'+b+'.json')}catch{continue}
  for(const [t,p,S] of ch)topics.push({t,b:OPENSTAX[b][0],l:[{t:'Start this chapter',f:OPENSTAX[b][0],u:`https://openstax.org/books/${b}/pages/${p}`},...S.map(([s,q])=>({t:s,f:'',u:`https://openstax.org/books/${b}/pages/${q}`}))]})}
 return{topics}}
let X=null;                                               // the open course's study map
function bar(id){const d=done[id],n=d?Object.keys(d.k).length:0;return X?.topics.length?`<div class="pg"><u><i style="width:${n/X.topics.length*100}%"></i></u><b>${n} of ${X.topics.length} topics done</b></div>`:''}
async function open(id){const c=byId[id];if(!c)return;cur=id;view='course';X=null;
 if(!dlg.open){dlg.innerHTML=head(c)+'<div class="db"><p>Opening the course…</p></div>';dlg.showModal()}
 if(location.hash!=='#'+id)history.replaceState(null,'','#'+id);
 let B=null,fail='';try{[X,B]=await Promise.all([studyList(c),get('books.json')])}catch{fail='<p>The study list didn’t load. Close this course and open it again.</p>';X=null}
 if(cur!==id||view!=='course')return;
 const groups=['book','course','ours','video','read','practice','lab','exam'].map(t=>[t,c.res.filter(r=>r.type===t)]).filter(g=>g[1].length);
 const next=[...new Set(ROADS.map(r=>r[1].split(' ')).filter(r=>r.includes(id)).map(r=>r[r.indexOf(id)+1]).filter(Boolean))].slice(0,5);
 const h={book:'Free textbooks',course:'Full free courses',ours:'Books by Amos Tarfa',video:'Videos',read:'Original works and reading',practice:'More practice',lab:'Simulations, tools and collections',exam:'About the exam'};
 const ord=SH.shelf.filter(b=>b.c.includes(id)),cls=B?B.cl.filter(x=>x.cs.includes(id)):[],bk=bankFor(c);
 let last='';const list=X?X.topics.map((u,i)=>(u.b&&u.b!==last?`<li class="bk">${esc(last=u.b)}</li>`:'')+unit(u,i,id,B)).join(''):'';
 const full=FULL[id],q=store('quiz');
 dlg.innerHTML=`${head(c)}<div class="db"><div class="row"><button class="btn" data-add="${id}">${plan.includes(id)?'Remove from my plan':'Add to my plan'}</button>${X?.topics.length?'<button class="btn b2" data-share>Copy my progress for my mentor</button>':''}<span id="sh" role="status"></span></div><div id="pb">${bar(id)}</div>${fail}
 ${X?.fmt?`<h3>${c.stage==='ap'&&/^No written/.test(X.fmt)?'How it’s scored':'The exam'}</h3><p>${esc(X.fmt)}${X.date?` The 2027 date is ${esc(X.date.replace(', 2027',''))}.`:''} ${a(X.src[0],X.src[1])}</p>`:''}
 ${list?`<h3>What to study</h3><p>${c.stage==='par'?'Open the age your child is now. Tick a lesson when you’ve put it into practice.':'Open a topic, study it, then tick the box when you could teach it to someone.'}</p><ul class="units">${list}</ul>`:''}
 ${full||bk.length||X?.o?`<h3>Practice</h3>`:''}
 ${full?`<div class="todo pr"><b>Full practice exam: ${full[0]}</b><p>${full[1]}</p><div class="row"><button class="btn" data-exam="1">Start the timed exam</button><button class="btn b2" data-exam="0">Practice without a clock</button>${q?.id===id&&q.kind==='exam'&&!q.over?'<button class="btn b2" data-resume>Continue where I stopped</button>':''}</div></div>`:''}
 ${bk.length?`<div class="todo pr"><b>Mixed math practice</b><p>A new set every time, drawn from our worksheets for this course.${c.sub!=='math'&&c.stage!=='test'?' These cover the math in it.':''}</p><div class="row"><button class="btn" data-drill="10">10 questions</button><button class="btn b2" data-drill="25">25 questions</button></div></div>`:''}
 ${X?.o?`<ul class="list">${X.o.map(o=>li(o[0],'',o[1],a('Open',o[1])+(o[2]?a('Answers',o[2]):''))).join('')}</ul>`:''}
 ${groups.filter(([t])=>!(t==='exam'&&X?.src)).map(([t,rs])=>`<h3>${h[t]}</h3><ul class="list">${rs.map(r=>line(r)).join('')}</ul>`).join('')}
 ${ord.length?`<h3>Books to order and keep</h3><ul class="list">${ord.map(shLine).join('')}</ul>`:''}
 ${cls.length?`<h3>Where these ideas came from</h3><p>Read the people who worked it out first, and the lives behind their work.</p><ul class="list">${cls.map(clLine).join('')}</ul>`:''}
 ${next.length?`<h3>Where it leads</h3><div class="row">${next.map(i=>`<button class="btn b2" data-c="${i}">${esc(byId[i].title)}</button>`).join('')}</div>`:''}<div class="todo"><b>Still to come for this course</b><p>${c.ready||UN[id]?'':'A complete textbook. '}Our own slide deck, workbook, and video and audio lessons.</p></div></div>`;
 dlg.scrollTop=0}
// ---------- practice ----------
// [lesson, topic number, exam topic] for every worksheet topic that belongs to a course
function bankFor(c){const o=[];if(X&&UN[c.id])X.topics.forEach(u=>(u.k||[]).forEach(([l,p,q])=>{for(let i=p;i<=q;i++)o.push([l,i,u.t])}));
 if(!o.length)c.lessons.forEach(n=>{const L=T.find(t=>t.n===n);L&&L.skills.forEach((s,i)=>o.push([n,i+1,L.title]))});return o}
const shuffle=v=>{for(let i=v.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[v[i],v[j]]=[v[j],v[i]]}return v};
let Q=null,clock=0;const keepQ=()=>store('quiz',Q);
// Exams with a Module 1 that decides an easier (e) or harder (h) Module 2. Q.m is the module, Q.p the second one, Q.mid the pause between.
const FULL={'college-algebra':['60 questions, 90 minutes','Our own questions, in the same proportions as the real exam. You get a score for each topic and what to study next.'],sat:['44 math questions, 70 minutes','Built like the digital SAT: two modules of 22 questions, 35 minutes each. How you do in the first decides whether the second is easier or harder. These are our own questions. You get a result for each topic and what to study next.']};
const has1=x=>x!==-1&&x!=='';
const num=t=>{const s=String(t).replace(/[−–]/g,'-').replace(/[\s,$%]/g,''),m=s.match(/^(-?)(\d*\.?\d*)(?:\/(\d*\.?\d+))?$/);if(!m||!/\d/.test(m[2]))return NaN;const v=+m[2]/(m[3]?+m[3]:1);return isFinite(v)?(m[1]?-v:v):NaN};
// Typed answers: the exact value, or a long decimal cut off or rounded with at least 4 characters, as on the real test
const gridOk=(q,t)=>{const v=num(t),w=num(q.n);if(isNaN(v))return false;if(Math.abs(v-w)<1e-9)return true;const s=String(t).replace(/\s/g,''),d=(s.split('.')[1]||'').length;return !s.includes('/')&&d>=3&&Math.abs(w*1e4-Math.round(w*1e4))>1e-6&&(Math.abs(v-w)<=.5*10**-d+1e-12||Math.abs(v-Math.trunc(w*10**d)/10**d)<1e-9)};
const good=(q,x)=>has1(x)&&(q.n!==undefined?gridOk(q,x):x===q.a);
const load=async()=>{if(Q.kind!=='exam')return Q;const E=await get('exam-'+Q.id+'.json');return E.mods?{...E,qs:[...E.mods.a,...(Q.p?E.mods[Q.p]:[])]}:E};
const endMod=E=>{if(E.mods&&!Q.m){Q.p=E.mods.a.filter((q,i)=>good(q,Q.ans[i])).length>=E.route?'h':'e';Q.mid=1}else Q.over=1;Q.sure=0;keepQ();quiz()};
const FORM=`<details class="nums"><summary>Formulas and calculator</summary><ul><li>Circle: area πr², circumference 2πr. A full circle is 360° or 2π radians.</li><li>Rectangle: area ℓw. Triangle: area ½bh. Angles of a triangle add to 180°.</li><li>Right triangle: a² + b² = c². Sides of a 30°-60°-90° triangle: x, x√3, 2x. Sides of a 45°-45°-90° triangle: s, s, s√2.</li><li>Volume: box ℓwh, cylinder πr²h, sphere (4/3)πr³, cone (1/3)πr²h, pyramid (1/3)ℓwh.</li></ul><p><a href="https://www.desmos.com/calculator" target="_blank" rel="noopener">Open the Desmos calculator</a> in a new tab. The real test has Desmos and a formula sheet built in.</p></details>`;
async function startExam(id,timed){try{const E=await get('exam-'+id+'.json');Q={kind:'exam',id,timed,i:0,ans:Array(E.mods?44:E.qs.length).fill(-1),m:0,end:timed?Date.now()+E.minutes*6e4:0};keepQ();quiz()}catch{$('#sh').textContent='The exam didn’t load. Try again.'}}
async function startDrill(n){const c=byId[cur],pool=shuffle(bankFor(c)),by=new Map;for(const s of pool){by.has(s[2])||by.set(s[2],[]);by.get(s[2]).push(s)}
 const G=shuffle([...by.values()]),qs=[];try{await Promise.all([...new Set(pool.map(s=>s[0]))].map(l=>get('bank/L'+pad(l)+'.json')))
  for(let r=0;qs.length<n&&r<400;r++){const g=G[r%G.length],s=g[Math.floor(r/G.length)%g.length],b=(await get('bank/L'+pad(s[0])+'.json'))[s[1]-1];if(!b?.length)continue;const x=b[Math.floor(Math.random()*b.length)];if(!qs.some(q=>q.q===x[0]))qs.push({q:x[0],w:x[1],s:[s[0],s[1]],t:s[2]})}}catch{$('#sh').textContent='The questions didn’t load. Try again.';return}
 Q={kind:'drill',id:cur,qs,i:0,ans:Array(qs.length).fill(-1)};keepQ();quiz()}
const skill=([l,i])=>{const L=T.find(t=>t.n===l);return L?topic(L,L.skills[i-1],i-1):''};
async function quiz(){view='quiz';const E=await load(),c=byId[Q.id];clearInterval(clock);if(view!=='quiz'||!dlg.open)return;
 if(Q.over)return result(E);
 if(Q.mid){dlg.innerHTML=`${head(c,'Practice exam')}<div class="db qz"><h3 class="sc">Module 1 is done</h3><p>Module 2 has 22 questions${Q.timed?' and its own 35 minutes':''}. You can’t go back to Module 1. Take a breath, then begin.</p><div class="row"><button class="btn" data-mod>Start Module 2</button><button class="btn b2" data-back>Back to the course</button></div></div>`;dlg.scrollTop=0;return}
 if(Q.timed&&Date.now()>=Q.end)return endMod(E);
 const lo=E.mods?Q.m*22:0,hi=E.mods?lo+22:E.qs.length,q=E.qs[Q.i],n=hi-lo,m=Q.ans[Q.i],show=Q.kind==='drill'?Q.see===Q.i||m>=0:!Q.timed&&has1(m);
 dlg.innerHTML=`${head(c,Q.kind==='exam'?'Practice exam':'Mixed math practice')}<div class="db qz"><div class="row" style="justify-content:space-between"><button class="btn b2" data-back>Back to the course</button>${Q.timed?'<b id="tm" role="timer"></b>':''}</div>
 <p class="qn">${E.mods?`Module ${Q.m+1} · `:''}Question ${Q.i-lo+1} of ${n}</p><p class="qq">${q.q}</p>${q.f||''}
 ${q.n!==undefined?`<form class="gr" data-gr><label for="gi">Type your answer</label><div class="row"><input id="gi" autocomplete="off" inputmode="text" maxlength="8" value="${has1(m)?esc(m):''}" ${show?'disabled':''} aria-describedby="gh">${show?'':`<button class="btn b2">${Q.timed?'Save':'Check'}</button>`}</div><small id="gh" role="status">A whole number, decimal or fraction, such as 12, −2.5 or 3/4.</small></form>${show?`<div class="why"><b>${good(q,m)?'Correct.':`The answer is ${q.a}.`}</b> ${q.w}</div>`:''}`:Q.kind==='exam'?`<fieldset><legend class="vh">Choose one answer</legend>${q.c.map((x,i)=>`<label class="op ${show?(i===q.a?'yes':i===m?'no':''):''}"><input type="radio" name="op" value="${i}" ${i===m?'checked':''} ${show?'disabled':''}><b>${'ABCDE'[i]}</b><span>${x}</span></label>`).join('')}</fieldset>${show?`<div class="why"><b>${m===q.a?'Correct.':`The answer is ${'ABCDE'[q.a]}.`}</b> ${q.w}</div>`:''}`
 :show?`<div class="why"><b>Answer:</b> ${q.w}</div>${m<0?`<p>Did your answer match?</p><div class="row"><button class="btn" data-mark="1">I got it</button><button class="btn b2" data-mark="0">Not yet</button></div>`:''}`:'<p>Work it out on paper first.</p><button class="btn" data-see>Show the answer</button>'}
 <div class="row nv">${Q.i>lo?'<button class="btn b2" data-go="-1">Previous</button>':''}${Q.i<hi-1?`<button class="btn ${Q.kind==='drill'&&m<0?'b2':''}" data-go="1">Next</button>`:''}<button class="btn b2" data-fin>${E.mods&&!Q.m?'Finish Module 1':'Finish and see my score'}</button></div>${E.mods?FORM:''}
 ${Q.kind==='exam'?`<details class="nums"><summary>All questions: <span id="na">${Q.ans.slice(lo,hi).filter(has1).length}</span> answered</summary><div class="row">${E.qs.slice(lo,hi).map((_,j)=>`<button data-num="${j+lo}" ${j+lo===Q.i?'aria-current="true"':''} class="${has1(Q.ans[j+lo])?'on':''}">${j+1}</button>`).join('')}</div></details>`:''}<span id="sh" role="status"></span></div>`;
 dlg.scrollTop=0;
 if(Q.timed){const tick=()=>{const s=Math.max(0,Math.round((Q.end-Date.now())/1000)),e=$('#tm');if(!e||view!=='quiz')return clearInterval(clock);e.textContent=`${Math.floor(s/60)}:${pad(s%60)} left`;if(!s){clearInterval(clock);endMod(E)}};tick();clock=setInterval(tick,1000)}}
function result(E){const ex=Q.kind==='exam',right=(q,i)=>ex?good(q,Q.ans[i]):Q.ans[i]===1,name=q=>ex?E.topics[q.t]:q.t,tot=new Map;
 const qs=E.qs.map((q,i)=>[q,i]).filter(([,i])=>ex||Q.ans[i]>=0);for(const [q,i] of qs){const k=name(q),t=tot.get(k)||[0,0];t[1]++;if(right(q,i))t[0]++;tot.set(k,t)}
 const g=qs.filter(([q,i])=>right(q,i)).length,miss=qs.filter(([q,i])=>!right(q,i)),need=[...new Map(miss.map(([q])=>[q.s.join('.'),q.s])).values()];
 dlg.innerHTML=`${head(byId[Q.id],'Your result')}<div class="db qz"><h3 class="sc">${g} of ${qs.length} correct</h3>
 <p>${E.mods?`This counts right answers. It is not an SAT score. You took the ${Q.p==='h'?'harder':'easier'} Module 2${Q.p==='h'?'':'. Get at least '+E.route+' right in Module 1 to open the harder one'}. For an estimated score, take a free official test in <a href="https://bluebook.collegeboard.org/">Bluebook</a>. `:ex?'This is a practice score, not a prediction of your CLEP score. ':''}${miss.length?'Start with the weakest topic below, study its sheets, then try again.':qs.length?'Every one correct. Teach one of these to someone, then move on.':'You didn’t mark any questions yet.'}</p>
 ${[...tot].sort((x,y)=>x[1][0]/x[1][1]-y[1][0]/y[1][1]).map(([k,[r,n]])=>`<div class="pg"><span>${esc(k)}</span><u><i style="width:${r/n*100}%"></i></u><b>${r} of ${n}</b></div>`).join('')}
 <div class="row" style="margin:18px 0"><button class="btn" data-again>Try ${ex?'the exam':'a new set'} again</button><button class="btn b2" data-back>Back to the course</button><button class="btn b2" data-share>Copy my result for my mentor</button><span id="sh" role="status"></span></div>
 ${need.length?`<h3>Study these next</h3><ul class="list">${need.slice(0,12).map(skill).join('')}</ul>`:''}
 ${miss.length?`<h3>Look again at these</h3>${miss.map(([q,i])=>`<details><summary><span>${E.mods?`${i<22?1:2}.${i%22+1}`:i+1+'.'} ${q.q}</span></summary>${q.f||''}<p>${ex?`${!has1(Q.ans[i])?'You left this blank. ':q.c?'You chose '+q.c[Q.ans[i]]+'. ':'You typed '+esc(Q.ans[i])+'. '}<b>Answer: ${q.c?q.c[q.a]:q.a}.</b> `:'<b>Answer:</b> '}${q.w}</p></details>`).join('')}`:''}</div>`;
 dlg.scrollTop=0;Q.txt=`${byId[Q.id].title}: ${ex?'practice exam':'practice'}, ${g} of ${qs.length} correct${E.mods?` (${Q.p==='h'?'harder':'easier'} Module 2)`:''}\n`+[...tot].map(([k,[r,n]])=>`${k}: ${r} of ${n}`).join('\n')}
dlg.addEventListener('change',e=>{const t=e.target;
 if(t.dataset.done!==undefined){const u=X.topics[t.dataset.done].t,d=done[cur]||={n:0,k:{}};d.n=X.topics.length;t.checked?d.k[u]=1:delete d.k[u];store('done',done);$('#pb').innerHTML=bar(cur);drawPlan()}
 if(t.name==='op'){Q.ans[Q.i]=+t.value;keepQ();if(!Q.timed)quiz()}});
const saveG=()=>{const v=$('#gi').value.trim();Q.ans[Q.i]=v===''?-1:v;Q.sure=0;keepQ()};
dlg.addEventListener('input',e=>{if(e.target.id==='gi'&&Q.timed)saveG()});
dlg.addEventListener('submit',e=>{if(!e.target.matches('[data-gr]'))return;e.preventDefault();if(isNaN(num($('#gi').value)))return $('#gh').textContent='Type one number, such as 12, −2.5 or 3/4.';saveG();Q.timed?$('#gh').textContent='Saved. You can still change it.':quiz()});
dlg.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;const d=b.dataset;
 if('exam'in d)startExam(cur,+d.exam);else if(d.drill)startDrill(+d.drill);else if('resume'in d){Q=store('quiz');quiz()}
 else if('back'in d){const id=Q.id;clearInterval(clock);open(id)}
 else if('see'in d){Q.see=Q.i;keepQ();quiz()}else if(d.mark){Q.ans[Q.i]=+d.mark;if(Q.i<Q.qs.length-1)Q.i++;else Q.over=1;keepQ();quiz()}
 else if(d.go){Q.i+=+d.go;keepQ();quiz()}else if(d.num){Q.i=+d.num;keepQ();quiz()}
 else if('mod'in d){Q.mid=0;Q.m=1;Q.i=22;if(Q.timed)Q.end=Date.now()+35*6e4;keepQ();quiz()}
 else if('fin'in d)load().then(E=>{const left=Q.kind!=='exam'?0:(E.mods?Q.ans.slice(Q.m*22,Q.m*22+22):Q.ans).filter(x=>!has1(x)).length;if(left&&!Q.sure){Q.sure=1;$('#sh').textContent=` ${left} still blank. Press Finish again to end now.`}else endMod(E)})
 else if('again'in d){const k=Q;cur=k.id;k.kind==='exam'?startExam(k.id,k.timed):startDrill(k.qs.length)}
 else if('share'in d){const c=byId[cur],txt=view==='quiz'?Q.txt:`${c.title}: ${prog(cur)||'just started'}\n`+X.topics.map(u=>(done[cur]?.k[u.t]?'[x] ':'[ ] ')+u.t).join('\n');
  navigator.clipboard.writeText(txt).then(()=>$('#sh').textContent='Copied. Paste it in a message to your mentor.',()=>$('#sh').textContent='Copying was blocked in this browser.')}});
dlg.addEventListener('close',()=>{cur=null;view='';clearInterval(clock);if(byId[location.hash.slice(1)])history.replaceState(null,'','#browse')});
dlg.addEventListener('click',e=>{if(e.target===dlg||e.target.closest('[data-x]'))dlg.close()});

// set up controls
$('#grades').innerHTML=[['','Everything'],['par','Parents: preschool to Grade 4'],...[5,6,7,8,9,10,11,12].map(n=>[n,'Grade '+n]),['test','SAT and ACT'],['ap','AP'],['clep','CLEP'],...[1,2,3,4].map(n=>[12+n,'College year '+n])].map(([v,t])=>`<button type="button" data-g="${v}" aria-pressed="false">${t}</button>`).join('');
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
$('#copy').onclick=()=>navigator.clipboard.writeText('My learning plan\n'+plan.map((i,n)=>`${n+1}. ${byId[i].title} (${when(byId[i])})${prog(i)?': '+prog(i):''}`).join('\n')).then(()=>$('#said').textContent='Copied.',()=>$('#said').textContent='Copying was blocked. Select the list and copy it by hand.');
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
const drawBars=()=>{$('#bars').innerHTML=Object.entries(SUBJECTS).map(([k,v])=>{const a=C.filter(c=>c.sub===k),r=a.filter(c=>c.ready||c.id in UN).length;return`<div style="--c:var(--${k})"><b>${v}</b><u><i style="width:${r/a.length*100}%"></i></u><span>${r} of ${a.length}</span></div>`}).join('');};

// ---------- Great Books and classics ----------
let BK=null,bt=store('bt')||'gb',be='anc';
function drawBooks(){document.querySelectorAll('#bt button').forEach(b=>b.setAttribute('aria-selected',b.dataset.b===bt));$('#be').hidden=bt!=='gb';if(!BK)return;
 document.querySelectorAll('#be button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.e===be));
 const q=words($('#bq').value),f=t=>hit(norm(t),q),one=q.length>0;
 const L=bt==='gb'?BK.gb.filter(b=>(one||b.e===be)&&f(b.a+' '+b.t+' '+ERAH[b.e])).map(gbLine):bt==='hc'?BK.hc.filter(b=>f(b[1])).map(b=>li('Volume '+b[0]+': '+b[1],'',b[2],a(b[2].endsWith('.pdf')?'PDF':'Open',b[2]))):BK.cl.filter(c=>c.f===bt&&f(c.a+' '+c.t+' '+c.what+' '+c.who)).map(clLine);
 $('#bn').textContent={gb:'From Mortimer Adler’s reading list in How to Read a Book, for every author we found free in English, plus a few we added, such as Bunyan, Equiano, Douglass and Chesterton.',hc:'Charles W. Eliot of Harvard chose these 51 volumes for anyone willing to read 15 minutes a day.',m:'The books that made mathematics, from Euclid to Ramanujan, and who wrote them.',s:'The books that made science, from Hippocrates to Bohr, and who wrote them.'}[bt];
 $('#bl').innerHTML=L.join('')||'<li>Nothing here matches. Try a shorter word or another tab.</li>'}
$('#be').innerHTML=Object.entries(ERA).map(([k,v])=>`<button type="button" data-e="${k}">${v}</button>`).join('');
$('#bt').addEventListener('click',e=>{const b=e.target.closest('button');if(b){bt=b.dataset.b;store('bt',bt);drawBooks()}});$('#be').addEventListener('click',e=>{const b=e.target.closest('button');if(b){be=b.dataset.e;$('#bq').value='';drawBooks()}});
$('#bq').addEventListener('input',drawBooks);drawBooks();get('books.json').then(b=>{BK=b;drawBooks()}).catch(()=>$('#bl').innerHTML='<li>The book list didn’t load. Refresh the page.</li>');

// ---------- books to order, and the grade 5-12 program ----------
const SG={'':'All',math:'Mathematics',sci:'Science',bio:'Lives and stories',faith:'Faith and character',econ:'Economics',amos:'By Amos Tarfa'};let sg='',yr=store('yr')||5;
$('#sg').innerHTML=Object.entries(SG).map(([k,v])=>`<button type="button" data-sg="${k}">${v}</button>`).join('');
function drawShelf(){document.querySelectorAll('#sg button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.sg===sg));const q=words($('#sq').value);
 const mine=sg===''&&!q.length?[]:Object.keys(RES).filter(k=>RES[k][0]==='ours'&&hit(norm(RES[k][1]+' '+RES[k][2]),q)).map(k=>line(item(k)));
 const L=sg==='amos'?mine:[...SH.shelf.filter(b=>(!sg||b.f===sg)&&hit(norm([b.t,b.a,b.w,b.g].join(' ')),q)).map(shLine),...(sg?[]:mine)];
 $('#sl').innerHTML=L.join('')||'<li>No book here matches. Try a shorter word or another group.</li>'}
$('#sg').addEventListener('click',e=>{const b=e.target.closest('button');if(b){sg=b.dataset.sg;drawShelf()}});$('#sq').addEventListener('input',drawShelf);
function drawYear(){const Y=SH.years.find(y=>y.g===+yr);if(!Y)return;$('#yc').innerHTML=SH.years.map(y=>`<button type="button" data-y="${y.g}" aria-pressed="${y===Y}">Grade ${y.g}</button>`).join('');
 $('#yo').innerHTML=`<p class="lead">${esc(Y.w)}</p><h3>Courses</h3><ul class="list">${Y.c.map(i=>`<li><div><b>${esc(byId[i].title)}</b><small>${esc(byId[i].desc)}${prog(i)?'<br>'+prog(i):''}</small></div><div class="g"><button class="btn b2" type="button" data-c="${i}">Open</button></div></li>`).join('')}</ul><h3>Books to read, one a term</h3><ul class="list">${Y.b.map(k=>shLine(SH.shelf.find(b=>b.k===k))).join('')}</ul><button class="btn" type="button" id="ya">Add Grade ${Y.g} to my plan</button> <span id="ys" role="status"></span>`}
$('#yc').addEventListener('click',e=>{const b=e.target.closest('button');if(b){yr=+b.dataset.y;store('yr',yr);drawYear()}});
$('#yo').addEventListener('click',e=>{if(e.target.id==='ya'){plan=[...new Set([...plan,...SH.years.find(y=>y.g===+yr).c])];drawPlan();$('#ys').textContent='Added. Your plan is at the bottom of the page.'}});

// ---------- degrees ----------
let DG=null,di=store('di')||0;const FL={v:'video lectures',n:'notes',p:'problem sets',e:'exams',s:'exam answers',b:'free textbook'};
const oc=r=>li(`${r[1]}`,`MIT ${esc(r[0])}${r[3]?', '+r[3]:''}${r[4]?'<br>With '+[...r[4]].map(f=>FL[f]).filter(Boolean).join(', '):''}`,'https://ocw.mit.edu/courses/'+r[2]+'/');
function drawDeg(){const D=DG.deg[di]||DG.deg[di=0];$('#dc').innerHTML=DG.deg.map((d,i)=>`<button type="button" data-i="${i}" aria-pressed="${i===di}">${d.t}</button>`).join('');
 $('#do').innerHTML=`<h3 style="font-size:26px">${D.t}</h3><p class="lead">${esc(D.why)}</p><h3>Before you start</h3><div class="row">${D.start.map(i=>`<button class="btn b2" data-c="${i}">${esc(byId[i].title)}</button>`).join('')}</div><h3>The core, in order</h3><ol class="list num">${D.core.map(i=>oc(DG.courses[i])).join('')}</ol><details id="da"><summary>All ${D.all.length} free MIT courses in this field</summary><ul class="list"></ul></details>`;
 $('#da').addEventListener('toggle',e=>{const u=e.target.querySelector('ul');if(!u.innerHTML)u.innerHTML=D.all.map(i=>oc(DG.courses[i])).join('')})}
$('#dc').addEventListener('click',e=>{const b=e.target.closest('button');if(b){di=+b.dataset.i;store('di',di);const x=$('#dc').scrollLeft;drawDeg();$('#dc').scrollLeft=x}});
new IntersectionObserver((v,o)=>{if(v.some(x=>x.isIntersecting)){o.disconnect();get('degrees.json').then(d=>{DG=d;drawDeg()}).catch(()=>$('#do').innerHTML='<p>The degree list didn’t load. Refresh the page.</p>')}},{rootMargin:'900px'}).observe($('#degrees'));


index();sync();draw();drawPlan();drawRoad();drawBars();
Promise.all([fetch('topics.json').then(r=>r.json()),get('index.json'),get('shelf.json')]).then(([t,x,sh])=>{T=t;SH=sh;IX=Object.fromEntries(Object.entries(x).map(([k,v])=>[k,v[1]]));UN=Object.fromEntries(Object.entries(x).map(([k,v])=>[k,v[0]]));index();draw();drawBars();drawShelf();drawYear();const h=location.hash.slice(1);if(byId[h])open(h)}).catch(()=>{topicErr=true;draw()});
}
