// Counting to Calculus portal. The key below is the public one; the database rules decide what each person can read.
const db=supabase.createClient('https://nwwaavrorxzeclqlelew.supabase.co','sb_publishable_eyVFRNk3exOPTyhDrM17yw_HvFB5MRq',{auth:{flowType:'implicit'}});
const $=s=>document.querySelector(s),main=$('#main'),out=$('#out'),nav=$('#nav'),PASS=9;
const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
let DONE={},H={},user=null,A=null,AC=[],K='v',T=null,C=[],V=new Set(),P={},L=null,resetting=/type=recovery/.test(location.hash),linkError=/error_code=/.test(location.hash);

const words=e=>{const c=e?.code||'',m=e?.message||'';
 if(c==='invalid_credentials')return'That email and password don’t match. Check both, or reset your password.';
 if(c==='email_not_confirmed')return'Please confirm your email first. Open the message we sent you and press the link.';
 if(c==='user_already_exists')return'That email already has an account. Log in instead.';
 if(c==='weak_password')return'Choose a longer password: at least 8 characters.';
 if(c==='email_address_invalid'||c==='validation_failed')return'Check the email address and try again.';
 if(c==='same_password')return'Choose a password you haven’t used here before.';
 if(/rate_limit/.test(c))return'Too many tries just now. Wait a few minutes, then try again.';
 if(c==='email_address_not_authorized'||/sending/i.test(m))return'We couldn’t send the confirmation email. Please message us and we’ll set up your account.';
 if(e?.name==='AuthRetryableFetchError'||/fetch/i.test(m))return'We can’t reach the portal. Check your internet and try again.';
 return'Something went wrong. Please try again.'};

const FORMS={
 login:{h:'Log in',b:'Log in',f:'ep',l:[['join','Create a free account'],['forgot','Forgot password?'],['place','Take the free placement test']]},
 join:{h:'Create a free account',b:'Create account',f:'ep',note:'For parents, teachers and students 13 or older. For a younger child, a parent makes the account and logs in with them.',l:[['login','I already have an account']]},
 forgot:{h:'Reset your password',b:'Email me a link',f:'e',l:[['login','Back to log in']]},
 newpass:{h:'Choose a new password',b:'Save password',f:'p',l:[]}};
const SEEN='ctc-seen',seen=()=>{try{return!!localStorage.getItem(SEEN)}catch{return false}};
// The front page for visitors: what this is, the video, the form, and more below. Password pages show the form alone.
function door(k,note){const F=FORMS[k],open=k==='login'||k==='join',lesson=/^#[tpcd]=/.test(location.hash);menu();document.title=open?'Counting to Calculus: learn mathematics, one topic at a time':'Counting to Calculus Portal';
 main.innerHTML=`<div class="door"><div>${open?`<h1>Learn mathematics from counting to calculus</h1><p>Free lessons with Amos Tarfa: textbook pages, slides and practice for each topic. Work through one topic at a time.</p><iframe class="film" src="${embed('https://youtu.be/wwh3uKvhkgg')}" title="What Counting to Calculus is about" allow="fullscreen; picture-in-picture; encrypted-media" allowfullscreen referrerpolicy="strict-origin-when-cross-origin"></iframe><p><a href="#grade">Learn by grade level</a></p>`:'<h1>Counting to Calculus Portal</h1><p>We’ll get you back to your lessons.</p>'}</div>
 <form id="account" novalidate><h2>${F.h}</h2>${lesson&&open?'<small>You need a free account to open this lesson.</small>':''}${F.note?`<small>${F.note}</small>`:''}
 ${F.f.includes('e')?'<label>Email (your username)<input name="email" type="email" autocomplete="username" required></label>':''}
 ${F.f.includes('p')?`<label>Password<input name="password" type="password" autocomplete="${k==='login'?'current':'new'}-password" minlength="8" required>${k==='login'?'':'<small>At least 8 characters</small>'}</label>`:''}
 <p class="msg" role="status" hidden></p><button class="btn">${F.b}</button><div class="links">${F.l.map(([a,b])=>`<button type="button" class="plain" data-k="${a}">${b}</button>`).join('')}</div></form></div>${open&&!lesson?about():''}`;
 const form=main.querySelector('form'),msg=form.querySelector('.msg'),go=form.querySelector('.btn');
 const say=(t,ok)=>{msg.textContent=t;msg.className='msg '+(ok?'ok':'bad');msg.hidden=false};
 if(note)say(...note);
 form.onclick=e=>{const b=e.target.closest('[data-k]');if(b?.dataset.k==='place'){location.hash='#place';return}if(b){door(b.dataset.k);main.querySelector('input').focus();$('#account').scrollIntoView({block:'nearest'})}};
 form.onsubmit=async e=>{e.preventDefault();const email=form.email?.value.trim(),password=form.password?.value;
  if(form.email&&!form.email.checkValidity()){say('Enter your email address.');return form.email.focus()}
  if(form.password&&(k==='login'?!password:password.length<8)){say(k==='login'?'Enter your password.':'Use at least 8 characters.');return form.password.focus()}
  go.disabled=true;const home=location.origin+location.pathname;let r;
  try{
   if(k==='login')r=await db.auth.signInWithPassword({email,password});
   if(k==='join')r=await db.auth.signUp({email,password,options:{emailRedirectTo:home}});
   if(k==='forgot')r=await db.auth.resetPasswordForEmail(email,{redirectTo:home});
   if(k==='newpass')r=await db.auth.updateUser({password});
  }catch(x){r={error:x}}
  go.disabled=false;
  if(r.error)return say(words(r.error));
  if(k==='join'&&!r.data.session)return door('login',['Check your email and press the link to confirm. Then log in here.',true]);
  if(k==='forgot')return say('If that email has an account, a link is on its way. If you don’t see it in a few minutes, check your spam folder or email support@countingtocalculus.org.',true);
  if(k==='newpass'){resetting=false;history.replaceState(null,'',location.pathname);start()}
 }}

