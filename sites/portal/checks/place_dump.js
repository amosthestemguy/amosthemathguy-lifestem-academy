// Writes 300 versions of every placement question as plain text. Usage: node place_dump.js questions.json
const P=require('../place.js'),S=h=>h.replace(/<svg.*?<\/svg>/g,'').replace(/<mfrac><m.>(.*?)<\/m.><mn>(.*?)<\/mn><\/mfrac>/g,'[$1/$2]').replace(/<sup>(.*?)<\/sup>/g,'^$1').replace(/<[^>]+>/g,'').replace(/&gt;/g,'>').replace(/−/g,'-');
const out=[];P.BANK.forEach((b,c)=>b[1].forEach((_,i)=>{for(let s=0;s<300;s++){const q=P.make(s*7717+13,c,i);if(q.o?!q.o.includes(q.a):P.read(q.a)==null)throw Error('unreadable '+q.l);out.push({l:q.l,q:S(q.q),a:S(q.a),o:q.o?q.o.map(S):null,raw:q.q,sv:(q.q.match(/aria-label="([^"]*)/)||[])[1]})}}));
require('fs').writeFileSync(process.argv[2],JSON.stringify(out));
// Reading typed answers
const T=[['3/4',.75],['1 3/4',1.75],['-1 1/2',-1.5],['−6',-6],['1,250',1250],['12,500,000',12500000],['0,5',.5],['$40',40],['25%',25],['x = 7',7],['.5',.5],['36 cm',36],['5/4',1.25],['abc',null],['3/0',null],['',null],['2x',null],['1/16',.0625]];
for(const[a,b]of T)if(P.read(a)!==b)throw Error(`read ${a} gave ${P.read(a)}`);
// Paths through the test
const play=(from,know,seed=99)=>{const p={seed,from,ans:[]};let g=0;for(;;){const r=P.run(p);if(!r.next)return{...r,n:p.ans.length};if(g++>60)throw Error('loop');p.ans.push(know(r.c,r.done.filter(d=>d.c===r.c).length)?r.next.a:null)}};
const A=play(1,()=>true),B=play(1,c=>c<4),C=play(0,()=>false),D=play(1,(c,i)=>i!==0),E=play(1,c=>c!==6);
const show=(k,r)=>console.log(k,r.n,'questions, start',r.start,'gaps',r.ch.filter(x=>!x.ready).map(x=>x.c),'look again',r.look.join(' '),'tested',r.ch.length);
show('all right',A);show('knows 1 to 3',B);show('new',C);show('misses first of each',D);show('misses ratios',E);
