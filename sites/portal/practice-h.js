// Practice makers for the Early Years lessons (Pre-K and Kindergarten). A grown-up can read each question aloud.
(()=>{const{D,N,NAMES,clock}=PRACTICE.u,A=PRACTICE.add,INK='#101f4d',C={blue:'#8ec1ea',yellow:'#f5b83d',green:'#7dba63',red:'#e58a8f'},COL=Object.keys(C),NUM='zero one two three four five six seven eight nine ten'.split(' ');
const svg=(w,h,l,g)=>`<svg class="grid" viewBox="0 0 ${w} ${h}" role="img" aria-label="${l}">${g}</svg>`,st=`stroke="${INK}" stroke-width="2"`;
const SH={circle:(x,y,c,k=1)=>`<circle cx="${x}" cy="${y}" r="${16*k}" fill="${C[c]}" ${st}/>`,square:(x,y,c,k=1)=>`<rect x="${x-15*k}" y="${y-15*k}" width="${30*k}" height="${30*k}" fill="${C[c]}" ${st}/>`,triangle:(x,y,c,k=1)=>`<path d="M${x-17*k} ${y+15*k}H${x+17*k}L${x} ${y-16*k}Z" fill="${C[c]}" ${st}/>`,rectangle:(x,y,c,k=1)=>`<rect x="${x-19*k}" y="${y-10*k}" width="${38*k}" height="${20*k}" fill="${C[c]}" ${st}/>`},SN=Object.keys(SH);
// n shapes in rows of 5; the label never gives the count away
const dots=(n,c='blue',s='circle',l=`Some ${c} ${s}s to count`)=>svg(210,Math.ceil(n/5)*40+6,l,[...Array(n).keys()].map(i=>SH[s](24+i%5*40,22+(i/5|0)*40,c)).join(''));
const two=(a,ca,b,cb)=>svg(210,(Math.ceil(a/5)+Math.ceil(b/5))*40+16,`A group of ${ca} dots and a group of ${cb} dots`,[...Array(a).keys()].map(i=>SH.circle(24+i%5*40,22+(i/5|0)*40,ca)).join('')+[...Array(b).keys()].map(i=>SH.circle(24+i%5*40,32+Math.ceil(a/5)*40+(i/5|0)*40,cb)).join(''));
const row=(L,l)=>svg(Math.max(210,L.length*44+30),54,l||'A row: '+L.map(x=>x?`${x[2]&&x[2]<.8?'small ':''}${x[1]} ${x[0]}`:'what comes next?').join(', '),L.map((x,i)=>x?SH[x[0]](28+i*44,27,x[1],x[2]||1):`<text x="${28+i*44}" y="36" text-anchor="middle" font-size="28" font-weight="700" fill="${INK}">?</text>`).join(''));
const bars=(L)=>svg(230,L.length*36+8,'Bars that start at the same place: '+L.map(x=>x[1]).join(', '),L.map(([n,c],i)=>`<rect x="6" y="${8+i*36}" width="${n*22}" height="24" fill="${C[c]}" ${st}/>`).join(''));
const blk=(t,o)=>svg(230,122,'Rods of ten and small ones blocks',[...Array(t).keys()].map(i=>[...Array(10).keys()].map(j=>`<rect x="${8+i*22}" y="${6+j*11}" width="11" height="11" fill="${C.blue}" stroke="${INK}"/>`).join('')).join('')+[...Array(o).keys()].map(i=>`<rect x="${16+t*22+i%3*18}" y="${6+(i/3|0)*18}" width="11" height="11" fill="${C.yellow}" stroke="${INK}"/>`).join(''));
const CO={penny:[1,15,'#d9a37a'],nickel:[5,18,'#dfe3ec'],dime:[10,13,'#dfe3ec'],quarter:[25,21,'#dfe3ec']};
const coins=L=>{let x=4;const g=L.map(k=>{const[v,r,f]=CO[k];x+=r+2;const s=`<circle cx="${x}" cy="26" r="${r}" fill="${f}" ${st}/><text x="${x}" y="31" text-anchor="middle" font-size="13" font-weight="700" fill="${INK}">${v}¢</text>`;x+=r+4;return s}).join('');return svg(Math.max(210,x),52,'Coins: '+L.join(', '),g)};
const near=(r,n,lo,hi)=>r.mix([n-1,n+1,n-2,n+2,n+3].filter(v=>v>=lo&&v<=hi)).slice(0,2),cap=s=>s[0].toUpperCase()+s.slice(1),up=(a,b)=>[...Array(b-a+1).keys()].map(i=>a+i).join(', ');
const cnt=n=>`Touch each one: ${up(1,n)}. There ${n>1?'are':'is'} ${n}.`;
A('e-1',
r=>{const n=r(1,5),c=r.of(COL),s=r.of(['circle','square','triangle']);return{q:`How many ${s}s?${dots(n,c,s)}`,a:n,o:near(r,n,1,5),w:cnt(n)}},
r=>{const n=r(1,4);return{q:`What number comes after ${n}?`,a:n+1,o:near(r,n+1,1,5),w:`Count: ${up(1,n+1)}.`}},
r=>{const n=r(2,5),c=r.of(COL);return{q:`Count the dots. What is the last number you say?${dots(n,c)}`,a:n,o:near(r,n,1,5),w:`${cnt(n)} The last number tells how many.`}},
r=>{const n=r(2,5);return{q:`What number comes before ${n}?`,a:n-1,o:near(r,n-1,1,5),w:`Count: ${up(1,n)}. You say ${n-1} just before ${n}.`}},
r=>{const n=r(2,5),x=r.of([['apples','fruit bowl'],['books','shelf'],['cups','table'],['balls','basket']]);return{q:`${r.of(NAMES)} counts the ${x[0]} on the ${x[1]==='fruit bowl'||x[1]==='basket'?'floor':x[1]}: ${up(1,n)}. How many ${x[0]} are there?`,a:n,o:near(r,n,1,5),w:`The last number is ${n}. So there are ${n}.`}});
A('e-2',
r=>{const n=r(6,10),c=r.of(COL);return{q:`How many dots?${dots(n,c)}`,a:n,o:near(r,n,5,11),w:`The top row has 5. Count on: ${up(6,n)}. There are ${n}.`}},
r=>{const n=r(5,9);return{q:`What number comes after ${n}?`,a:n+1,o:near(r,n+1,4,11),w:`Count: ${up(5,n+1)}.`}},
r=>{const x=r.of([['bowl','oranges'],['box','toys'],['nest','eggs'],['cup','pencils'],['bag','books'],['plate','grapes'],['basket','balls'],['jar','beans'],['pot','spoons']]);return{q:`A ${x[0]} is empty. How many ${x[1]} are in the ${x[0]}?`,a:0,o:[1,10,5],w:'Empty means none. We write 0 and say zero.'}},
r=>{const n=r(4,9);return{q:`Count back. What comes next: ${n+1}, ${n}, ${n-1}?`,a:n-2,o:near(r,n-2,0,9).concat(n),w:`Go down by 1 each time. After ${n-1} comes ${n-2}.`}},
r=>{const n=r(6,9);return{q:`What number is missing? ${n-2}, ${n-1}, ___, ${n+1}`,a:n,o:near(r,n,3,10).filter(v=>v!==n-1&&v!==n+1).concat(n+3),w:`${n} comes after ${n-1}.`}});
A('e-3',
r=>{const[a,b]=r.some(2,1,5),[c,d]=r.mix(COL);return{q:`Which color has more?${two(a,c,b,d)}`,a:cap(a>b?c:d),o:[cap(a>b?d:c),'They are the same'],w:`${cap(c)} has ${a}. ${cap(d)} has ${b}. ${Math.max(a,b)} is more.`}},
r=>{const[a,b]=r.some(2,1,5),[c,d]=r.mix(COL);return{q:`Which color has fewer?${two(a,c,b,d)}`,a:cap(a<b?c:d),o:[cap(a<b?d:c),'They are the same'],w:`${cap(c)} has ${a}. ${cap(d)} has ${b}. ${Math.min(a,b)} is fewer.`}},
r=>{const[a,b]=r.some(2,1,10);return{q:`Which number is more, ${a} or ${b}?`,a:Math.max(a,b),o:[Math.min(a,b)],w:`When you count, ${Math.max(a,b)} comes after ${Math.min(a,b)}. So it is more.`}},
r=>{const p=r(2,8),s=r(0,1),h=s?p:p+r.of([-1,1]);return{q:`${p} children have ${h} hats. Does each child get a hat?`,a:h>=p?'Yes':'No',o:['Yes','No'],fix:1,w:h>=p?`${h} hats is enough for ${p} children.`:`There is 1 child with no hat.`}},
r=>{const L=r.some(3,1,10),S=[...L].sort((a,b)=>a-b),R=[...S].reverse();return{q:`Put these in order. Start with the smallest: ${L.join(', ')}`,a:S.join(', '),o:[R.join(', '),[S[1],S[0],S[2]].join(', ')],w:`Count from 1. You say ${S[0]} first, then ${S[1]}, then ${S[2]}.`}});
A('e-4',
r=>{const s=r.of(SN),c=r.of(COL);return{q:`What shape is this?${row([[s,c,1.3]],'One shape')}`,a:cap(s),o:SN.filter(x=>x!==s).map(cap),w:{circle:'It is round and has no corners.',square:'It has 4 sides, and all 4 are the same length.',triangle:'It has 3 sides and 3 corners.',rectangle:'It has 4 straight sides and 4 square corners. Two sides are long and two are short.'}[s]}},
r=>{const s=r.of(['circle','triangle','square']),n=r(1,3),L=r.mix([...Array(n).fill(s),...r.mix(SN.filter(x=>x!==s)).slice(0,2),...(n<3?[r.of(SN.filter(x=>x!==s&&!(s==='square'&&x==='rectangle')))]:[])]).map(x=>[x,r.of(COL)]);return{q:`How many ${s}s?${row(L,'A row of shapes')}`,a:n,o:[1,2,3,4].filter(v=>v!==n),w:`Point to each ${s}. There ${n>1?'are':'is'} ${n}.`}},
r=>{const s=r.of([['triangle',3],['square',4],['rectangle',4]]),z=r(0,1);return{q:`How many ${z?'sides':'corners'} has a ${s[0]}?`,a:s[1],o:[2,3,4,5].filter(v=>v!==s[1]),w:`Go around the edge and count each ${z?'straight side':'corner'}: ${up(1,s[1])}.`}},
r=>{const x=r.of([['a coin','Circle'],['a door','Rectangle'],['a plate','Circle'],['a slice of pizza','Triangle'],['a wheel','Circle'],['a sheet of paper','Rectangle'],['the face of a pyramid','Triangle']]);return{q:`What shape is ${x[0]}?`,a:x[1],o:['Circle','Triangle','Rectangle'],w:`Look at its edge. ${x[1]==='Circle'?'It is round.':x[1]==='Triangle'?'It has 3 sides.':'It has 4 sides and 4 square corners.'}`}},
r=>{const x=r.of([['4 sides that are all the same length and 4 square corners','Square'],['3 straight sides','Triangle'],['no corners and I am round','Circle'],['3 corners','Triangle'],['an edge that is round all the way','Circle'],['4 square corners and 4 equal sides','Square']]);return{q:`I have ${x[0]}. What shape am I?`,a:x[1],o:['Square','Triangle','Circle'],w:`A ${x[1].toLowerCase()} is the shape that fits.`}});
A('e-5',
r=>{const[s,t]=r.mix(SN),i=r(0,3);return{q:`Which shape does not belong?${row([0,1,2,3].map(j=>[j===i?t:s,r.of(COL)]))}`,a:cap(t),o:[cap(s)],w:`The others are ${s}s. The ${t} is different.`}},
r=>{const[s,t]=r.mix(['circle','square','triangle']),[c,d]=r.mix(COL);return{q:`What shape comes next?${row([[s,c],[t,d],[s,c],[t,d],0])}`,a:cap(s),o:[cap(t)],w:`The part that repeats is ${s}, ${t}. After a ${t} comes a ${s}.`}},
r=>{const[c,d]=r.mix(COL),k=r(0,1),B=k?[c,c,d]:[c,d,d],L=[...B,...B].slice(0,5),a=[...B,...B][5];return{q:`What color comes next?${row([...L.map(x=>['circle',x]),0])}`,a:cap(a),o:[cap(a===c?d:c)],w:`The part that repeats is ${B.join(', ')}.`}},
r=>{const x=r.of([[['cat','dog','cow','goat'],['cup','chair','hat'],'animals'],[['apple','mango','banana','orange'],['shoe','book','car'],'fruits'],[['red','blue','green','yellow'],['table','fish','spoon'],'colors'],[['shirt','hat','sock','shoe'],['egg','tree','bus'],'things to wear']]),o=r.of(x[1]),L=r.mix([...r.mix(x[0]).slice(0,3),o]);return{q:`Which one does not belong: ${L.join(', ')}?`,a:cap(o),o:L.map(cap),w:`The others are ${x[2]}.`}},
r=>{const[a,b]=r.some(2,1,5),k=r(0,1),B=k?[a,b]:[a,a,b],n=k?4:5,L=[...B,...B,...B];return{q:`What comes next? ${L.slice(0,n).join(', ')}`,a:L[n],o:[L[n]===a?b:a,Math.max(a,b)+1],w:`The part that repeats is ${B.join(', ')}.`}});
A('e-6',
r=>{const[a,b]=r.some(2,3,10),[c,d]=r.mix(COL);return{q:`Which bar is longer?${bars([[a,c],[b,d]])}`,a:cap(a>b?c:d),o:[cap(a>b?d:c)],w:`Both start at the same place. ${cap(a>b?c:d)} reaches farther.`}},
r=>{const L=r.some(3,3,10),cs=r.mix(COL).slice(0,3),i=L.indexOf(Math.min(...L));return{q:`Which bar is the shortest?${bars(L.map((n,j)=>[n,cs[j]]))}`,a:cap(cs[i]),o:cs.map(cap),w:`${cap(cs[i])} stops first.`}},
r=>{const x=r.of([['an elephant','a cat'],['a car','a shoe'],['a rock','a feather'],['a table','a spoon'],['a cow','a hen'],['a full bucket','an empty bucket'],['a bus','a bicycle']]),z=r(0,1),L=r.mix(x);return{q:`Which is ${z?'heavier':'lighter'}, ${L[0]} or ${L[1]}?`,a:cap(z?x[0]:x[1]),o:x.map(cap),w:`${cap(x[0])} is much harder to lift.`}},
r=>{const L=r.mix(NAMES).slice(0,4),i=r(0,3),O=['first','second','third','last'];return{q:`Four children wait in a line. From front to back they are ${L.join(', ')}. Who is ${O[i]}?`,a:L[i],o:L,w:i===3?`${L[3]} is at the end, so ${L[3]} is last.`:`Count from the front: ${L.slice(0,i+1).map((n,j)=>`${n} is ${O[j]}`).join(', ')}.`}},
r=>{const x=r.of([['The cat is under the chair','the chair','the cat'],['The bird is above the tree','the bird','the tree'],['The book is on top of the box','the book','the box'],['The shoes are below the shelf','the shelf','the shoes']]),z=r(0,1);return{q:`${x[0]}. Which is ${z?'higher':'lower'}?`,a:cap(z?x[1]:x[2]),o:[cap(x[1]),cap(x[2])],w:'Above and on top mean higher. Under and below mean lower.'}});
A('e-7',
r=>{const a=r(1,5),b=r(1,4);return{q:`How many dots in all?${two(a,'blue',b,'yellow')}`,a:a+b,o:near(r,a+b,1,10),w:`${a} and ${b} more make ${a+b}. ${a} + ${b} = ${a+b}`}},
r=>{const a=r(2,7),b=r(1,3);return{q:`${a} + ${b} = ?`,a:a+b,w:`Start at ${a}. Count on ${b}: ${up(a+1,a+b)}.`}},
r=>{const a=r(1,10),z=r(0,1);return{q:z?`${a} + 0 = ?`:`0 + ${a} = ?`,a,w:'Zero adds nothing. The number stays the same.'}},
r=>{const a=r(1,9);return{q:`${a} and how many more make 10?${dots(a,'green')}`,a:10-a,w:a<9?`Count on from ${a} to 10: ${up(a+1,10)}. That is ${10-a} more.`:'Count on from 9: 10. That is 1 more.'}},
r=>{const a=r(2,6),b=r(1,4),x=r.of([['birds sit in a tree','more birds come','birds'],['fish swim in a pond','more fish come','fish'],['children play','more children come','children'],['cups are on a table','more cups are put there','cups']]);return{q:`${a} ${x[0]}. ${b} ${b===1?x[1].replace('more birds come','more bird comes').replace('more fish come','more fish comes').replace('more children come','more child comes').replace('more cups are','more cup is'):x[1]}. How many ${x[2]} are there now?`,a:a+b,w:`Put them together: ${a} + ${b} = ${a+b}`}});
A('e-8',
r=>{const a=r(3,8),b=r(1,Math.min(4,a-1));return{q:`Take away ${b}. How many are left?${dots(a,'red')}`,a:a-b,o:near(r,a-b,0,10),w:`${a} take away ${b} leaves ${a-b}. ${a} − ${b} = ${a-b}`}},
r=>{const a=r(3,10),b=r(1,Math.min(3,a));return{q:`${a} − ${b} = ?`,a:a-b,w:`Start at ${a}. Count back ${b}: ${[...Array(b).keys()].map(i=>a-1-i).join(', ')}.`}},
r=>{const a=r(2,10),z=r(0,1);return z?{q:`${a} − 0 = ?`,a,w:'Take none away. Nothing changes.'}:{q:`${a} − ${a} = ?`,a:0,w:'Take them all away. None are left.'}},
r=>{const a=r(2,6),b=r(1,4);return{q:`${a} + ${b} = ${a+b}. So what is ${a+b} − ${b}?`,a:a,w:`Put in ${b}, then take the same ${b} away. The ${a} is left.`}},
r=>{const a=r(4,10),b=r(2,a-2),x=r.of([['birds sit on a wall','fly away','birds'],['apples are in a bowl','are eaten','apples'],['children play','go home','children'],['cars are parked','drive away','cars']]);return{q:`${a} ${x[0]}. ${b} ${x[1]}. How many ${x[2]} are left?`,a:a-b,w:`Take away: ${a} − ${b} = ${a-b}`}});
A('e-9',
r=>{const t=r(1,2),o=r(1,9);return{q:`What number is this?${blk(t,o)}`,a:10*t+o,o:[10*t+(o===1?3:o-1),10*t+(o===9?7:o+1),10*(3-t)+o],w:`${t} ten${t>1?'s':''} and ${o} one${o>1?'s':''} make ${10*t+o}.`}},
r=>{const n=r(10,29);return{q:`What number comes after ${n}?`,a:n+1,w:n%10===9?`After ${n} comes the next ten: ${n+1}.`:`Count on 1: ${n+1}.`}},
r=>{const t=r(1,2),o=r(1,9),z=r(0,1);return{q:`How many ${z?'tens':'ones'} are in ${10*t+o}?`,a:z?t:o,w:`${10*t+o} is ${t} ten${t>1?'s':''} and ${o} one${o>1?'s':''}.`}},
r=>{const W=['eleven','twelve','thirteen','fourteen','fifteen','sixteen','seventeen','eighteen','nineteen','twenty'],i=r(0,9);return{q:`Write ${W[i]} in digits.`,a:11+i,w:i===9?'Twenty is 2 tens: 20.':`${cap(W[i])} is 1 ten and ${i+1} one${i?'s':''}: ${11+i}.`}},
r=>{const[a,b]=r.some(2,10,30),z=r(0,1);return{q:`Which is ${z?'more':'less'}, ${a} or ${b}?`,a:z?Math.max(a,b):Math.min(a,b),o:[a,b],w:`Look at the tens first, then the ones. ${Math.max(a,b)} is more.`}});
const DAY='Sunday Monday Tuesday Wednesday Thursday Friday Saturday'.split(' '),MON='January February March April May June July August September October November December'.split(' '),oc=h=>`${h} o’clock`;
A('e-10',
r=>{const h=r(1,12),k=x=>(x+11)%12+1;return{q:`What time is it?${clock(h,0)}`,a:oc(h),o:[oc(k(h+1)),oc(k(h+6)),h===12?oc(3):oc(k(h+2))],w:`The long hand is at 12. The short hand is at ${h}.`}},
r=>{const i=r(0,6),z=r(0,1),j=(i+(z?1:6))%7;return{q:`Today is ${DAY[i]}. What day ${z?'is tomorrow':'was yesterday'}?`,a:DAY[j],o:[DAY[(i+(z?6:1))%7],DAY[(i+3)%7]],w:`${DAY[z?i:j]} comes just before ${DAY[z?j:i]}.`}},
r=>{const i=r(0,11);return{q:`What month comes after ${MON[i]}?`,a:MON[(i+1)%12],o:[MON[(i+11)%12],MON[(i+2)%12]],w:`${MON[i]}, then ${MON[(i+1)%12]}.${i===11?' A new year starts.':''}`}},
r=>{const h=r(1,11),k=x=>(x+11)%12+1;return{q:`What time is it?${clock(h,30)}`,a:`Half past ${h}`,o:[`Half past ${h+1}`,oc(h),oc(6)],w:`The long hand is at 6. That is half of the way around. The short hand is past ${h}.`}},
r=>{const h=r(1,9),n=r(1,3);return{q:`It is ${oc(h)}. What time will it be in ${n} hour${n>1?'s':''}?`,a:oc(h+n),o:[oc(h),oc(h+n+1),h>1?oc(h-1):oc(12)],w:`Count on from ${h}: ${up(h+1,h+n)}.`}});
A('e-11',
r=>{const k=r.of(Object.keys(CO)),v=CO[k][0];return{q:r(0,1)?`How many cents is a ${k}?`:`This coin is a ${k}. How many cents is it worth?${coins([k])}`,a:v,w:`It is a ${k}. A ${k} is ${v} cent${v>1?'s':''}.`}},
r=>{const[a,b]=r.mix(Object.keys(CO)),m=CO[a][0]>CO[b][0]?a:b;return{q:`Which is worth more, a ${a} or a ${b}?`,a:cap(m),o:[cap(a),cap(b)],w:`A ${a} is ${CO[a][0]}¢. A ${b} is ${CO[b][0]}¢.`}},
r=>{const z=r(0,1),n=r(2,z?3:5),k=z?'dime':'penny';return{q:`How many cents in all?${coins(Array(n).fill(k))}`,a:n*CO[k][0],w:z?`Count by tens: ${[...Array(n).keys()].map(i=>10*i+10).join(', ')}.`:`Count by ones: ${up(1,n)}.`}},
r=>{const k=r.of(['nickel','dime']),n=r(1,4),v=CO[k][0];return{q:`How many cents in all?${coins([k,...Array(n).fill('penny')])}`,a:v+n,w:`Start with the ${k}: ${v}. Count on 1 for each penny: ${up(v+1,v+n)}.`}},
r=>{const c=r(6,19),d=r(0,1),h=d?c+r(0,3):c-r(1,3);return{q:`A toy costs ${c} cents. ${r.of(NAMES)} has ${h} cents. Is that enough?`,a:h>=c?'Yes':'No',o:['Yes','No'],fix:1,w:h>=c?`${h} is ${h===c?'the same as':'more than'} ${c}.`:`${h} is less than ${c}. ${c-h} more cent${c-h>1?'s are':' is'} needed.`}});
})();