// The four sets of books. A topic's id starts with its set: 1.4 and v2-14 are Volumes 1 to 3, p-1.4 Primary, j-1.4 JSS, s-1.4 SS, e-1 Early Years, n-1 Nursery (Nigeria), bio-1.2 AP Biology and so on. T and C hold only the set in use; A and AC hold them all.
const BOOKS=[['v','Volumes 1 to 3','Counting to pre-calculus'],['p','Primary 1 to 6','Common Entrance'],['j','Primary 1 to JSS 3','BECE'],['s','SS 1 to SS 3','WAEC, NECO, JAMB']],BOOK='ctc-book',
 kit=id=>{const m=id.match(/^([a-z]+\d*)-/)?.[1];return!m||/^v\d$/.test(m)?'v':m},isBook=k=>BOOKS.some(b=>b[0]===k),young=k=>k==='e'||k==='n',kept=()=>{let k;try{k=localStorage.getItem(BOOK)}catch{}return isBook(k)?k:'v'},use=(k,save)=>{if(save&&isBook(k))try{localStorage.setItem(BOOK,k)}catch{}K=k;T=A.filter(t=>kit(t.id)===k);C=AC.filter(c=>T.some(t=>t.course===c.id))},
 choose=()=>!isBook(K)?'':`<div class="books" role="group" aria-label="Choose your books">${BOOKS.map(([k,n,x])=>`<button data-b="${k}" aria-pressed="${k===K}">${n}<small>${x}</small></button>`).join('')}</div>`,
 mine=()=>Object.values(P).filter(p=>kit(p.topic_id)===K);
main.addEventListener('click',e=>{const b=e.target.closest('[data-b]');if(!b||!A)return;use(b.dataset.b,1);location.hash==='#progress'?progress():home();$(`[data-b="${K}"]`).focus({preventScroll:true})});
// The Nigerian books use British spelling. This changes only what is shown, never how an answer is marked.
const SPELL=[[/\b(kilo|centi|milli)?(m|l)(e|i)ter(s?)\b/gi,'$1$2$3tre$4'],[/\b(c)enter(s?)\b/gi,'$1entre$2'],[/\b(c)olor(s|ed)?\b/gi,'$1olour$2'],[/\b(t)rapezoid(s?)\b/gi,'$1rapezium$2'],[/\b(f)avorite/gi,'$1avourite'],[/\b(n)eighbor/gi,'$1eighbour'],[/\b(h)arbor/gi,'$1arbour'],[/\bsoccer\b/g,'football'],[/\bSoccer\b/g,'Football']],
 sp=(s,k=K)=>!'pjs'.includes(k)||!s||k===K&&GR?.c.id==='us'&&location.hash.length>3&&inGrade(location.hash.slice(3))?s:String(s).replace(/(^|>)[^<]+/g,x=>SPELL.reduce((y,[a,b])=>y.replace(a,b),x));
const ok=t=>(P[t.id]?.score??-1)>=PASS;
const embed=u=>{const m=u.match(/(?:v=|youtu\.be\/|shorts\/|embed\/)([\w-]{11})/);if(m)return`https://www.youtube-nocookie.com/embed/${m[1]}?rel=0`;const v=u.match(/^https:\/\/vimeo\.com\/(\d+)$/);return v&&`https://player.vimeo.com/video/${v[1]}?dnt=1`};
async function load(){const r=await Promise.all([Promise.all([0,1,2].map(i=>db.from('portal_topics').select('*').order('pos').range(i*1000,i*1000+999))).then(x=>({data:x.flatMap(y=>y.data||[]),error:x.find(y=>y.error)?.error})),db.from('portal_materials').select('topic_id').eq('kind','video'),db.from('portal_progress').select('topic_id,watched,score,updated_at'),db.storage.from('portal').download('text/history.json'),db.from('portal_courses').select('*').order('pos'),db.from('portal_placement').select('*').order('taken_at',{ascending:false}).limit(1),db.from('portal_days').select('day,score')]);
 const bad=r.find(x=>x.error);if(bad)throw bad.error;
 A=T=r[0].data;V=new Set(r[1].data.map(m=>m.topic_id));P={};AC=r[4].data;r[2].data.forEach(p=>P[p.topic_id]=p);H=JSON.parse(await r[3].data.text());L=r[5].data[0]||null;DONE=Object.fromEntries(r[6].data.map(x=>[x.day,x]));
 let k;try{k=localStorage.getItem(BOOK);localStorage.setItem(SEEN,1)}catch{}const l=Object.values(P).sort((a,b)=>b.updated_at.localeCompare(a.updated_at))[0];use(isBook(k)?k:l&&isBook(kit(l.topic_id))?kit(l.topic_id):'v');await keep()}
// The placement test is written with Volume 1 lessons. place_ gives the same lesson in the books in use: JSS has the same numbers, SS has a review topic for each chapter, and PRI lists Primary's.
const PRI=Object.fromEntries('0.1:1.1 0.5:3.2 0.2:1.3 0.7:5.1 1.1:1.4 1.3:3.4 1.5:3.9 1.6:10.5 2.1:11.1 2.3:11.2 2.5:11.3 2.4:11.3 3.1:10.2 3.2:10.4 3.5:10.6 3.4:10.2 4.1:5.4 4.4:5.5 4.3:5.8 4.8:10.7 5.1:6.1 5.3:6.3 5.4:6.4 5.8:14.9 6.1:8.1 6.2:8.3 6.6:8.2 6.8:8.6 7.1:7.1 7.2:7.2 7.4:7.3 7.7:7.4 8.1:14.10 9.1:4.7 10.1:10.3 11.1:14.5 11.4:14.7 11.6:14.8 12.1:12.1 12.5:13.3 12.10:13.8 12.6:13.6 14.1:15.1 14.3:15.5 14.6:15.7 14.7:15.8'.split(' ').map(x=>x.split(':'))),
 place_=id=>!'pjs'.includes(K)?id:id==='v2-1'?'s-1.1':K==='s'?'s-0.'+(+id.split('.')[0]+1):K==='p'&&PRI[id]?'p-'+PRI[id]:'j-'+id;
function nextUp(){const last=mine().sort((a,b)=>b.updated_at.localeCompare(a.updated_at))[0];
 if(L&&isBook(K)&&(!last||new Date(L.taken_at)>new Date(last.updated_at))){const t=A.find(t=>t.id===place_(L.start_topic));if(t)return t}
 let i=T.findIndex(t=>last?t.id===last.topic_id:t.label===(K==='s'?'0.1':'1.1'));if(last)while(i<T.length-1&&ok(T[i]))i++;return T[Math.max(i,0)]}
