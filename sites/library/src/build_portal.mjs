// Builds everything in ../data except the original practice exam. Run: node build_portal.mjs
import fs from 'fs';import vm from 'vm';import zlib from 'zlib';import path from 'path';
const here=path.dirname(new URL(import.meta.url).pathname),D=here+'/../data/',rd=f=>fs.readFileSync(here+'/'+f,'utf8'),lines=f=>rd(f).split('\n').filter(l=>l&&l[0]!=='#');
const raw=JSON.parse(zlib.gunzipSync(fs.readFileSync(here+'/raw/research.json.gz')));
const {RES,COURSES,OPENSTAX,ROADS}=vm.runInNewContext(rd('../openstax.js')+'\n'+rd('../catalog.js')+'\n;({RES,COURSES,OPENSTAX,ROADS})');
const C={};for(const l of COURSES.trim().split('\n')){const p=l.split('|');if(p.length!==8)throw Error('course line '+l);C[p[0]]={title:p[1],stage:p[2],keys:p[7].split(' ')}}
const lessons=JSON.parse(rd('../topics.json')),err=[];
// course/x, toc/x and bank/x are bundled into a few files; app.js bundle() uses the same rule
const packs={},pack=f=>{const [d,n]=f.replace('.json','').split('/');return d==='toc'?['toc',n]:d==='bank'?['bank-'+Math.floor(+n.slice(1)/10),n]:[/^ap-/.test(n)?'courses-ap':X[n].fmt?'courses-exam':'courses',n]};
const save=(f,o)=>{if(f.includes('/')){const [b,n]=pack(f);(packs[b]??={})[n]=o;return 0}
 fs.mkdirSync(path.dirname(D+f),{recursive:true});fs.writeFileSync(D+f,JSON.stringify(o));return fs.statSync(D+f).size};
