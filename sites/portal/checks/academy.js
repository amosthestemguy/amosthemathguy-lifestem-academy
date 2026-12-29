// node checks/academy.js : every course has 5 terms of 8 weeks, no week title is repeated inside a term, and ids are unique.
const A=require('../academy.js');let n=0,bad=0;const ids=new Set;
for(const s of A.SUBJECTS){if(!A.DAYS[s.id])console.log('no days',s.id,++bad);for(const c of s.courses){n++;if(ids.has(c.id))console.log('id twice',c.id,++bad);ids.add(c.id);if(c.terms.length!==5)console.log(c.id,'terms',c.terms.length,++bad);c.terms.forEach((t,i)=>{if(t.weeks.length!==8||t.weeks.some(w=>!w.trim())||new Set(t.weeks).size!==t.weeks.length||!t.name)console.log(c.id,'term',i+1,t.weeks.length,++bad)})}}
console.log(n,'courses',bad,'problems');if(process.argv[2])for(const s of A.SUBJECTS)for(const c of s.courses)c.free.forEach(f=>console.log(f[0]+'\t'+f[1]));