const state=t=>ok(t)?'<small class="done">Mastered</small>':P[t.id]?.score!=null?`<small>${P[t.id].score} of 10</small>`:P[t.id]?.watched?'<small>Watched</small>':V.has(t.id)?'<small>Video</small>':'';
const li=(t,where)=>`<li><a href="#t=${t.id}"><b>${esc(t.label)}</b><span>${esc(t.title)}${where?`<small>${esc(vol(t))}</small>`:''}</span>${state(t)}</a></li>`;
// a course's short name, such as Volume 2, and its chapters
const course=t=>AC.find(c=>c.id===t.course),vol=t=>isBook(kit(t.id))?course(t).title.split(':')[0]:course(t).title,full=t=>`${vol(t)}, ${t.label}`;
const chapters=ts=>[...new Set(ts.map(t=>t.chapter))].map(c=>ts.filter(t=>t.chapter===c));
// 2 mastered, 1 started, 0 not started
const stage=t=>ok(t)?2:P[t.id]&&(P[t.id].watched||P[t.id].score!=null)?1:0;
const bar=ts=>{const n=k=>100*ts.filter(t=>stage(t)===k).length/ts.length;return`<div class="bar" aria-hidden="true"><i style="width:${n(2)}%"></i><i style="width:${n(1)}%"></i></div>`};
function progress(){if(!isBook(K))use(kept());const other=[...new Set(Object.keys(P).map(kit))].filter(k=>!isBook(k)).map(k=>[k,A.filter(t=>kit(t.id)===k)]).filter(x=>x[1].length);document.title='My progress · Counting to Calculus';const n=k=>T.filter(t=>stage(t)===k).length,x=nextUp(),chs=C.flatMap(c=>chapters(T.filter(t=>t.course===c.id)));
 main.innerHTML=`<h1>My progress</h1>${choose()}<div class="big"><b>${n(2)}</b><p>of ${T.length} topics mastered<br>${chs.filter(ts=>ts.every(ok)).length} of ${chs.length} chapters complete</p></div>${bar(T)}
 <div class="key"><span><i class="s2"></i>Mastered: ${n(2)}</span><span><i class="s1"></i>Started: ${n(1)}</span><span><i></i>To do: ${n(0)}</span></div>
 <p><a class="btn" href="#t=${x.id}">Continue with ${esc(full(x))}</a></p>
 ${C.map(c=>{const cs=T.filter(t=>t.course===c.id);return`<details class="course"${c.id===x.course?' open':''}><summary><b>${esc(c.title)}</b><small>${cs.filter(ok).length} of ${cs.length} mastered</small></summary>${bar(cs)}${chapters(cs).map(ts=>`<section class="chap"><header><h3>${esc(ts[0].chapter_label)}: ${esc(ts[0].chapter_title)}</h3><small>${ts.filter(ok).length} of ${ts.length} mastered</small></header><div class="tiles">${ts.map(t=>`<a class="s${stage(t)}" href="#t=${t.id}" title="${esc(t.title)}" aria-label="${esc(t.label)} ${esc(t.title)}, ${['not started','started','mastered'][stage(t)]}">${esc(t.label)}</a>`).join('')}</div></section>`).join('')}</details>`}).join('')}${other.length?`<h2>Other courses</h2><ul class="les">${other.map(([k,ts])=>`<li><a href="#c=${k}"><span>${esc(course(ts[0]).title)}</span><small>${ts.filter(ok).length} of ${ts.length} mastered</small></a></li>`).join('')}</ul>`:''}`}
function home(){const book=isBook(K),n=nextUp(),d=T.filter(ok).length;document.title=book?'Your lessons · Counting to Calculus':course(n).title+' · LIFE Academy Online';
 main.innerHTML=`${choose()}${book?'':`<a href="${young(K)?'#grade='+(K==='n'?'ng':'us'):'#academy'}">${K==='n'?'Learn by class':K==='e'?'Learn by grade level':'All subjects'}</a><h1>${esc(course(n).title)}</h1>${/bio$/.test(K)?'<p>We believe God created the heavens and the earth. This course also teaches everything the exam asks, including natural selection and evolution, so students are ready for it.</p>':''}`}<section class="next"><div><p>${mine().length?'Continue with':'Start here'}${book?': '+esc(vol(n)):''}</p>${book?'<h1>':'<h2>'}${esc(n.label)} ${esc(n.title)}${book?'</h1>':'</h2>'}${bar(T)}</div><a class="btn" href="#t=${n.id}">Open lesson</a></section>
 ${L||!PLACE||!book?'':'<p class="tip"><b>Not sure where to start?</b> The placement test finds the right lesson for you. <a href="#place">Take the placement test</a></p>'}
 <label class="find">Find a topic<input id="q" type="search" placeholder="${book?'fractions':'Type a word'}" autocomplete="off"></label>
 <p id="count">${d} of ${T.length} topics mastered. ${book?'<a href="#progress">See my progress</a>':''}</p><div id="list"></div>${book||young(K)?'':MARKS}`;
 const list=$('#list'),all=()=>C.map(c=>{const cs=T.filter(t=>t.course===c.id);return`<details class="course"${c.id===n.course?' open':''}><summary><b>${esc(c.title)}</b><small>${cs.filter(ok).length} of ${cs.length}</small></summary>${chapters(cs).map(x=>`<details${x.includes(n)?' open':''}><summary><b>${esc(x[0].chapter_label)}: ${esc(x[0].chapter_title)}</b><small>${x.filter(ok).length} of ${x.length}</small></summary><ul class="topics">${x.map(t=>li(t)).join('')}</ul></details>`).join('')}</details>`}).join('');
 list.innerHTML=all();
 $('#q').oninput=e=>{const q=e.target.value.trim().toLowerCase();if(!q)return list.innerHTML=all();const x=T.filter(t=>(t.label+' '+t.title+' '+t.chapter_title).toLowerCase().includes(q));
  list.innerHTML=x.length?`<ul class="topics">${x.map(t=>li(t,true)).join('')}</ul>`:'<p>No topic matches. Try a shorter word.</p>'}}
