// Counting to Calculus portal. The key below is the public one; the database rules decide what each person can read.
const db=supabase.createClient('https://nwwaavrorxzeclqlelew.supabase.co','sb_publishable_eyVFRNk3exOPTyhDrM17yw_HvFB5MRq',{auth:{flowType:'implicit'}});
const $=s=>document.querySelector(s),main=$('#main'),out=$('#out'),nav=$('#nav'),PASS=9;
const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
let H={},user=null,T=null,M={},P={},resetting=/type=recovery/.test(location.hash),linkError=/error_code=/.test(location.hash);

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
 login:{h:'Log in',b:'Log in',f:'ep',l:[['join','Create a free account'],['forgot','Forgot password?']]},
 join:{h:'Create a free account',b:'Create account',f:'ep',note:'For parents, teachers and students 13 or older. For a younger child, a parent makes the account and logs in with them.',l:[['login','I already have an account']]},
 forgot:{h:'Reset your password',b:'Email me a link',f:'e',l:[['login','Back to log in']]},
 newpass:{h:'Choose a new password',b:'Save password',f:'p',l:[]}};
function door(k,note){const F=FORMS[k];nav.hidden=true;document.title='Counting to Calculus Portal';
 main.innerHTML=`<div class="door"><div><h1>Learn mathematics from counting to calculus</h1><p>Watch each lesson with Amos Tarfa. Then open the slides, notes and practice for the same topic. It’s free.</p><p>Work through one topic at a time. Score 9 out of 10 on your own, then move on.</p></div>
 <form novalidate><h2>${F.h}</h2>${F.note?`<small>${F.note}</small>`:''}
 ${F.f.includes('e')?'<label>Email (your username)<input name="email" type="email" autocomplete="username" required></label>':''}
 ${F.f.includes('p')?`<label>Password<input name="password" type="password" autocomplete="${k==='login'?'current':'new'}-password" minlength="8" required>${k==='login'?'':'<small>At least 8 characters</small>'}</label>`:''}
 <p class="msg" role="status" hidden></p><button class="btn">${F.b}</button><div class="links">${F.l.map(([a,b])=>`<button type="button" class="plain" data-k="${a}">${b}</button>`).join('')}</div></form></div>`;
 const form=main.querySelector('form'),msg=form.querySelector('.msg'),go=form.querySelector('.btn');
 const say=(t,ok)=>{msg.textContent=t;msg.className='msg '+(ok?'ok':'bad');msg.hidden=false};
 if(note)say(...note);
 form.onclick=e=>{const b=e.target.closest('[data-k]');if(b){door(b.dataset.k);main.querySelector('input').focus()}};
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
  if(k==='forgot')return say('If that email has an account, a link is on its way.',true);
  if(k==='newpass'){resetting=false;history.replaceState(null,'',location.pathname);start()}
 }}

const ok=t=>(P[t.id]?.score??-1)>=PASS;
const embed=u=>{const m=u.match(/(?:v=|youtu\.be\/|shorts\/|embed\/)([\w-]{11})/);return m&&`https://www.youtube-nocookie.com/embed/${m[1]}?rel=0`};
async function load(){const r=await Promise.all([db.from('portal_topics').select('*').order('pos'),db.from('portal_materials').select('topic_id,kind,title,url').order('pos'),db.from('portal_progress').select('topic_id,watched,score,updated_at'),db.storage.from('portal').download('text/history.json')]);
 const bad=r.find(x=>x.error);if(bad)throw bad.error;
 T=r[0].data;M={};P={};r[1].data.forEach(m=>(M[m.topic_id]??=[]).push(m));r[2].data.forEach(p=>P[p.topic_id]=p);H=JSON.parse(await r[3].data.text())}
function nextUp(){const last=Object.values(P).sort((a,b)=>b.updated_at.localeCompare(a.updated_at))[0];
 let i=T.findIndex(t=>t.id===(last?.topic_id||'1.1'));if(last)while(i<T.length-1&&ok(T[i]))i++;return T[Math.max(i,0)]}
