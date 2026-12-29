// node checks/exams.js : there is a page for each of the 42 AP and 34 CLEP exams, and every link between exams, courses and dual credit goes somewhere.
const A=require('../academy.js'),E=require('../exams.js');let bad=0;const kits=new Set(A.EXAMS.flatMap(([,l])=>l.map(x=>x[1]))),n=k=>A.EXAMS.find(x=>x[0]===k)[1].length+E.list.filter(e=>e.kind===k).length;
if(n('AP')!==42||n('CLEP')!==34)console.log('count',n('AP'),n('CLEP'),++bad);if(new Set(E.list.map(e=>e.id)).size!==E.list.length)console.log('id twice',++bad);
for(const e of E.list){for(const c of e.ours)if(!A.find(c))console.log(e.id,c,++bad);if(e.units.some(u=>u.topics.length<2))console.log(e.id,'units',++bad);if(new Set(e.units.map(u=>u.name)).size!==e.units.length)console.log(e.id,'unit twice',++bad)}
for(const l of E.LETU)for(const m of l.match)if(!kits.has(m)&&!E.find(m)&&!A.find(m))console.log(l.code,m,++bad);
console.log(n('AP'),'AP',n('CLEP'),'CLEP',E.LETU.length,'dual credit',bad,'problems');if(process.argv[2])for(const e of E.list){console.log((e.kind==='AP'?'https://apstudents.collegeboard.org/courses/':'https://clep.collegeboard.org/clep-exams/')+e.page);e.free.forEach(f=>console.log('openstax '+f))}
