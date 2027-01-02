// The Book Room. The page holds no book: the database decides who may see a title and open a file.
const db=supabase.createClient('https://nwwaavrorxzeclqlelew.supabase.co','sb_publishable_eyVFRNk3exOPTyhDrM17yw_HvFB5MRq',{auth:{storageKey:'book-room'}});
const $=s=>document.querySelector(s),M=$('#main'),esc=s=>String(s??'').replace(/[&<>"']/g,c=>'&#'+c.charCodeAt(0)+';');
let me=null,role=null,B=[],q='';
const day=d=>new Date(d+'T12:00').toLocaleDateString('en-US',{day:'numeric',month:'short',year:'numeric'});
async function start(){
  const {data:{session}}=await db.auth.getSession();me=session?.user||null;$('#nav').hidden=!me;$('#peopleBtn').hidden=true;role=null;
  if(!me)return door();
  const {data,error}=await db.from('book_people').select('role').eq('user_id',me.id).maybeSingle();
  if(error)return fail();
  role=data?.role||null;if(!role)return waiting();
  const r=await db.from('book_files').select('*').order('grp_pos').order('course_pos').order('kind_pos');
  if(r.error)return fail();
  B=r.data;$('#peopleBtn').hidden=role!=='owner';shelf();
}
const fail=()=>{M.innerHTML='<h1>The books did not load</h1><p>Check your connection and try again.</p><button class="btn main" id="again">Try again</button>';$('#again').onclick=start};
function door(make){
  M.innerHTML=`<h1>${make?'Create your account':'Sign in to see the books'}</h1><p>Use the same email and password as the Counting to Calculus portal. ${make?'If you already have one there, sign in instead.':''}</p>
  <form id="f"><label>Email<input id="e" type="email" autocomplete="email" required></label><label>Password<input id="p" type="password" minlength="8" autocomplete="${make?'new-password':'current-password'}" required></label>
  <button class="btn main">${make?'Create account':'Sign in'}</button><p class="msg bad" id="m" role="alert"></p></form><button class="plain" id="sw">${make?'I have an account. Sign in':'I need an account'}</button>`;
  $('#sw').onclick=()=>door(!make);
  $('#f').onsubmit=async ev=>{ev.preventDefault();const b=$('#f button');b.disabled=true;$('#m').textContent='';const c={email:$('#e').value.trim(),password:$('#p').value};
    const {error}=make?await db.auth.signUp(c):await db.auth.signInWithPassword(c);b.disabled=false;
    if(error)$('#m').textContent=/already/i.test(error.message)?'That email has an account. Sign in instead.':make?'That did not work. Use a longer password and check the email.':'The email or password is not right.';else start()};
}
function waiting(){
  M.innerHTML=`<h1>You are signed in</h1><p>Your account, <b>${esc(me.email)}</b>, does not have access to the books yet. Ask Amos to add this email.</p>
  <form id="f"><label>Owner code <small>Only for the person who runs this page. It works once.</small><input id="c" autocomplete="off" required></label><button class="btn">Use the code</button><p class="msg bad" id="m" role="alert"></p></form>`;
  $('#f').onsubmit=async ev=>{ev.preventDefault();const {data}=await db.rpc('book_claim_owner',{code:$('#c').value.trim()});if(data)start();else $('#m').textContent='That code did not work.'};
}
function shelf(){
  const own=role==='owner',books=B.filter(b=>b.pdf||b.sample||b.docx),n=books.length,wd=books.filter(b=>b.docx).length;
  M.innerHTML=`<div class="top"><div><h1>${own?'Every book, newest version':'Samples shared with you'}</h1><p>${n} ${own?'books':'samples'}${own&&wd?`, ${wd} with a Word copy to edit`:''}. ${n?'Last update: '+day(books.map(b=>b.updated).sort().pop())+'.':''}</p></div><label class="find">Find a book<input id="q" type="search" value="${esc(q)}" placeholder="Try geometry, JSS 2, workbook"></label></div><nav class="jump" id="j" aria-label="Shelves"></nav><div id="s"></div>`;
  $('#q').oninput=e=>{q=e.target.value;list()};list();
}
function list(){
  const own=role==='owner',w=q.toLowerCase().split(/\s+/).filter(Boolean),hit=B.filter(b=>w.every(x=>(b.title+' '+b.course+' '+b.grp+' '+b.kind+' '+(b.note||'')).toLowerCase().includes(x)));
  const G=new Map;for(const b of hit){if(!G.has(b.grp))G.set(b.grp,new Map);const c=G.get(b.grp);if(!c.has(b.course))c.set(b.course,[]);c.get(b.course).push(b)}
  $('#j').innerHTML=[...G.keys()].map((g,i)=>`<a href="#g${i}" data-g="g${i}">${esc(g)}</a>`).join('');
  $('#s').innerHTML=hit.length?[...G].map(([g,C],i)=>`<section id="g${i}"><h2>${esc(g)}</h2>${[...C].map(([c,L])=>`<div class="course"><h3>${esc(c)}</h3><div>${L.map(b=>row(b,own)).join('')}</div></div>`).join('')}</section>`).join(''):`<p>No book matches “${esc(q)}”.</p>`;
  $('#j').querySelectorAll('a').forEach(a=>a.onclick=e=>{e.preventDefault();document.getElementById(a.dataset.g).scrollIntoView({behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth'})});
  $('#s').querySelectorAll('[data-f]').forEach(b=>b.onclick=()=>open(b));
  $('#s').querySelectorAll('[data-s]').forEach(c=>c.onchange=async()=>{const {error}=await db.from('book_files').update({shared:c.checked}).eq('id',c.dataset.s);if(error)c.checked=!c.checked;else B.find(b=>b.id===c.dataset.s).shared=c.checked});
}
function row(b,own){
  const info=[b.pages&&b.pages+' pages',b.version,own&&b.pdf&&'updated '+day(b.updated)].filter(Boolean).join(' · '),A=(f,t,d,m)=>f?`<button class="btn${m?' main':''}" data-f="${esc(f)}" ${d?`data-d="${esc(d)}"`:''} aria-label="${esc(t+': '+b.title+' '+b.kind)}">${t}</button>`:'',nm=x=>b.title.replace(/[^\w]+/g,'-')+'-'+b.kind.replace(/[^\w]+/g,'-')+x;
  const none=!b.pdf&&!b.docx&&!b.sample;
  return `<div class="book"><div><b${none?' class="none"':''}>${esc(b.kind)}</b><small>${esc(none?(b.note||'Not made yet'):[info,b.note].filter(Boolean).join('. '))}</small></div><div class="acts">${A(b.pdf,'Read','',1)}${A(b.pdf,'PDF',nm('.pdf'))}${A(b.docx,'Word',nm('.docx'))}${A(b.cover,'Cover',nm('-cover.pdf'))}${A(b.sample,own?'Sample':'Read sample','',!own)}${own&&b.sample?`<label class="share"><input type="checkbox" data-s="${esc(b.id)}" ${b.shared?'checked':''}>Share sample</label>`:''}</div></div>`;
}
async function open(b){
  const w=b.dataset.d?null:window.open('','_blank');b.disabled=true;
  const {data,error}=await db.storage.from('books').createSignedUrl(b.dataset.f,600,b.dataset.d?{download:b.dataset.d}:{});b.disabled=false;
  if(error){w?.close();alert('That file did not open. Please try again.');return}
  if(w){w.opener=null;w.location=data.signedUrl}else location.href=data.signedUrl;
}
async function people(){
  const {data}=await db.from('book_people').select('*').order('added');
  M.innerHTML=`<button class="plain" id="b">Back to the books</button><h1>People who can sign in here</h1><p>Guests see only the samples you have ticked “Share sample”. They never see a full book or a Word file.</p><ul class="people">${(data||[]).filter(p=>p.role!=='loader').map(p=>`<li><span>${esc(p.email)} <small>${p.role==='owner'?'Owner':'Guest'}</small></span>${p.role==='reader'?`<button class="btn" data-x="${p.user_id}">Remove</button>`:''}</li>`).join('')}</ul>
  <form id="f"><label>Add a guest by email<input id="e" type="email" required></label><button class="btn main">Add guest</button><p class="msg" id="m" role="status"></p></form>`;
  $('#b').onclick=shelf;M.querySelectorAll('[data-x]').forEach(x=>x.onclick=async()=>{await db.from('book_people').delete().eq('user_id',x.dataset.x);people()});
  $('#f').onsubmit=async ev=>{ev.preventDefault();const {data:r}=await db.rpc('book_invite',{person_email:$('#e').value});if(r==='added')people();else{$('#m').className='msg bad';$('#m').textContent=r==='no account'?'That person has no account yet. Send them this page and ask them to create one first.':'That did not work.'}};
}
$('#peopleBtn').onclick=people;$('#out').onclick=async()=>{await db.auth.signOut();start()};$('.brand').onclick=e=>{e.preventDefault();start()};
start();