const ALIAS={phys:'physics',infos:'foundations-information-systems',ent:'entrepreneurship',soc:'introduction-sociology-3e',anth:'introduction-anthropology',pols:'introduction-political-science',wh1:'world-history-volume-1',wh2:'world-history-volume-2',us:'us-history',wg:'writing-guide',phil:'introduction-philosophy',psy:'psychology-2e',life:'lifespan-development',gov:'american-government-4e',econ:'principles-economics-3e',ca:'college-algebra-2e',c2:'calculus-volume-2',cm:'contemporary-mathematics',pre:'precalculus-2e',phy:'physics',chem:'chemistry-2e',ast:'astronomy-2e',cs:'introduction-computer-science',stat:'statistics'};
const ERAS=['anc','med','ren','enl','mod'],classics={};
for(const l of lines('classics.txt')){const [k,f,a,d,t,g,p,bio,who,what,cs]=l.split('|');classics[k]={k,f,a,d,t,g,p,bio,who,what,cs:cs.split(' ')};for(const c of classics[k].cs)if(!C[c])err.push(`classic ${k}: no course ${c}`)}
const pdf=p=>{if(!p)return'';const m=p.match(/^hc(\d+)$/);if(m){const n=+m[1],odd={1:'harvardclassics01elio',2:'harvardclassics002elio',21:'harvardclassics021elio',22:'harvardclassics022elio',33:'harvardclasssics33eliouoft',34:'frenchandenglish00unknuoft'};if(n===6||n===44)return'https://archive.org/details/harvardclassics'+String(n).padStart(2,'0')+'eliouoft';const id=odd[n]||'harvardclassics'+String(n).padStart(2,'0')+'eliouoft';return`https://archive.org/download/${id}/${id}.pdf`}return`https://archive.org/download/${p}/${raw.iapdf[p]||p+'.pdf'}`};
const HC='Franklin, Woolman and Penn;Plato, Epictetus and Marcus Aurelius;Bacon, Milton’s prose and Thomas Browne;Milton’s poems;Emerson’s essays;Burns: poems and songs;Augustine’s Confessions and The Imitation of Christ;Nine Greek dramas;Cicero and Pliny the Younger;The Wealth of Nations;On the Origin of Species;Plutarch’s Lives;The Aeneid;Don Quixote, Part 1;The Pilgrim’s Progress, Donne and Herbert;The Thousand and One Nights;Aesop, Grimm and Andersen;Modern English drama;Faust and Doctor Faustus;The Divine Comedy;I Promessi Sposi;The Odyssey;Two Years Before the Mast;Burke;Mill and Carlyle;Continental drama;English essays;Essays, English and American;The Voyage of the Beagle;Scientific papers: Faraday, Helmholtz, Kelvin, Newcomb;Cellini’s autobiography;Literary and philosophical essays;Voyages and travels;French and English philosophers;Chronicle and romance;Machiavelli, More and Luther;Locke, Berkeley and Hume;Scientific papers: Harvey, Jenner, Lister, Pasteur;Famous prefaces;English poetry, Chaucer to Gray;English poetry, Collins to Fitzgerald;English poetry, Tennyson to Whitman;American historical documents;Sacred writings 1;Sacred writings 2;Elizabethan drama 1;Elizabethan drama 2;Pascal;Epic and saga;Introduction and reader’s guide;Lectures'.split(';');
const secs=s=>s[2].filter(x=>/^\d+\.\d/.test(x[0]));
function expand(str,fn){for(const p of str.split(',')){const m=p.match(/^([\d.]+)(?:-([\d.]+))?$/);if(!m)throw Error('ref '+p);if(m[1].includes('.')){const [c,a]=m[1].split('.').map(Number),b=m[2]?+m[2].split('.')[1]:a;for(let i=a;i<=b;i++)fn(c+'.'+i)}else for(let i=+m[1];i<=+(m[2]||m[1]);i++)fn(String(i))}}
function study(id,book,str){const o={l:[],k:[],g:[],c:[]};
 for(const r of str.split(' ').filter(Boolean)){
  try{let m;
   if(m=r.match(/^W(\d.*)$/)){let L=0;for(const p of m[1].split(',')){const x=p.match(/^(\d+)\.(\d+)-(\d+)$/);const [,l,a,b]=x.map(Number),T=lessons.find(t=>t.n===l);if(!T||b>T.skills.length)throw Error('worksheet '+p);o.k.push([l,a,b])}}
   else if(m=r.match(/^R\/(hc(\d+))$/))o.l.push({t:'Harvard Classics '+m[2]+': '+HC[m[2]-1],f:'Internet Archive, PDF',u:pdf(m[1])});
   else if(m=r.match(/^R\/(.+)$/)){const x=RES[m[1]];if(!x)throw Error('resource');o.l.push({t:x[1],f:x[2],u:x[3]})}
   else if(m=r.match(/^G\/(.+)$/)){if(!ERAS.includes(m[1]))throw Error('era');o.g.push(m[1])}
   else if(m=r.match(/^K\/(.+)$/)){if(!classics[m[1]])throw Error('classic');o.c.push(m[1])}
   else{const [al,ref]=r.includes('/')?r.split('/'):['',r],b=al?ALIAS[al]:book;const T=raw.toc[b];if(!T)throw Error('book '+b);const name=OPENSTAX[b][0],u=p=>`https://openstax.org/books/${b}/pages/${p}`;
    expand(ref,x=>{const [c]=x.split('.'),ch=T.find(t=>t[0].split(' ')[0]===c);if(!ch)throw Error('chapter '+x);if(x.includes('.')){const s=ch[2].find(q=>q[0].split(' ')[0]===x);if(!s)throw Error('section '+x);o.l.push({t:s[0],f:name,u:u(s[1])})}else o.l.push({t:'Chapter '+ch[0].replace(/^(\d+) /,'$1: '),f:name,u:u((secs(ch)[0]||ch)[1]),s:secs(ch).map(q=>q[0].replace(/^[\d.]+ /,''))})})}
  }catch(e){err.push(`${id}: ${r}: ${e.message}`)}}
 for(const k in o)if(!o[k].length)delete o[k];return o}