const state=t=>ok(t)?'<small class="done">Mastered</small>':P[t.id]?.score!=null?`<small>${P[t.id].score} of 10</small>`:P[t.id]?.watched?'<small>Watched</small>':(M[t.id]||[]).some(m=>m.kind==='video')?'<small>Video</small>':'';
const li=t=>`<li><a href="#t=${t.id}"><b>${t.id}</b><span>${esc(t.title)}</span>${state(t)}</a></li>`;
// 2 mastered, 1 started, 0 not started
const stage=t=>ok(t)?2:P[t.id]&&(P[t.id].watched||P[t.id].score!=null)?1:0;
const bar=ts=>{const n=k=>100*ts.filter(t=>stage(t)===k).length/ts.length;return`<div class="bar" aria-hidden="true"><i style="width:${n(2)}%"></i><i style="width:${n(1)}%"></i></div>`};
function progress(){document.title='My progress · Counting to Calculus';const chs=[...new Set(T.map(t=>t.chapter))],n=k=>T.filter(t=>stage(t)===k).length,x=nextUp(),whole=chs.filter(c=>T.filter(t=>t.chapter===c).every(ok)).length;
 main.innerHTML=`<h1>My progress</h1><div class="big"><b>${n(2)}</b><p>of ${T.length} topics mastered<br>${whole} of ${chs.length} chapters complete</p></div>${bar(T)}
 <div class="key"><span><i class="s2"></i>Mastered: ${n(2)}</span><span><i class="s1"></i>Started: ${n(1)}</span><span><i></i>To do: ${n(0)}</span></div>
 <p><a class="btn" href="#t=${x.id}">Continue with ${x.id}</a></p>
 ${chs.map(c=>{const ts=T.filter(t=>t.chapter===c);return`<section class="chap"><header><h2>Chapter ${c}: ${esc(ts[0].chapter_title)}</h2><small>${ts.filter(ok).length} of ${ts.length} mastered</small></header><div class="tiles">${ts.map(t=>`<a class="s${stage(t)}" href="#t=${t.id}" title="${esc(t.title)}" aria-label="${t.id} ${esc(t.title)}, ${['not started','started','mastered'][stage(t)]}">${t.id}</a>`).join('')}</div></section>`}).join('')}`}
function home(){document.title='Your lessons · Counting to Calculus';const n=nextUp(),chs=[...new Set(T.map(t=>t.chapter))],d=T.filter(ok).length;
 main.innerHTML=`<section class="next"><div><p>${Object.keys(P).length?'Continue with':'Start here'}</p><h1>${n.id} ${esc(n.title)}</h1>${bar(T)}</div><a class="btn" href="#t=${n.id}">Open lesson</a></section>
 <label class="find">Find a topic<input id="q" type="search" placeholder="fractions" autocomplete="off"></label>
 <p id="count">${d} of ${T.length} topics mastered. <a href="#progress">See my progress</a></p><div id="list"></div>`;
 const list=$('#list'),all=()=>chs.map(c=>{const x=T.filter(t=>t.chapter===c);return`<details${c===n.chapter?' open':''}><summary><b>Chapter ${c}: ${esc(x[0].chapter_title)}</b><small>${x.filter(ok).length} of ${x.length}</small></summary><ul class="topics">${x.map(li).join('')}</ul></details>`}).join('');
 list.innerHTML=all();
 $('#q').oninput=e=>{const q=e.target.value.trim().toLowerCase();if(!q)return list.innerHTML=all();const x=T.filter(t=>(t.id+' '+t.title+' '+t.chapter_title).toLowerCase().includes(q));
  list.innerHTML=x.length?`<ul class="topics">${x.map(li).join('')}</ul>`:'<p>No topic matches. Try a shorter word.</p>'}}
