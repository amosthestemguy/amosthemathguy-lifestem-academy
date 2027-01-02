// Structure check for the practice makers, and a plain-text dump of questions for an independent check.
// node checks/practice_dump.js            check every maker over many seeds
// node checks/practice_dump.js 200 4,5       only chapters 4 and 5, 200 seeds (Primary: p-4,p-5; SS review: s-0)
// node checks/practice_dump.js dump 1.4 3 print questions of lesson 1.4 for 3 seeds as JSON lines
const P=require('../practice.js');for(const x of"abcdefghi")try{require(`../practice-${x}.js`)}catch(e){if(e.code!=='MODULE_NOT_FOUND')throw e}
const txt=s=>String(s).replace(/<span class="bn">(\d)<\/span>/g,'bar$1').replace(/<\/mtd><mtd>/g,', ').replace(/<\/mtr><mtr>/g,'; ').replace(/<svg.*?aria-label="([^"]*)".*?<\/svg>/g,' [picture: $1] ').replace(/<msup>(.*?)<\/msup>/g,(m,x)=>x.replace(/(<\/m\w+>)(<mn>)(\d+<\/mn>)$/,'$1^$3')).replace(/<mfrac><mrow>(.*?)<\/mrow>(.*?)<\/mfrac>/g,' ($1)/($2) ').replace(/<mfrac>(<m\w+>)(.*?)<\/m\w+>(<m\w+>)(.*?)<\/m\w+><\/mfrac>/g,' ($2)/($4) ').replace(/<msqrt><m\w+>(.*?)<\/m\w+><\/msqrt>/g,'sqrt($1)').replace(/<mroot><m\w+>(.*?)<\/m\w+><mn>(\d+)<\/mn><\/mroot>/g,'root$2($1)').replace(/<sup>(.*?)<\/sup>/g,'^($1)').replace(/<sub>(.*?)<\/sub>/g,'_($1)').replace(/<br>/g,' / ').replace(/<[^>]+>/g,'').replace(/&lt;/g,'<').replace(/&gt;/g,'>').replace(/&nbsp;/g,' ').replace(/ +/g,' ').trim();
const key=q=>q.q+(q.o&&!q.fix?[...q.o].sort():'');
const[,,mode,only,n]=process.argv;
if(mode==='dump'){for(const id in P.BANK)if(!only||only.split(',').some(o=>o===id||o.endsWith('.')&&id.startsWith(o)))for(let i=0;i<5;i++)for(let s=0;s<(+n||2);s++){const q=P.make(id,991+s*7717,i,s%2);console.log(JSON.stringify({id,i,q:txt(q.q),a:txt(q.o||q.t?q.a:q.a),o:q.o&&q.o.map(txt),w:txt(q.w)}))}}
else{let bad=0,qs=0,last={};const N=+mode||300,fail=(id,i,m)=>{bad++;const k=id+i;last[k]=(last[k]||0)+1;if(last[k]<3)console.log(id,i,m)};
for(const id in P.BANK){if(id[0]==='j')continue;if(only&&!only.split(',').includes(id.split('.')[0]))continue;qs+=0;if(P.BANK[id].length!==5)fail(id,'-','has '+P.BANK[id].length+' makers');for(let i=0;i<5;i++){let same=0;const seen=new Set;for(let s=0;s<N;s++){qs++;const seed=s*7717+5;let q;try{q=P.make(id,seed,i,0)}catch(e){fail(id,i,e.message);continue}
 const all=[q.q,q.a,q.w,...(q.o||[])].map(String),t=all.map(txt).join(' | ');seen.add(key(q));
 if(!q.w||all.some(x=>/NaN|undefined|null|Infinity|\[object/.test(x.replace(/undefined slope|undefined\?/g,''))))fail(id,i,'broken: '+t);
 if(/\+ −|− −|\+ -|\d-\d|(^|[^\d.a-z,])1<i>|\d\.\d{7}/.test(all.slice(0,1).concat(q.o||[],q.w).join(' ').replace(/<svg.*?<\/svg>/g,'')))fail(id,i,'typing: '+t);
 if(q.o){if(!q.fix&&(q.o.length<2||q.o.length>5))fail(id,i,'choices: '+t);if(new Set(q.o.map(txt)).size!==q.o.length)fail(id,i,'same choice twice: '+t);if(!q.o.includes(q.a))fail(id,i,'answer not a choice: '+t)}
 else if(!q.t&&P.read(q.a)==null)fail(id,i,'not a number: '+t);
 if(!q.o&&!P.right(q,txt(P.show(q)).replace(/^(−?)(\d*) ?\((.*?)\)\/\((.*?)\)$/,'$1$2 $3/$4')))fail(id,i,'own answer not accepted: '+txt(P.show(q))+' | '+t);
 if(!q.o&&P.right(q,'7777777'))fail(id,i,'accepts anything');
 if(P.make(id,seed,i,0).q!==q.q)fail(id,i,'not repeatable');if(key(P.make(id,seed,i,1))===key(q))same++}
 if(same>N*.02)fail(id,i,'twin is the same '+same+' times');if(seen.size<(id[0]==="e"?5:6))fail(id,i,'only '+seen.size+' different questions')}}
console.log(Object.keys(P.BANK).filter(k=>k[0]!=='j').length+' lessons in the bank, '+qs+' questions checked, '+bad+' problems')}