// CLEP official outlines
const short=s=>{s=s.replace(/\s+/g,' ').replace(/\s*\((e\.g\.|for example|including|such as)[^)]*\)/i,'').replace(/[.;]$/,'');if(s.length>95)s=s.split(/[:;(]/)[0].trim();if(s.length>95)s=s.slice(0,95).replace(/[ ,]+\S*$/,'');s=s.replace(/^Ability to /i,'').replace(/[ ,;]+(and|or|the|their|of|among|with|a|to)$/i,'');return s[0].toUpperCase()+s.slice(1)};
const nm=s=>s.toLowerCase().replace(/&/g,'and').replace(/[^a-z0-9]+/g,' ').trim();
function outline(id,t){const g=raw.clep[id.replace(/^clep-/,'')].g,clean=s=>nm(s.replace(/\(.*$/,'').replace(/^[\d%–-]+\s/,'').replace(/^[^a-z]*(?=[A-Z])/,''));let i=g.findIndex(x=>clean(x[0]).startsWith(nm(t.replace(/\(.*$/,''))));if(i<0)i=g.findIndex(x=>nm(x[0]).includes(nm(t)));if(i<0){err.push(`${id}: outline for ${t}`);return[]}
 if(g[i][1].length)return g[i][1].map(short);const o=[];for(let j=i+1;j<g.length&&!/%/.test(g[j][0])&&!/^(Notes|Scientific Calc|Graphing|The Essay|- )/.test(g[j][0]);j++)o.push(short(g[j][0].replace(/:$/,'')));if(!o.length)err.push(`${id}: empty outline ${t}`);return o}
const X={};
function parse(f,exam){let id,book;for(const l of lines(f)){if(l[0]==='@'){[id,book]=l.slice(1).split('|');id=id.trim();if(!C[id])err.push('no course '+id);X[id]={topics:[]};continue}
 const p=l.split('|');if(!exam&&p.length===4)p.push('');if(p.length!==(exam?4:5))err.push(`${id}: ${p.length} fields: ${l.slice(0,60)}`);const [t,...z]=p,[w,ref,sub,act,fix]=exam?z:['',...z];const o={t};if(w)o.w=w;
 if(sub==='*')o.s=outline(id,t);else if(sub)o.s=sub.split(';').map(s=>s.trim());Object.assign(o,study(id,book,ref));if(act)o.d=act;if(fix)o.p=fix.split(';;').map(q=>q.split('~').map(s=>s.trim()));X[id].topics.push(o)}}
parse('exams.txt',1);parse('units.txt',0);parse('outlines.txt',0);
// exam facts and official practice
const FMT={'ap-computer-science-principles':'A programming project you make during the year (30%), and an exam with multiple-choice questions (70%).','ap-seminar':'A team project and presentation (20%), an individual essay and presentation (35%), and a 2-hour exam with 4 questions (45%).','ap-research':'A research paper (75%), then a presentation and oral defense (25%). There is no written exam.',sat:'98 questions in 2 hours 14 minutes on screen. Reading and Writing: 54 questions in 64 minutes. Math: 44 questions in 70 minutes, with a calculator throughout.',act:'English: 50 questions in 35 minutes. Math: 45 in 50. Reading: 36 in 40. Science (40 in 40 minutes) and an essay (40 minutes) are optional. The Composite score comes from English, math and reading.','clep-calculus':'44 questions in about 90 minutes. A graphing calculator is allowed on Section 2.','clep-precalculus':'About 48 questions in about 90 minutes. A graphing calculator is allowed on Section 1.','college-algebra':'About 60 questions in 90 minutes, with a scientific calculator on screen. About half are routine and half are new situations.','history-of-the-us-2':'','ap-african-american-studies':'Multiple choice (60%), short answers (18%), a document-based question (12%), a course project (8.5%) and one question about the project (1.5%), in 2 hours 45 minutes.'};
const tm=s=>s.replace(/(\d+)\s?hrs?/,(m,h)=>h+(h==='1'?' hour':' hours')).replace(/0?(\d+)\s?mins?/,'$1 minutes');
for(const id in X){const c=C[id],e=X[id],o=[];if(!['ap','clep','test'].includes(c.stage))continue;
 if(c.stage==='ap'){const f=raw.apfmt[id],art=/-design$|ap-drawing/.test(id);
  if(art)e.fmt='No written exam. You hand in two portfolio sections: a sustained investigation (60%) and selected works (40%).';
  else e.fmt=FMT[id]||`${f.dur&&f.dur!=='~'?tm(f.dur)+' in all. ':''}`+f.sec.map((s,i)=>{const j=s[1].join(' | '),q=j.match(/(\d+) questions/i),w=j.match(/([\d.]+)% of score/i),t=j.match(/(\d+\s*hrs?(?:\s+\d+\s*mins?)?|\d+\s*mins?)/);return`Section ${i+1}: ${[q&&q[1]+' questions',t&&tm(t[1]),w&&w[1]+'%'].filter(Boolean).join(', ')}.`}).join(' ');
  if(f.date)e.date=f.date;e.src=[`Course and exam page`,'https://apcentral.collegeboard.org/courses/'+({'ap-physics-1-algebra-based':'ap-physics-1','ap-physics-2-algebra-based':'ap-physics-2','ap-world-history-modern':'ap-world-history'}[id]||id)];
  if(!art&&!/business|cyber/.test(id)){o.push(['Past exam questions, with scoring guides',e.src[1]+'/exam/past-exam-questions'])}
  o.push(['AP Classroom and course page for students','https://apstudents.collegeboard.org/courses/'+id])}
 if(c.stage==='clep'){const s=id.replace(/^clep-/,'');e.fmt=FMT[id]||raw.clep[s].fmt+'.';e.src=['Exam page and outline','https://clep.collegeboard.org/clep-exams/'+s];for(const u of raw.samples[s])o.push(['Official sample questions',u]);o.push(['All CLEP study guides and practice','https://clep.collegeboard.org/prepare-for-an-exam']);o.push(['Free CLEP prep courses at Modern States','https://modernstates.org/'])}
 if(id==='sat'){e.fmt=FMT.sat;e.src=['What’s on the SAT','https://satsuite.collegeboard.org/sat/whats-on-the-test'];o.push(['Bluebook: practice tests on screen','https://bluebook.collegeboard.org/']);for(let n=4;n<12;n++)o.push([`SAT practice test ${n} (PDF)`,`https://satsuite.collegeboard.org/media/pdf/sat-practice-test-${n}-digital.pdf`,`https://satsuite.collegeboard.org/media/pdf/sat-practice-test-${n}-answers-digital.pdf`])}
 if(id==='act'){e.fmt=FMT.act;e.src=['Preparing for the ACT','https://www.act.org/content/dam/act/unsecured/documents/Preparing-for-the-ACT.pdf'];const a='https://www.act.org/content/dam/act/';o.push(['ACT practice test 2 (PDF)',a+'unsecured/documents/ACT-Test-Prep-ACT-Practice-Test-2-Form.pdf']);for(const n of[3,4,5])o.push([`ACT practice test ${n} (PDF)`,a+`secured/documents/ACT-Test-Prep-ACT-Practice-Test-${n}-Form.pdf`]);o.push(['Answer keys and more practice','https://www.act.org/content/act/en/products-and-services/the-act/test-preparation/free-act-test-prep.html'])}
 e.o=o}
for(const id in C)if(['ap','clep','test'].includes(C[id].stage)&&!X[id])err.push('no exam map: '+id);
for(const id in C)for(const k of C[id].keys)if(!(k==='x'||k.startsWith('w:')||(k.startsWith('os:')?OPENSTAX[k.slice(3)]:RES[k])))err.push(id+': key '+k);
for(const [n,r] of ROADS)for(const i of r.split(' '))if(!C[i])err.push('road '+n+': '+i);
// great books
let era;const gb=[];for(const l of rd('greatbooks.txt').split('\n')){if(l[0]==='#'){if(ERAS.includes(l.slice(1)))era=l.slice(1);continue}if(!l)continue;const [a,d,t,g,p,s]=l.split('|');gb.push({e:era,a,d,t,g:g?+g:0,p:pdf(p),x:s==='A'?1:0})}
const cl=Object.values(classics).map(c=>({...c,g:c.g?(/^\d/.test(c.g)?'https://www.gutenberg.org/ebooks/'+c.g:c.g):'',p:pdf(c.p),bio:c.bio.startsWith('http')?c.bio:`https://mathshistory.st-andrews.ac.uk/Biographies/${c.bio}/`}));
// books to order, and the grade 5-12 program
const shelf=lines('shelf.txt').map(l=>{const [k,t,a,i,g,f,c,w,d,u]=l.split('|'),o={k:k.replace('+',''),t,a,i,g,f,c:c?c.split(' '):[],w,d};if(u)o.u=u;for(const x of o.c)if(!C[x])err.push('shelf '+k+': '+x);if(!d||!['math','sci','bio','faith','econ'].includes(f))err.push('shelf line '+k);
 if(i&&[...i].reduce((s,n,j)=>s+n*(j%2?3:1),0)%10)err.push('bad ISBN '+k);return o});
const years=lines('years.txt').map(l=>{const [g,w,c,b]=l.split('|');for(const x of c.split(' '))if(!C[x])err.push('year '+g+': '+x);for(const x of b.split(' '))if(!shelf.some(o=>o.k===x))err.push('year '+g+' book '+x);return{g:+g,w,c:c.split(' '),b:b.split(' ')}});
// degrees
const bad=/critical theory|critical race|feminis|queer|gender|sexualit|LGBT|post-?coloni|whiteness|intersectional|marxis/i,rows=raw.ocwrows.filter(r=>!r.d.includes('WGS')&&!bad.test(r.t));
const score=r=>(/SC/.test(r.n)?3:0)+[...r.f].reduce((a,f)=>a+({v:4,n:2,p:2,e:1,s:1}[f]||0),0)+((+r.y||2000)-2000)/40,miss=[],keep=new Map,ix=r=>{if(!keep.has(r))keep.set(r,keep.size);return keep.get(r)};
const deg=lines('degrees.txt').map(l=>{const [t,c,d,start,seq,why]=l.split('|').map(x=>x.trim().replace(/ +/g,' '));for(const s of start.split(' '))if(!C[s])err.push('degree '+t+': '+s);
 const core=[];for(const n of seq.split(' ')){const re=new RegExp('^'+n.replace(/\./g,'\\.')+'(SC|J|A|B|x|T|L|r)*$'),m=rows.filter(r=>r.n.split(/[ ,/]+/).some(q=>re.test(q)));if(!m.length){miss.push(n);continue}core.push(ix(m.sort((a,b)=>score(b)-score(a))[0]))}
 const all=rows.filter(r=>r.d.includes(d)).sort((a,b)=>a.n.localeCompare(b.n,'en',{numeric:true})).map(ix);return{t,c,why,start:start.split(' '),core,all}});
const courses=[...keep.keys()].map(r=>[r.n,r.t.replace(/ +/g,' ').trim(),r.s,r.y,r.f]);
// chapter lists for courses without an exam
const books=new Set;save('toc/algebra-1.json',[]);
for(const id in C)if(!X[id])for(const k of C[id].keys)if(k.startsWith('os:')&&raw.toc[k.slice(3)]?.length)books.add(k.slice(3));
for(const b of books)save(`toc/${b}.json`,raw.toc[b].map(c=>[c[0].replace(/^(\d+) /,'$1. '),(secs(c)[0]||c)[1],secs(c).map(s=>[s[0],s[1]])]));
// question bank from our worksheets
const GK={alpha:'α',beta:'β',gamma:'γ',delta:'δ',Delta:'Δ',theta:'θ',lambda:'λ',mu:'μ',pi:'π',sigma:'σ',Sigma:'Σ',omega:'ω',phi:'φ',rho:'ρ',tau:'τ',epsilon:'ε',infty:'∞',cdot:' · ',times:' × ',div:' ÷ ',pm:' ± ',le:' ≤ ',leq:' ≤ ',ge:' ≥ ',geq:' ≥ ',ne:' ≠ ',neq:' ≠ ',approx:' ≈ ',to:' → ',rightarrow:' → ',int:'∫',sum:'Σ',partial:'∂',ldots:'…',dots:'…',cdots:'…',quad:' ',qquad:' ',in:' ∈ ',circ:'°',prime:'′',nabla:'∇',cup:' ∪ ',cap:' ∩ ',Rightarrow:' ⇒ ',angle:'∠'};
function tex(s){ // small LaTeX to HTML; anything it doesn't know leaves a backslash or brace, and the question is dropped
 s=s.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');
 return s.replace(/\\\((.*?)\\\)|\\\[(.*?)\\\]/gs,(m,a,b)=>{let t=a??b;t=t.replace(/\\(left|right)\s*\./g,'').replace(/\\(left|right|displaystyle|limits|big|Big|bigl|bigr)(?![a-z])/g,'').replace(/\\[,;:! ]/g,' ').replace(/\\d?t?frac/g,'\\frac').replace(/\\(text|mathrm|mathbf|operatorname|vec)\{([^{}]*)\}/g,'$2').replace(/\\(sin|cos|tan|sec|csc|cot|arcsin|arccos|arctan|ln|log|lim|exp|sinh|cosh|max|min|det)(?![a-z])/g,' $1 ');
  t=t.replace(/\\([A-Za-z]+)/g,(x,w)=>w in GK?GK[w]:x);const one=x=>/^([\w.π∞θ]|\d+)+$/.test(x)?x:'('+x+')';
  for(let i=0;i<8;i++)t=t.replace(/\^\{([^{}]*)\}/g,'<sup>$1</sup>').replace(/_\{([^{}]*)\}/g,'<sub>$1</sub>').replace(/\\sqrt\[(\w+)\]\{([^{}]*)\}/g,'<sup>$1</sup>√($2)').replace(/\\sqrt\{([^{}]*)\}/g,(x,y)=>'√'+one(y)).replace(/\\frac\{([^{}]*)\}\{([^{}]*)\}/g,(x,y,z)=>`<span class="fr"><b>${y}</b><s>/</s><b>${z}</b></span>`).replace(/\\binom\{([^{}]*)\}\{([^{}]*)\}/g,'C($1, $2)');
  return t.replace(/\^([\w′∞°])/g,(x,c)=>c==='°'?'°':'<sup>'+c+'</sup>').replace(/_([\w∞])/g,'<sub>$1</sub>').replace(/ +/g,' ').replace(/ <su/g,'<su').trim()})}
let nq=0;for(const T of lessons){const f=here+'/../../toolsformasteringmath/data/skills/L'+String(T.n).padStart(2,'0')+'.json';if(!fs.existsSync(f))continue;const L=JSON.parse(fs.readFileSync(f)),o=T.skills.map(()=>[]);
 for(const s of L.skills)for(const p of s.practice||[]){const a=tex(String(p.problem)),b=tex(String(p.answer));if(/[\\{}]|\$[a-z]|figure|diagram|shown|sketch|draw|graph|number line|table below|above|below|part \(|previous/i.test(a+' '+b)||a.length>420||b.length>300||!b.trim())continue;o[s.n-1]?.push([a,b]);nq++}
 save('bank/L'+String(T.n).padStart(2,'0')+'.json',o)}
if(err.length){console.error(err.join('\n'));process.exit(1)}
for(const id in X)save(`course/${id}.json`,X[id]);
console.log('shelf.json',save('shelf.json',{shelf,years}),'index.json',save('index.json',Object.fromEntries(Object.entries(X).map(([k,v])=>[k,[v.topics.length,v.topics.map(t=>t.t+' '+(t.s||[]).join(' ')).join(' ')]]))),'books.json',save('books.json',{gb,cl,hc:HC.map((t,i)=>[i+1,t,pdf('hc'+(i+1))])}),'degrees.json',save('degrees.json',{courses,deg}));
console.log(Object.keys(X).length,'mapped courses,',Object.values(X).reduce((a,x)=>a+x.topics.length,0),'topics,',gb.length,'great books,',cl.length,'classics,',courses.length,'MIT courses,',books.size,'chapter lists,',nq,'bank questions. Not at MIT OCW:',miss.join(' '));
for(const b in packs)save(b+'.json',packs[b]);