function topic(id){const i=T.findIndex(t=>t.id===id),t=T[i];if(!t){location.hash='';return}
 document.title=`${t.id} ${t.title} · Counting to Calculus`;const m=M[id]||[],vids=m.filter(x=>x.kind==='video'&&embed(x.url)),p=P[id]||{};
 const sec=(h,k)=>{const x=m.filter(y=>k.includes(y.kind));return x.length?`${h&&`<h2>${h}</h2>`}<ul class="files">${x.map(y=>`<li><a ${y.url.startsWith('portal:')?`data-f="${esc(y.url.slice(7))}" href="#"`:`href="${esc(y.url)}"`} target="_blank" rel="noopener">${esc(y.title)}<small>${/\.pdf$/.test(y.url)?'PDF':/\.pptx$/.test(y.url)?'PowerPoint':'Open'}</small></a></li>`).join('')}</ul>`:''};
 // The text in H comes from our own textbook, through a private file only we can write.
 const x=H[id],hist=x?`<h2>Math history and applications</h2><div class="hist"><div><h3>The story</h3>${x.story}</div><div><h3>Used today</h3>${x.used}</div></div>
 <div class="world"><h3>Out in the world: ${x.place}</h3>${x.ask}<details><summary>Show the solution</summary>${x.solve}</details></div>${sec('',['summary'])}`:'';
 main.innerHTML=`<a href="#">All lessons</a><h1>${t.id} ${esc(t.title)}</h1><p>Chapter ${t.chapter}: ${esc(t.chapter_title)}. In the book: page ${t.page}.</p>
 ${vids.map(v=>`<iframe class="film" src="${embed(v.url)}" title="${esc(v.title)}" allow="fullscreen; picture-in-picture; encrypted-media" allowfullscreen referrerpolicy="strict-origin-when-cross-origin"></iframe>`).join('')||`<div class="soon"><p>${m.some(x=>x.kind==='slides')?'The video for this topic is coming. Start with the textbook section and the slides below.':'The video and slide deck for this topic are coming. Start with the textbook section below.'}</p></div>`}
 ${vids.length?`<label class="tick"><input type="checkbox" id="w"${p.watched?' checked':''}>I watched this lesson</label>`:''}
 ${sec('Textbook and slides',['book','slides'])}${hist}${sec('More notes and examples',['notes','examples'])}${sec('Practice it',['practice','review','answers'])}${sec('Extra resources',['tool','short','link'])}<p class="msg bad" id="ferr" role="status"></p>
 <h2>My score</h2><p>Do 10 practice questions on your own, then check the answers. Press the number you got right. 9 or 10 means you’re ready to move on.</p>
 <div class="score" role="group" aria-label="My score out of 10">${[...Array(11).keys()].map(n=>`<button aria-pressed="${p.score===n}" data-n="${n}">${n}</button>`).join('')}</div><p class="msg" id="said" role="status"></p>
 <div class="turn">${i?`<a href="#t=${T[i-1].id}">Previous: ${T[i-1].id}</a>`:'<span></span>'}${T[i+1]?`<a class="btn" href="#t=${T[i+1].id}">Next: ${T[i+1].id}</a>`:''}</div>`;
 links();
 const said=$('#said'),save=async ch=>{const row={user_id:user.id,topic_id:id,watched:false,score:null,...P[id],...ch,updated_at:new Date().toISOString()};
  const{error}=await db.from('portal_progress').upsert(row).then(r=>r,e=>({error:e}));
  if(error){said.className='msg bad';said.textContent='That didn’t save. Check your internet and try again.';return false}P[id]=row;return true};
 if($('#w'))$('#w').onchange=async e=>{if(!await save({watched:e.target.checked}))e.target.checked=!e.target.checked};
 main.querySelector('.score').onclick=async e=>{const b=e.target.closest('[data-n]');if(!b)return;const n=+b.dataset.n;if(!await save({score:n}))return;
  main.querySelectorAll('.score button').forEach(x=>x.setAttribute('aria-pressed',x===b));said.className='msg ok';said.textContent=n>=PASS?'Saved. You’re ready for the next topic.':'Saved. Go over the ones you missed, then try 10 new questions.'}}
// Private files open with a link that works for six hours. A fresh one is made each time a topic opens.
async function links(){const as=[...main.querySelectorAll('[data-f]')];as.forEach(a=>a.onclick=e=>{if(a.dataset.ready!=='1'){e.preventDefault();$('#ferr').textContent='The files are still loading. Try again in a moment.'}});
 const{data,error}=await db.storage.from('portal').createSignedUrls(as.map(a=>a.dataset.f),21600).then(r=>r,e=>({error:e}));
 if(error){const f=$('#ferr');if(f&&as[0]?.isConnected)f.textContent='The files didn’t load. Check your internet and refresh the page.';return}
 as.forEach((a,i)=>{const u=data[i]?.signedUrl;if(!u)return;a.href=/\.pptx$/.test(a.dataset.f)?u+'&download=Lesson-'+a.dataset.f.split('/').pop():u;a.dataset.ready='1'});
 if(as[0]?.isConnected)$('#ferr').textContent=''}
function show(){if(!user||!T||resetting)return;nav.querySelectorAll('a').forEach(a=>{const here=location.hash==='#progress'?'progress':location.hash?'':'home';a.dataset.p===here?a.setAttribute('aria-current','page'):a.removeAttribute('aria-current')});const m=location.hash.match(/^#t=(\d+\.\d+)$/);m?topic(m[1]):location.hash==='#progress'?progress():home();scrollTo(0,0);main.focus({preventScroll:true})}
async function start(){const{data:{session}}=await db.auth.getSession();
 if(resetting&&session)return door('newpass');
 if(!session){user=T=null;const n=linkError?['That link has expired. Log in, or ask for a new one.']:undefined;linkError=false;return door('login',n)}
 if(user?.id===session.user.id)return;user=session.user;T=null;nav.hidden=false;main.innerHTML='<p class="wait">Opening your lessons…</p>';
 try{await load();show()}catch(e){T=null;user=null;main.innerHTML='<h1>We can’t open your lessons</h1><p>Check your internet, then try again.</p><button class="btn" id="again">Try again</button>';$('#again').onclick=start}}
db.auth.onAuthStateChange(e=>{if(e==='PASSWORD_RECOVERY')resetting=true;if(['SIGNED_IN','SIGNED_OUT','PASSWORD_RECOVERY'].includes(e))setTimeout(start)});
out.onclick=async()=>{await db.auth.signOut({scope:'local'});T=user=null;P={};history.replaceState(null,'',location.pathname);start()};
addEventListener('hashchange',show);start();