// Group tutoring and live classes. PAY holds the end of each Stripe payment link, for 1 to 10 spots in order; payment happens on Stripe's page.
const SPOT=200,MAX=10,PAY={once:'28E8wP88Q16ZgbO8Mj6EU0B fZu4gz88Q16Z7Fi0fN6EU0D eVqdR90Go9Dv0cQ3rZ6EU0E 28E14n60Ig1T9Nq0fN6EU0F 7sY7sLfBidTL6Be5A76EU0G 4gM3cvfBi5nfaRu5A76EU0H 7sYaEXcp68zr2kY2nV6EU0I 14AbJ13SAcPH7Fi9Qn6EU0J bJefZh2Ow02V4t6e6D6EU0K 9B65kDbl2eXP1gUbYv6EU0L'.split(' '),month:'6oUfZhfBiaHz4t62nV6EU0C 14A14nbl2bLD0cQ1jR6EU0M 00w28rbl27vngbOfaH6EU0N aFaeVd0Go16ZcZCbYv6EU0O aFadR988Q2b36Be9Qn6EU0P cNidR974Mg1T0cQ9Qn6EU0Q 7sYcN574M02V0cQ5A76EU0R eVqcN5agY5nff7Ke6D6EU0S 28EaEX2OwcPH7Fi7If6EU0T 5kQaEX60IcPHaRud2z6EU0U'.split(' ')};
function join(){document.title='Join a class · Counting to Calculus';let n=1,how='once';
 main.innerHTML=`<h1>Join group tutoring or a live class</h1><p>Learn with Amos Tarfa and other students, live. Reserve one spot for each student.</p>
 <div class="join"><h2>How many spots?</h2><div class="score" role="group" aria-label="Number of spots">${[1,2,3,4,5].map(k=>`<button data-k="${k}">${k}</button>`).join('')}</div>
 <label class="num">Or type a number<input id="n" type="number" inputmode="numeric" min="1" max="${MAX}" step="1" placeholder="6"></label>
 <h2>How do you want to pay?</h2><div class="how" role="group" aria-label="How to pay"><button data-h="once">One time<small>Pay once. It covers one month of classes and does not renew.</small></button><button data-h="month">Monthly<small>Pay every month until you cancel.</small></button></div>
 <p class="sum" id="sum" role="status"></p><a class="btn" id="pay" rel="noopener"></a><p class="msg bad" id="jerr" role="status"></p><small>You pay on Stripe’s secure page. Choose group tutoring or a live class there.</small></div>`;
 const num=$('#n'),pay=$('#pay'),err=$('#jerr'),draw=()=>{main.querySelectorAll('[data-k]').forEach(b=>b.setAttribute('aria-pressed',+b.dataset.k===n));main.querySelectorAll('[data-h]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.h===how));const good=n>=1&&n<=MAX;
  $('#sum').innerHTML=good?`${n} ${n===1?'spot':'spots'} × $${SPOT} = <b>$${(n*SPOT).toLocaleString('en-US')}${how==='month'?' a month':' one time'}</b>`:'';
  err.textContent=good?'':`Type a whole number from 1 to ${MAX}. For more spots, message us.`;
  pay.textContent=how==='month'?'Start monthly payments':'Pay one time';if(good){pay.href=`https://buy.stripe.com/${PAY[how][n-1]}?client_reference_id=${user.id}&prefilled_email=${encodeURIComponent(user.email)}`;pay.removeAttribute('aria-disabled')}else{pay.removeAttribute('href');pay.setAttribute('aria-disabled','true')}};
 main.querySelector('.how').onclick=e=>{const b=e.target.closest('[data-h]');if(b){how=b.dataset.h;draw()}};
 main.querySelector('.score').onclick=e=>{const b=e.target.closest('[data-k]');if(b){n=+b.dataset.k;num.value='';draw()}};
 num.oninput=()=>{n=num.value===''&&!num.validity.badInput?1:Number.isInteger(+num.value)&&num.value!==''?+num.value:0;draw()};draw()}
// The placement test. The questions and the marking are in place.js. Answers stay on this device until the test ends, then go to the account.
const KEY='ctc-placement',held=()=>{try{const p=JSON.parse(localStorage.getItem(KEY));return p?.v===PLACE.VERSION&&Array.isArray(p.ans)?p:null}catch{return null}},hold=p=>{try{localStorage.setItem(KEY,JSON.stringify(p))}catch{}now=p},drop=()=>{try{localStorage.removeItem(KEY)}catch{}now=null};
let now=null;const first=r=>r.start||'v2-1';
async function keep(){const p=held()||now;if(!user||!p)return true;const r=PLACE.run({seed:p.seed,from:p.from,ans:p.ans});if(r.next)return true;
 const row={version:p.v,seed:p.seed,from_chapter:p.from,answers:p.ans,start_topic:first(r),chapters:r.ch.map(x=>({c:x.c,ready:x.ready}))};
 const{data,error}=await db.from('portal_placement').insert(row).select().single().then(r=>r,e=>({error:e}));if(error)return false;L=data;drop();return true}
function place(again){document.title='Placement test · Counting to Calculus';const p=again?null:held()||now;
 if(p){const r=PLACE.run({seed:p.seed,from:p.from,ans:p.ans});return r.next?ask(p,r):result(p,r,true)}
 if(L&&!again){if(L.version===PLACE.VERSION){const q={seed:L.seed,from:L.from_chapter,ans:L.answers};return result(q,PLACE.run(q),false)}}
 main.innerHTML=`${user?'':'<a href="#">Log in or create an account</a>'}<h1>Find your starting lesson</h1><p>Answer some questions and we’ll show you which lesson to start with. The questions go from arithmetic to early algebra, geometry and data. It is not a grade.</p>
 <ul class="how-to"><li>Use paper and a pencil. Do not use a calculator.</li><li>There is no time limit. If you stop, you can carry on later on this device.</li><li>If you have not learned something, say so. That helps us find the right lesson.</li><li>Parents: let your child answer alone.</li></ul>
 <h2>Do you know your times tables up to 9 × 9?</h2><div class="how"><button data-f="1">Yes, I know them<small>Up to about 40 questions. It stops early once we find your place.</small></button><button data-f="0">Not all of them yet<small>We’ll start with a few easier questions.</small></button></div>`;
 main.querySelector('.how').onclick=e=>{const b=e.target.closest('[data-f]');if(b){hold({v:PLACE.VERSION,seed:Math.floor(Math.random()*2147483647),from:+b.dataset.f,ans:[]});place();scrollTo(0,0)}}}
function ask(p,r){const q=r.next,all=PLACE.BANK.length-p.from,at=r.c-p.from;
 main.innerHTML=`<div class="quiz"><p class="where">Question ${p.ans.length+1}</p><div class="bar" role="img" aria-label="Part ${at+1} of ${all}"><i style="width:${100*at/all}%"></i></div>
 <form novalidate><h1 class="q" id="qq" tabindex="-1">${q.q}</h1>${q.o?`<div class="opts" role="group" aria-labelledby="qq">${q.o.map((o,i)=>`<button type="button" data-o="${i}">${o}</button>`).join('')}</div>`:`<label>Your answer<input name="a" autocomplete="off" autocapitalize="off" spellcheck="false" ${q.h&&/fraction/.test(q.h)?'placeholder="3/4"':''}>${q.h?`<small>${q.h}</small>`:''}</label><p class="msg bad" role="status" hidden></p><button class="btn">Next</button>`}
 <div class="links"><button type="button" class="plain" id="skip">I haven’t learned this yet</button>${p.ans.length?'<button type="button" class="plain" id="undo">Go back one question</button>':''}</div></form></div>`;
 const f=main.querySelector('form'),go=x=>{hold({...p,ans:[...p.ans,x]});place();scrollTo(0,0)};
 f.onsubmit=e=>{e.preventDefault();if(q.o)return;const v=f.a.value.trim().slice(0,40);if(PLACE.read(v)==null){const m=f.querySelector('.msg');m.textContent=v?'Type a number, such as 12, −5, 0.75 or 3/4.':'Type your answer, or press “I haven’t learned this yet”.';m.hidden=false;return f.a.focus()}go(v)};
 f.onclick=e=>{const b=e.target.closest('[data-o]');if(b)go(q.o[+b.dataset.o])};
 $('#skip').onclick=()=>go(null);if($('#undo'))$('#undo').onclick=()=>{hold({...p,ans:p.ans.slice(0,-1)});place()};
 (f.a||$('#qq')).focus({preventScroll:true})}
function result(p,r,fresh){const id=place_(first(r)),t=A?.find(t=>t.id===id),up='pjs'.includes(K)?'SS 1':'Volume 2',name=t?`${r.start?'':vol(t)+', '}${t.label} ${t.title}`:r.start?`${r.start} ${PLACE.title(r.start)}`:'Volume 2, Algebra 1 and 2',st=Object.fromEntries(r.ch.map(x=>[x.c,x])),link=l=>{const o=A?.find(t=>t.id===place_(l));return user&&o?`<a href="#t=${o.id}">${esc(o.label)} ${esc(o.title)}</a>`:`${l} ${esc(PLACE.title(l))}`},wrong=r.done.filter(d=>!d.ok);
 main.innerHTML=`<section class="next"><div><p>${r.start?'Your starting lesson':'You’re ready to move on'}</p><h1>${esc(name)}</h1></div>${user?`<a class="btn" href="#t=${id}">Open lesson</a>`:'<button class="btn" id="acct">Create a free account</button>'}</section>
 ${user?(fresh?'<p class="msg" id="kept" role="status">Saving your result…</p>':`<p>You took this test on ${new Date(L.taken_at).toLocaleDateString(undefined,{day:'numeric',month:'long',year:'numeric'})}.</p>`):'<p>Your account is free. It saves this result and opens the lesson, with its textbook pages and slides.</p>'}
 <h2>What we found</h2><p>${r.start?`Work through this lesson and the lessons after it. Move on from each one when you score 9 out of 10.`:'You answered questions from every chapter we tested. Start '+up+' with confidence.'} We asked two or three questions from each chapter, so this is a guide, not a grade.</p>
 <ul class="found">${PLACE.BANK.map((b,c)=>{const x=st[c],k=x?(x.ready?'Ready':c===r.gap?'Start here':'Learn this too'):c<p.from?'Not tested':'Coming up';return`<li class="${x?(x.ready?'yes':'no'):''}"><span>${K==='p'||K==='s'?'':`Chapter ${c}: `}${b[0]}</span><b>${k}</b></li>`}).join('')}</ul>
 ${r.look.length?`<h2>Quick lessons to look at again</h2><p>You’re ready in these chapters, but you missed one question from each lesson here.</p><ul class="files again">${r.look.map(l=>`<li>${link(l)}</li>`).join('')}</ul>`:''}
 ${wrong.length?`<details class="miss"><summary>See the ${wrong.length} question${wrong.length>1?'s':''} to learn from</summary><ol>${wrong.map(d=>`<li><div>${d.q.q}</div><p>${d.x==null?'You said you haven’t learned this yet.':`Your answer: ${d.q.o?d.q.o.find(o=>o===d.x)||'':esc(d.x)}`}<br><b>Answer: ${d.q.a.includes('/')&&!d.q.o?d.q.a:d.q.o?d.q.a:d.q.a.replace(/^-/,'−')}</b><br>Lesson: ${link(d.q.l)}</p></li>`).join('')}</ol></details>`:''}
 <div class="links"><button class="plain" id="pr">Print this result</button><button class="plain" id="redo">Take the test again with new questions</button></div>`;
 if($('#acct'))$('#acct').onclick=()=>{door('join');scrollTo(0,0)};$('#pr').onclick=()=>{main.querySelectorAll('details').forEach(d=>d.open=true);print()};$('#redo').onclick=()=>{if(user&&!fresh||!user||!held()&&!now){drop();place(true)}else keep().then(k=>{if(k)place(true)});scrollTo(0,0)};
 if(user&&fresh){const tell=async()=>{const k=await keep(),m=$('#kept');if(!m)return;m.className='msg '+(k?'ok':'bad');m.textContent=k?'Your result is saved to your account.':'Your result is safe on this device, but it didn’t save to your account. Check your internet and open this page again.'};tell()}}
async function record(id,ch){const row={user_id:user.id,topic_id:id,watched:false,score:null,...P[id],...ch,updated_at:new Date().toISOString()};const{error}=await db.from('portal_progress').upsert(row).then(r=>r,e=>({error:e}));if(error)return false;P[id]=row;return true}
// Practice that marks itself. The questions and the marking are in practice.js and practice-a.js to practice-i.js. The set in progress stays on this device; the best score goes to the account.
const SET='ctc-practice';let sets=(()=>{try{return JSON.parse(localStorage.getItem(SET))||{}}catch{return{}}})();
const keepSet=(id,p)=>{if(p)sets[id]=p;else delete sets[id];try{localStorage.setItem(SET,JSON.stringify(sets))}catch{}},open_=id=>{const p=sets[id];return p?.v===PRACTICE.VERSION&&p.u===user?.id&&p.ans.length&&(!p.only||p.ans.length<p.only.length*2)?p:null},
 fresh_=(id,only)=>({v:PRACTICE.VERSION,u:user.id,id,seed:Math.floor(Math.random()*2147483647),ans:[],only});
function practice(id,p){const t=A.find(t=>t.id===id);if(!t||!PRACTICE.BANK[id]){location.hash=t?'#t='+id:'';return}
 document.title=`Practice ${t.label} · Counting to Calculus`;p=p||open_(id)||fresh_(id);const r=PRACTICE.run(p);if(!r.next)return practiced(t,p,r);const q=r.next,k=p.ans.length+1;
 main.innerHTML=`<div class="quiz"><a href="#t=${id}">Back to lesson ${esc(t.label)}</a><p class="where">${esc(t.label)} ${esc(t.title)}. Question ${k} of ${r.of}</p><div class="marks" role="img" aria-label="${r.score} right so far">${[...Array(r.of).keys()].map(i=>`<i class="${r.done[i]?r.done[i].ok?'y':'n':''}"></i>`).join('')}</div>
 <form novalidate><h1 class="q" id="qq" tabindex="-1">${sp(q.q)}</h1>${q.o?`<div class="opts" role="group" aria-labelledby="qq">${q.o.map((o,i)=>`<button type="button" data-o="${i}">${sp(o)}</button>`).join('')}</div>`:`<label>Your answer<input name="a" autocomplete="off" autocapitalize="off" spellcheck="false">${q.h?`<small>${q.h}</small>`:''}</label><p class="msg bad" role="status" hidden></p><button class="btn">Check</button>`}
 <div id="fb" role="status"></div><div class="links"><button type="button" class="plain" id="skip">Show me how</button></div></form></div>`;
 const f=main.querySelector('form');let marked=false;
 const mark=x=>{if(marked)return;marked=true;const n={...p,ans:[...p.ans,x]};keepSet(id,n);const good=x!==null&&PRACTICE.right(q,x),done=PRACTICE.run(n);
  main.querySelectorAll('.marks i')[k-1].className=good?'y':'n';$('#skip').parentElement.hidden=true;
  if(q.o)f.querySelectorAll('.opts button').forEach((b,i)=>{b.disabled=true;if(q.o[i]===q.a)b.className='y';else if(q.o[i]===x)b.className='n'});else{f.a.readOnly=true;f.querySelector('.btn').remove()}
  $('#fb').innerHTML=`<div class="fb ${good?'y':'n'}"><b>${good?'Right!':x===null?'Here is how to do it.':'Not yet.'}</b>${good?'':`<p>Answer: <b>${sp(PRACTICE.show(q))}</b></p>`}<p>${sp(q.w)}</p></div><button type="button" class="btn" id="on">${done.next?'Next question':'See my score'}</button>`;
  $('#on').onclick=()=>{practice(id,n);scrollTo(0,0)};$('#on').focus({preventScroll:true});$('#on').scrollIntoView({block:'nearest'})};
 f.onsubmit=e=>{e.preventDefault();if(q.o||marked)return;const v=f.a.value.trim().slice(0,40),bad=PRACTICE.check(q,v);if(bad){const m=f.querySelector('.msg');m.textContent=bad;m.hidden=false;return f.a.focus()}f.querySelector('.msg').hidden=true;mark(v)};
 f.onclick=e=>{const b=e.target.closest('[data-o]');if(b)mark(q.o[+b.dataset.o])};
 $('#skip').onclick=()=>mark(null);(f.a||$('#qq')).focus({preventScroll:true})}
function practiced(t,p,r){const id=t.id,O=order(id),nx=O[O.indexOf(t)+1],s=r.score,full10=!p.only,was=P[id]?.score,wrong=r.done.filter(d=>!d.ok),up=s>=PASS;
 main.innerHTML=`<a href="#t=${id}">Back to lesson ${esc(t.label)}</a><section class="next"><div><p>${esc(t.label)} ${esc(t.title)}</p><h1>${s} out of ${r.of}</h1><p>${full10?up?'Lesson mastered. You’re ready for the next one.':s>=6?'Good work. Learn from the ones you missed, then try 10 new questions.':'Watch or read the lesson again, then try 10 new questions.':s===r.of?'You fixed them. Now try a new set of 10.':'Read the working below, then practice these again.'}</p></div>${full10&&up&&nx?`<a class="btn" href="#t=${nx.id}">Next lesson: ${esc(nx.label)}</a>`:`<button class="btn" id="${r.missed.length?'fix':'new'}">${r.missed.length?'Practice what I missed':'Try 10 new questions'}</button>`}</section>
 ${full10?'<p class="msg" id="kept" role="status">Saving your score…</p>':'<p>This extra practice does not change your score.</p>'}
 ${wrong.length?`<h2>Learn from these</h2><ol class="review">${wrong.map(d=>`<li><div>${sp(d.q.q)}</div><p>${d.x===null?'You asked to see how.':`Your answer: ${d.q.o?sp(d.x):esc(d.x)}`}</p><p><b>Answer: ${sp(PRACTICE.show(d.q))}</b></p><p>${sp(d.q.w)}</p></li>`).join('')}</ol>`:''}
 <div class="links">${full10&&up&&r.missed.length?'<button class="plain" id="fix">Practice what I missed</button>':''}${r.missed.length||full10&&up&&nx?'<button class="plain" id="new">Try 10 new questions</button>':''}<a class="plain" href="#t=${id}">Open the lesson again</a></div>`;
 const go=x=>{keepSet(id,null);practice(id,x);scrollTo(0,0)};if($('#fix'))$('#fix').onclick=()=>go(fresh_(id,r.missed));if($('#new'))$('#new').onclick=()=>go(fresh_(id));
 if(!full10){keepSet(id,null);return}
 const tell=async()=>{const best=Math.max(s,was??0),k=await record(id,{score:best}),m=$('#kept');if(k)keepSet(id,null);if(!m)return;m.className='msg '+(k?'ok':'bad');m.innerHTML=k?`Saved to your account.${was!=null&&was>s?` Your best score is still ${best} of 10.`:''}`:'Your score didn’t save. Check your internet. <button class="plain" id="again">Save again</button>';if(!k)$('#again').onclick=tell};tell()}
// The lessons before and after this one: the grade's order when it was opened from a grade page, else the book's
const order=id=>inGrade(id)?GR.ids.map(d=>A.find(t=>t.id===d)).filter(Boolean):T;
async function topic(id){const O=order(id),i=O.findIndex(t=>t.id===id),t=O[i];if(!t){location.hash='';return}
 document.title=`${t.label} ${t.title} · Counting to Calculus`;main.innerHTML='<p class="wait">Opening the lesson…</p>';
 const at=location.hash,{data:m,error:me}=await db.from('portal_materials').select('kind,title,url').eq('topic_id',id).order('pos').then(r=>r,e=>({error:e}));if(location.hash!==at||!T)return;
 if(me){main.innerHTML='<h1>We can’t open this lesson</h1><p>Check your internet, then try again.</p><button class="btn" id="again">Try again</button>';$('#again').onclick=()=>topic(id);return}
 const name=o=>o.course===t.course?o.label:full(o),vids=m.filter(x=>x.kind==='video'&&embed(x.url)),p=P[id]||{},paper=/^[a-z]+\d*-E\d/.test(id),auto=!!PRACTICE.BANK[id],set=auto&&open_(id);
 const sec=(h,k)=>{const x=m.filter(y=>k.includes(y.kind));return x.length?`${h&&`<h2>${h}</h2>`}<ul class="files">${x.map(y=>`<li><a ${y.url.startsWith('portal:')?`data-f="${esc(y.url.slice(7))}" href="#"`:`href="${esc(y.url)}"`} target="_blank" rel="noopener">${esc(y.title)}<small>${/\.pdf$/.test(y.url)?'PDF':/\.pptx$/.test(y.url)?'PowerPoint':'Open'}</small></a></li>`).join('')}</ul>`:''};
 // The text in H comes from our own textbook, through a private file only we can write.
 if(!isBook(kit(id))&&!young(kit(id))&&!H.more){H.more=1;const d=await db.storage.from('portal').download('text/science.json').then(r=>r,()=>({}));try{Object.assign(H,JSON.parse(await d.data.text()))}catch{H.more=0}if(location.hash!==at||!T)return}
 const x=H[id]||H[id.replace(/^j-/,'')],hist=x?`<h2>${course(t).area==='Science'?'History':'Math history'} and applications</h2><div class="hist"><div><h3>The story</h3>${sp(x.story)}</div><div><h3>Used today</h3>${sp(x.used)}</div></div>
 ${x.place?`<div class="world"><h3>Out in the world: ${x.place}</h3>${sp(x.ask)}<details><summary>Show the solution</summary>${sp(x.solve)}</details></div>`:''}${sec('',['summary'])}`:'';
 main.innerHTML=`${inGrade(id)?`<a href="#grade=${GR.key}">Back to ${esc(GR.g.name)}</a>`:`<a href="${isBook(K)?'#':'#c='+K}">All lessons</a>`}<h1>${esc(t.label)} ${esc(t.title)}</h1><p>${esc(course(t).title)}. ${esc(t.chapter_label)}: ${esc(t.chapter_title)}. In the book: page ${t.page}.</p>
 ${vids.map(v=>`<figure class="clip"><iframe class="film" loading="lazy" src="${embed(v.url)}" title="${esc(v.title)}" allow="fullscreen; picture-in-picture; encrypted-media" allowfullscreen referrerpolicy="strict-origin-when-cross-origin"></iframe><figcaption>${esc(v.title)}</figcaption></figure>`).join('')||(paper?'<p>Work through the whole paper on your own, with no help and no notes. Then mark it with the answers.</p>':`<div class="soon"><p>${m.some(x=>x.kind==='slides')?'The video for this topic is coming. Start with the textbook section and the slides below.':'The video and slide deck for this topic are coming. Start with the textbook section below.'}</p></div>`)}
 ${vids.length?`<label class="tick"><input type="checkbox" id="w"${p.watched?' checked':''}>I watched this lesson</label>`:''}
 ${sec(paper?'The paper':'Textbook and slides',['book','slides'])}${hist}${sec('More notes and examples',['notes','examples'])}${auto?`<h2>Practice it</h2><div class="go"><p><b>${set?set.ans.length>9&&!set.only?'Your last score is not saved yet.':`You are on question ${set.ans.length+1} of ${set.only?set.only.length*2:10}.`:'10 questions, marked as you go.'}</b> You see the working after each one. Get 9 or 10 right and this lesson is mastered.${p.score!=null?` Your best score is ${p.score} of 10.`:''}</p><a class="btn" href="#p=${id}">${set?'Continue practice':'Start practice'}</a></div>`:''}${sec(auto?'':paper?'Mark it':'Practice it',['practice','review','answers'])}${sec('Extra resources',['tool','short','link'])}<p class="msg bad" id="ferr" role="status"></p>
 ${auto?'<details class="paper"><summary>Did you practice on paper? Enter your score</summary>':'<h2>My score</h2>'}<p>${paper?'Turn your mark into a score out of 10. Divide the number you got right by the number of questions, then multiply by 10. For example, 45 right out of 50 is 9. 9 or 10 means you’re ready to move on.':'Do 10 practice questions on your own, then check the answers. Press the number you got right. 9 or 10 means you’re ready to move on.'}</p>
 <div class="score" role="group" aria-label="My score out of 10">${[...Array(11).keys()].map(n=>`<button aria-pressed="${p.score===n}" data-n="${n}">${n}</button>`).join('')}</div><p class="msg" id="said" role="status"></p>${auto?'</details>':''}
 <div class="turn">${i?`<a href="#t=${O[i-1].id}">Previous: ${esc(name(O[i-1]))}</a>`:'<span></span>'}${O[i+1]?`<a class="btn" href="#t=${O[i+1].id}">Next: ${esc(name(O[i+1]))}</a>`:''}</div>`;
 links();
 const said=$('#said'),save=async ch=>{if(await record(id,ch))return true;said.className='msg bad';said.textContent='That didn’t save. Check your internet and try again.';return false};
 if($('#w'))$('#w').onchange=async e=>{if(!await save({watched:e.target.checked}))e.target.checked=!e.target.checked};
 main.querySelector('.score').onclick=async e=>{const b=e.target.closest('[data-n]');if(!b)return;const n=+b.dataset.n;if(!await save({score:n}))return;
  main.querySelectorAll('.score button').forEach(x=>x.setAttribute('aria-pressed',x===b));said.className='msg ok';said.textContent=n>=PASS?'Saved. You’re ready for the next topic.':paper?'Saved. Go over the ones you missed, then try the paper again.':'Saved. Go over the ones you missed, then try 10 new questions.'}}
// Private files open with a link that works for six hours. A fresh one is made each time a topic opens.
async function links(){const as=[...main.querySelectorAll('[data-f]')];as.forEach(a=>a.onclick=e=>{if(a.dataset.ready!=='1'){e.preventDefault();$('#ferr').textContent='The files are still loading. Try again in a moment.'}});
 const{data,error}=await db.storage.from('portal').createSignedUrls(as.map(a=>a.dataset.f),21600).then(r=>r,e=>({error:e}));
 if(error){const f=$('#ferr');if(f&&as[0]?.isConnected)f.textContent='The files didn’t load. Check your internet and refresh the page.';return}
 as.forEach((a,i)=>{const u=data[i]?.signedUrl;if(!u)return;a.href=/\.pptx$/.test(a.dataset.f)?u+'&download=Lesson-'+a.dataset.f.split('/').pop():u;a.dataset.ready='1'});
 if(as[0]?.isConnected)$('#ferr').textContent=''}
const PUB=/^#(grade|academy|dual|[sx]=)/;
// The menu: what is shown depends on whether someone is logged in
function menu(){nav.querySelectorAll('[data-in]').forEach(a=>a.hidden=(a.dataset.in==='1')!==!!user);
 const h=location.hash,k=kit(h.slice(3)),here=/^#grade/.test(h)?'grade':/^#(academy|dual|[scdx]=)/.test(h)||/^#[tp]=/.test(h)&&!isBook(k)&&!young(k)?'academy':h==='#progress'?'progress':h==='#join'?'join':h==='#place'?'place':h==='#login'?'login':h?'':'home';
 nav.querySelectorAll('a').forEach(a=>a.dataset.p===here?a.setAttribute('aria-current','page'):a.removeAttribute('aria-current'));
 $('.brand').innerHTML=here==='academy'?'LIFE <i>Academy</i> Online':'Counting <i>to</i> Calculus'}
function open_page(){const h=location.hash;if(/^#grade/.test(h))gradePage(h.slice(7));else if(h==='#academy')academyPage();else if(h==='#dual')dualPage();else if(/^#x=/.test(h))examPage(h.slice(3));else if(/^#s=/.test(h))planPage(h.slice(3));else return false;return true}
function show(){if(resetting)return;const h=location.hash;
 if(PUB.test(h)&&!linkError){menu();open_page();scrollTo(0,0);return main.focus({preventScroll:true})}
 if(!user)return start();if(!T)return;menu();const dy=h.match(/^#d=([\w.-]+)$/)?.[1],m=h.match(/^#t=([\w.-]+)$/),w=h.match(/^#p=([\w.-]+)$/),c=h.match(/^#c=(\w+)$/)?.[1],g=(m||w)?.[1];
 if(g&&kit(g)!==K&&A.some(t=>t.id===g))use(kit(g),1);if(!g){setGrade(null);const k=c&&A.some(t=>kit(t.id)===c)?c:isBook(K)?K:kept();if(k!==K)use(k)}
 dy?dayPage(dy):m?topic(m[1]):w?practice(w[1]):h==='#progress'?progress():h==='#join'?join():h==='#place'?place():home();scrollTo(0,0);main.focus({preventScroll:true})}
async function start(){const{data:{session}}=await db.auth.getSession();
 if(resetting&&session)return door('newpass');
 if(!session){user=T=A=L=null;if(!linkError&&PUB.test(location.hash)){menu();open_page();return scrollTo(0,0)}if(location.hash==='#place'&&!linkError){menu();place();return scrollTo(0,0)}const n=linkError?['That link has expired. Log in, or ask for a new one.']:undefined;linkError=false;door(n||location.hash==='#login'||location.hash!=='#join-free'&&seen()?'login':'join',n);if(/^#(login|join-free)$/.test(location.hash))$('#account').scrollIntoView({block:'center'});else scrollTo(0,0);return}
 if(user?.id===session.user.id)return;user=session.user;T=null;menu();const pub=PUB.test(location.hash);if(pub)open_page();else main.innerHTML='<p class="wait">Opening your lessons…</p>';if(/^#(login|join-free)$/.test(location.hash))history.replaceState(null,'',location.pathname);
 try{await load();show()}catch(e){T=A=null;user=null;menu();if(PUB.test(location.hash))return;main.innerHTML='<h1>We can’t open your lessons</h1><p>Check your internet, then try again.</p><button class="btn" id="again">Try again</button>';$('#again').onclick=start}}
db.auth.onAuthStateChange(e=>{if(e==='PASSWORD_RECOVERY')resetting=true;if(['SIGNED_IN','SIGNED_OUT','PASSWORD_RECOVERY'].includes(e))setTimeout(start)});
out.onclick=async()=>{await db.auth.signOut({scope:'local'});T=A=user=L=null;P={};DONE={};K='v';drop();history.replaceState(null,'',location.pathname);start()};
addEventListener('hashchange',show);start();
