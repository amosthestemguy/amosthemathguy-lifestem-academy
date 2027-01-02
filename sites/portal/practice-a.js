// Practice makers for Volume 1, chapters 0 to 3. A maker returns q (question), a (answer), w (working), and maybe o (choices), h (how to write it), s (must be in lowest terms), t (text answer).
(()=>{const{gcd,lcm,D,N,P,$,fr,rt,mx,up,F,X,Y,v_,co,T,lin,quad,words,yn,NAMES,low,clock,ray,H,HS}=PRACTICE.u,A=PRACTICE.add,nm=r=>r.of(NAMES);
// ---- 0 First steps
A('0.1',
r=>{const a=r(2,9),b=r(1,9);return{q:`What number is ${a} tens and ${b} ones?`,a:10*a+b,w:`${a} tens are ${10*a}. ${10*a} + ${b} = ${10*a+b}`}},
r=>{const k=r(13,99);return{q:`Write ${words(k)} in digits.`,a:k,w:k>19?`${k-k%10} and ${k%10} make ${k}`:`${words(k)} is ${k}: 1 ten and ${k%10} ones`}},
r=>{const k=10*r(3,9)+r(0,1);return{q:`What number comes just before ${k}?`,a:k-1,w:`Count back 1 from ${k}: ${k-1}`}},
r=>{const t=r(4,8),o=[10*t+r(5,9),10*t+r(0,4),10*(t-1)+9,10*(t-2)+r(7,9)];return{q:'Which number is the greatest?',a:o[0],o,w:`Compare the tens first, then the ones. ${o[0]} is the greatest.`}},
r=>{const k=r(4,9),m=k+r(2,6),n=nm(r);return{q:`There are ${m} people in a line. ${n} is number ${k} from the front. How many people are behind ${n}?`,a:m-k,w:`${m} − ${k} = ${m-k}`}});
A('0.2',
r=>{const k=100*r(1,9)+r(1,99);return{q:`Write ${words(k)} in digits.`,a:k,w:`${k/100|0} hundred, then ${k%100}: ${k}`}},
r=>{const a=r(1,9),b=r(1,9),c=r(1,9),z=r(0,2);const v=z?[a,b,c]:[a,0,c];return{q:`${v.map((d,i)=>d*[100,10,1][i]).filter(Boolean).join(' + ')} = ?`,a:v[0]*100+v[1]*10+v[2],w:`${v[0]} in the hundreds place, ${v[1]} in the tens place, ${v[2]} in the ones place: ${v.join('')}`}},
r=>{const s=r.of([5,10,20,50,100]),a=s*r(2,4)+(s===100?0:100);return{q:`What number comes next? ${a}, ${a+s}, ${a+2*s}, …`,a:a+3*s,w:`Each step adds ${s}. ${a+2*s} + ${s} = ${a+3*s}`}},
r=>{const s=r.of([10,100]),m=r(0,1),a=m?100*r(2,8)+r(90,99):100*r(2,8)+r(0,9);return{q:`What number is ${s} ${m?'more':'less'} than ${a}?`,a:m?a+s:a-s,w:`${a} ${m?'+':'−'} ${s} = ${m?a+s:a-s}`}},
r=>{const o=r(1,4),h=r(1,9);return{q:`My hundreds digit is ${h}. My ones digit is ${o}. My tens digit is double my ones digit. What number am I?`,a:100*h+21*o-0,w:`Double ${o} is ${2*o}. The digits are ${h}, ${2*o} and ${o}.`}});
A('0.3',
r=>{const k=r(11,99);return{q:`Is ${k} odd or even?`,a:k%2?'Odd':'Even',o:['Odd','Even'],w:`Look at the last digit. ${k%10} is ${k%2?'odd':'even'}, so ${k} is ${k%2?'odd':'even'}.`}},
r=>{const e=r(0,1),k=r(100,998)*2+e,o=[0,1,2].map(i=>(r(100,998)+i*7)*2+1-e);return{q:`Which number is ${e?'odd':'even'}?`,a:N(k),o:o.map(N),w:`Only ${N(k)} ends in ${e?'1, 3, 5, 7 or 9':'0, 2, 4, 6 or 8'}.`}},
r=>{const k=r(6,24);return{q:`There are ${2*k} shoes on a shelf. How many pairs is that?`,a:k,w:`A pair is 2. ${2*k} ÷ 2 = ${k}`}},
r=>{const e=r(0,1),k=2*r(10,45)+(1-e);return{q:`What is the next ${e?'even':'odd'} number after ${k}?`,a:k+1+(e?0:1),w:e?`${k} is odd, so the next number, ${k+1}, is even.`:`${k} is odd. Add 2: ${k+2}`}},
r=>{const a=2*r(5,20),k=r(3,7);return{q:`How many even numbers are there from ${a} to ${a+2*k}? Count both ends.`,a:k+1,w:`Count in 2s: ${Array.from({length:k+1},(_,i)=>a+2*i).join(', ')}. That is ${k+1} numbers.`}});
A('0.4',
r=>{const a=r(1,9);return{q:`${a} + □ = 10. What number goes in the box?`,a:10-a,w:`10 − ${a} = ${10-a}`}},
r=>{const a=10*r(1,9)+r(0,1)*5;return{q:`${a} + □ = 100. What number goes in the box?`,a:100-a,w:`100 − ${a} = ${100-a}`}},
r=>{const a=r(12,48),b=r(13,49);return{q:`${a} + ${b} = ?`,a:a+b,w:`Tens: ${a-a%10} + ${b-b%10} = ${a+b-a%10-b%10}. Ones: ${a%10} + ${b%10} = ${a%10+b%10}. Together: ${a+b}`}},
r=>{const a=r(3,9),b=r(4,9);return{q:`Use ${a} + ${b} = ${a+b}. What is ${a+b} − ${a}?`,a:b,w:`These three numbers are a fact family, so ${a+b} − ${a} = ${b}`}},
r=>{const a=r(5,9),b=r(4,9),c=r(2,a+b-2);return{q:`${a} + ${b} = ${c} + □. What number goes in the box?`,a:a+b-c,w:`Both sides must be equal. ${a} + ${b} = ${a+b}, and ${a+b} − ${c} = ${a+b-c}`}});
A('0.5',
r=>{const a=r(3,9),b=r(2,6);return{q:`${Array(b).fill(a).join(' + ')} = ?`,a:a*b,w:`${b} groups of ${a}: ${b} × ${a} = ${a*b}`}},
r=>{const a=r(3,9),b=r(3,9);return{q:`${a} × ${b} = ?`,a:a*b,w:`${a} × ${b} = ${a*b}`}},
r=>{const a=r(6,12),b=r(6,12);return{q:`${a} × ${b} = ?`,a:a*b,w:b>9||a>9?`Split it: ${a} × ${b} = ${a} × ${b-2} + ${a} × 2 = ${a*(b-2)} + ${2*a} = ${a*b}`:`${a} × ${b} = ${a*b}`}},
r=>{const a=r(4,9),b=r(4,9);return{q:`□ × ${a} = ${a*b}. What number goes in the box?`,a:b,w:`${a*b} ÷ ${a} = ${b}`}},
r=>{const a=r(6,12),b=r(5,9),k=r.of([['chairs','rows','A hall has'],['eggs','trays','A store has'],['days','weeks',null]]);return k[2]?{q:`${k[2]} ${b} ${k[1]} with ${a} ${k[0]} in each. How many ${k[0]} is that?`,a:a*b,w:`${b} × ${a} = ${a*b}`}:{q:`How many days are in ${b} weeks?`,a:7*b,w:`A week has 7 days. ${b} × 7 = ${7*b}`}});
A('0.6',
r=>{const a=r(3,9),b=r(3,9);return{q:`${a*b} ÷ ${a} = ?`,a:b,w:`${a} × ${b} = ${a*b}, so ${a*b} ÷ ${a} = ${b}`}},
r=>{const a=r(4,9),b=r(4,9),c=nm(r);return{q:`${c} shares ${a*b} pencils equally among ${a} students. How many does each student get?`,a:b,w:`${a*b} ÷ ${a} = ${b}`}},
r=>{const a=r(4,9),b=r(3,9),k=r(1,a-1);return{q:`What is the remainder when you divide ${a*b+k} by ${a}?`,a:k,w:`${a} × ${b} = ${a*b}, and ${a*b+k} − ${a*b} = ${k}`}},
r=>{const a=r(3,8),b=r(13,48);return{q:`${a*b} ÷ ${a} = ?`,a:b,w:`Divide the tens first, then the ones. Check: ${a} × ${b} = ${a*b}`}},
r=>{const a=r(4,8),b=r(4,9),k=r(1,a-1);return{q:`${a*b+k} campers sleep in tents. Each tent holds ${a}. How many tents do they need?`,a:b+1,w:`${a*b+k} ÷ ${a} = ${b} remainder ${k}. The ${k===1?'last camper needs':`last ${k} campers need`} a tent too: ${b} + 1 = ${b+1}`}});
A('0.7',
r=>{const k=r(6,30);return{q:`What is half of ${2*k}?`,a:k,w:`${2*k} ÷ 2 = ${k}`}},
r=>{const[a,b]=r.of([[2,5],[3,4],[2,3],[3,5],[5,6],[3,8]]),k=r(3,9);return{q:`What is ${fr(a,b)} of ${b*k}?`,a:a*k,w:`${b*k} ÷ ${b} = ${k}. Then ${k} × ${a} = ${a*k}`}},
r=>{const[a,b]=r.of([[1,2],[1,3],[2,3],[1,4],[3,4],[2,5]]),k=r(2,6);return{q:`${fr(a,b)} = ${fr('□',b*k)}. What number goes in the box?`,a:a*k,w:`${b} × ${k} = ${b*k}, so ${a} × ${k} = ${a*k}`}},
r=>{const[a,b]=r.of([[2,3],[3,4],[2,5],[3,5]]),k=r(3,9);return{q:`${fr(a,b)} of a number is ${a*k}. What is the number?`,a:b*k,w:`${a*k} ÷ ${a} = ${k} for one part. ${b} parts: ${k} × ${b} = ${b*k}`}},
r=>{const k=5*r(2,12),n=nm(r);return{q:`${n} spends half of the money on a book and a quarter of it on a pen. ${$(k)} is left. How much money did ${n} start with?`,a:4*k,w:`A half and a quarter is three quarters. One quarter is left: ${$(k)}. ${k} × 4 = ${4*k}`}});
A('0.8',
r=>{const h=r(1,12),m=5*r(0,11);const t=`${h}:${String(m).padStart(2,'0')}`;return{q:`What time is it?${clock(h,m)}`,a:t,t:1,h:'Write it like 4:35.',w:`${m>30?`The short hand has passed ${h} and has not reached ${h%12+1} yet.`:`The short hand shows the hour, ${h}.`} The long hand shows ${m} minutes.`}},
r=>{const k=r(2,9),z=r(0,1);return z?{q:`How many minutes are in ${k} hours?`,a:60*k,w:`${k} × 60 = ${60*k}`}:{q:`How many days are in ${k} weeks?`,a:7*k,w:`${k} × 7 = ${7*k}`}},
r=>{const h=r(1,11),z=r.of([['quarter past',15,0],['half past',30,0],['quarter to',45,-1]]),H0=z[2]?(h===1?12:h-1):h;return{q:`Write ${z[0]} ${h} in digits.`,a:`${H0}:${z[1]}`,t:1,h:'Write it like 4:35.',w:z[2]?`A quarter to ${h} is 15 minutes before ${h}:00.`:`${z[1]} minutes after ${h}:00`}},
r=>{const h=r(1,10),m=5*r(4,11),d=5*r(6,11),e=m+d,h2=h+(e/60|0),m2=String(e%60).padStart(2,'0');return{q:`A game starts at ${h}:${m} and lasts ${d} minutes. When does it end?`,a:`${h2}:${m2}`,t:1,h:'Write it like 4:35.',w:`${m} + ${d} = ${e} minutes. ${e<60?'':`That is ${e/60|0} hour and ${e%60} minutes. `}The game ends at ${h2}:${m2}.`}},
r=>{const w=['Sunday','Monday','Tuesday','Wednesday','Thursday','Friday','Saturday'],i=r(0,6),d=7*r(1,5)+r(1,6);return{q:`Today is ${w[i]}. What day will it be in ${d} days?`,a:w[(i+d)%7],o:[w[(i+d+1)%7],w[(i+d+6)%7],w[(i+d+3)%7]],w:`${d} days is ${d/7|0} week${d>13?'s':''} and ${d%7} day${d%7>1?'s':''}. Count ${d%7} on from ${w[i]}.`}});
A('0.9',
r=>{const a=r(3,9),b=r(4,9);return{q:`One marker costs $${a}. How many dollars do ${b} markers cost?`,a:a*b,w:`${b} × ${a} = ${a*b}`}},
r=>{const a=r(3,18);return{q:`You buy a toy for $${a} and pay with a $20 bill. How many dollars do you get back?`,a:20-a,w:`20 − ${a} = ${20-a}`}},
r=>{const q=r(1,3),d=r(1,4),k=r(1,4),p=r(1,4);return{q:`How many cents are ${q} quarter${q>1?'s':''}, ${d} dime${d>1?'s':''}, ${k} nickel${k>1?'s':''} and ${p} penn${p>1?'ies':'y'}?`,a:25*q+10*d+5*k+p,w:`${25*q} + ${10*d} + ${5*k} + ${p} = ${25*q+10*d+5*k+p}`}},
r=>{const a=r(2,30),b=5*r(1,19),s=b<10?'0'+b:b;return{q:`How many cents are in $${a}.${s}?`,a:100*a+b,w:`${a} × 100 = ${N(100*a)}. ${N(100*a)} + ${b} = ${N(100*a+b)}`}},
r=>{const a=50*r(3,9),b=r(2,3),p=a*b<=1000?1000:2000;return{q:`${nm(r)} buys ${b} notebooks at ₦${a} each and pays ₦${N(p)}. How many naira is the change?`,a:p-a*b,w:`${b} × ${a} = ${N(a*b)}. ${N(p)} − ${N(a*b)} = ${N(p-a*b)}`}});
// ---- 1 Whole numbers
const PL=['ones','tens','hundreds','thousands','ten thousands','hundred thousands'];
A('1.1',
r=>{const d=r.some(5,1,9),i=r(0,3),k=+d.join('');return{q:`What is the ${d[i]} worth in ${N(k)}?`,a:d[i]*10**(4-i),w:`The ${d[i]} is in the ${PL[4-i]} place, so it is worth ${N(d[i]*10**(4-i))}.`}},
r=>{const k=r(2,98)*1000+r.of([r(1,9),r(10,99),r(101,999)]);return{q:`Write ${words(k)} in digits.`,a:k,w:`${k/1000|0} thousand, then ${k%1000} in the last three places: ${N(k)}`}},
r=>{const a=r(1,9),b=r(1,9),c=r(1,9),z=r.of([[4,2,0],[4,3,1],[5,2,1],[5,3,0]]),s=[a,b,c].map((d,i)=>d*10**z[i]);return{q:`${s.map(N).join(' + ')} = ?`,a:s[0]+s[1]+s[2],w:`Put each digit in its place. Use 0 for the empty places: ${N(s[0]+s[1]+s[2])}`}},
r=>{const h=r(1,8)*100000,a=r(1,4)*100,b=r(1,8)*10,v=[h+a*10+b,h+a+b*10,h+a,h+b];const m=Math.max(...v);return{q:'Which number is the greatest?',a:N(m),o:v.map(N),w:`Line up the places and compare from the left. ${N(m)} is the greatest.`}},
r=>{const k=r(1001,9994),p=r.of([10,100,1000]);return{q:`Round ${N(k)} to the nearest ${['ten','hundred','thousand'][Math.log10(p)-1]}.`,a:Math.floor(k/p+.5)*p,w:`Look at the digit to the right of the ${['tens','hundreds','thousands'][Math.log10(p)-1]} place: ${Math.floor(k/(p/10))%10}. ${Math.floor(k/(p/10))%10>4?'It is 5 or more, so round up.':'It is less than 5, so round down.'}`}});
A('1.2',
r=>{const a=r(121,544),b=r(121,444);return{q:`${a} + ${b} = ?`,a:a+b,w:`Add the ones, then the tens, then the hundreds: ${a+b}`}},
r=>{const a=r(1208,7890),b=r(1108,2099);return{q:`${N(a)} + ${N(b)} = ?`,a:a+b,w:`Line up the places and carry when a column makes 10 or more: ${N(a+b)}`}},
r=>{const b=r(1358,4889),a=b+r(1109,4666);return{q:`${N(a)} − ${N(b)} = ?`,a:a-b,w:`Borrow from the next place when you need to. Check: ${N(a-b)} + ${N(b)} = ${N(a)}`}},
r=>{const a=1000*r(4,9)+r(0,5),b=r(1236,2987);return{q:`${N(a)} − ${N(b)} = ?`,a:a-b,w:`Borrow across the zeros. Check: ${N(a-b)} + ${N(b)} = ${N(a)}`}},
r=>{const a=r(6,18),b=r(12,24),p=100;return{q:`You have $${p}. You buy a shirt for $${a+10} and a bag for $${b}. How many dollars do you have left?`,a:p-a-10-b,w:`${a+10} + ${b} = ${a+10+b}. ${p} − ${a+10+b} = ${p-a-10-b}`}});
A('1.3',
r=>{const a=r(34,98),b=r(3,9);return{q:`${a} × ${b} = ?`,a:a*b,w:`${b} × ${a-a%10} = ${b*(a-a%10)} and ${b} × ${a%10} = ${b*(a%10)}. Together: ${a*b}`}},
r=>{const a=r(23,89),b=r(12,68);return{q:`${a} × ${b} = ?`,a:a*b,w:`${a} × ${b%10} = ${a*(b%10)}. ${a} × ${b-b%10} = ${N(a*(b-b%10))}. Add: ${N(a*b)}`}},
r=>{const d=r(3,9),k=r(102,609);return{q:`${N(d*k)} ÷ ${d} = ?`,a:k,w:`Divide one place at a time. Check: ${k} × ${d} = ${N(d*k)}`}},
r=>{const d=r(4,9),k=r(23,148),m=r(1,d-1);return{q:`What is the remainder when you divide ${N(d*k+m)} by ${d}?`,a:m,w:`${d} × ${k} = ${N(d*k)}. ${N(d*k+m)} − ${N(d*k)} = ${m}`}},
r=>{const d=r(12,28),k=r(103,309);return{q:`${N(d*k)} ÷ ${d} = ?`,a:k,w:`Divide, multiply, subtract, bring down. Check: ${k} × ${d} = ${N(d*k)}`}});
const fac=k=>{const o=[];for(let p=2;p*p<=k;p++)while(k%p===0){o.push(p);k/=p}if(k>1)o.push(k);return o},pf=k=>{const f=fac(k),s=[...new Set(f)];return s.map(p=>{const e=f.filter(x=>x===p).length;return p+(e>1?up(e):'')}).join(' × ')},isp=k=>k>1&&fac(k).length===1,PR=[11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97],CP=[21,27,33,39,49,51,57,63,69,77,81,87,91,93,99];
A('1.4',
r=>{const p=r.of(PR);return{q:'Which number is prime?',a:p,o:r.mix(CP).slice(0,3),w:`Only 1 and ${p} divide ${p}. The others can be divided by 3 or 7.`}},
r=>{const k=r.of([12,16,18,20,24,28,30,32,36,40,42,45,50]);let n=0;for(let i=1;i<=k;i++)n+=k%i===0;return{q:`How many factors does ${k} have? Count 1 and ${k}.`,a:n,w:`List them in pairs: ${[...Array(k+1).keys()].filter(i=>i&&k%i===0).join(', ')}`}},
r=>{const k=r.of([36,40,48,54,56,60,72,75,80,84,90,100,108,120,126,140]),alt=[k/2,k*2,k*3,k+4].map(pf);return{q:`What is the prime factorization of ${k}?`,a:pf(k),o:alt.filter(x=>x!==pf(k)).slice(0,3),w:`Divide by primes until you reach 1: ${fac(k).join(' × ')} = ${k}`}},
r=>{const[a,b]=r.of([[2,3],[3,4],[3,5],[2,5],[4,5],[5,6]]),g=r(4,15);return{q:`What is the greatest common factor (GCF) of ${a*g} and ${b*g}?`,a:g,w:`${a*g} = ${pf(a*g)} and ${b*g} = ${pf(b*g)}. Multiply the primes they share: ${g}`}},
r=>{const[a,b]=r.of([[2,3],[3,4],[3,5],[2,5],[4,5]]),g=r(2,6);return{q:`What is the least common multiple (LCM) of ${a*g} and ${b*g}?`,a:a*b*g,w:`${a*g} = ${pf(a*g)} and ${b*g} = ${pf(b*g)}. Take each prime the most times it appears: ${a*b*g}`}});
A('1.5',
r=>{const a=r(3,15),b=r(2,9),c=r(2,9);return{q:`${a} + ${b} × ${c} = ?`,a:a+b*c,w:`Multiply first: ${b} × ${c} = ${b*c}. Then ${a} + ${b*c} = ${a+b*c}`}},
r=>{const b=r(2,4),c=r(3,5),a=b*c+r(5,20),d=r(2,9);return{q:`${a} − ${b} × ${c} + ${d} = ?`,a:a-b*c+d,w:`${b} × ${c} = ${b*c}. Then work left to right: ${a} − ${b*c} + ${d} = ${a-b*c+d}`}},
r=>{const a=r(2,6),b=r(2,7),c=r(1,8),d=r(3,12);return{q:`${d} + ${a}(${b} + ${c}) = ?`,a:d+a*(b+c),w:`Parentheses first: ${b+c}. Then ${a} × ${b+c} = ${a*(b+c)}. Then add ${d}.`}},
r=>{const a=r(2,6),b=r(2,5),c=r(1,9);return{q:`${a}${up(2)} × ${b} − ${c} = ?`,a:a*a*b-c,w:`Exponent first: ${a*a}. Then ${a*a} × ${b} = ${a*a*b}. Then ${a*a*b} − ${c} = ${a*a*b-c}`}},
r=>{const a=r(4,9),b=r(1,3),c=r.of([2,4]),d=r(2,6),v=(a-b)**2*c*2/4;return Number.isInteger(v)?{q:`${d} + ${2*c}(${a} − ${b})${up(2)} ÷ 4 = ?`,a:d+v,w:`${a} − ${b} = ${a-b}. Square it: ${(a-b)**2}. Then ${2*c} × ${(a-b)**2} ÷ 4 = ${v}. Add ${d}: ${d+v}`}:null});
A('1.6',
r=>{const x=r(4,19),a=r(5,24);return{q:`Solve ${X} + ${a} = ${x+a}. What is ${X}?`,a:x,w:`Subtract ${a} from both sides: ${X} = ${x+a} − ${a} = ${x}`}},
r=>{const x=r(20,60),a=r(5,19);return{q:`Solve ${X} − ${a} = ${x-a}. What is ${X}?`,a:x,w:`Add ${a} to both sides: ${X} = ${x-a} + ${a} = ${x}`}},
r=>{const x=r(14,58),a=r(17,49);return{q:`Solve ${x+a} = ${v_('a')} + ${a}. What is ${v_('a')}?`,a:x,w:`Subtract ${a} from both sides: ${x+a} − ${a} = ${x}`}},
r=>{const x=r(8,40),a=r(5,20),b=r(3,x+a-2);return{q:`Solve ${X} + ${a} = ${b} + ${x+a-b}. What is ${X}?`,a:x,w:`Add the right side first: ${x+a}. Then subtract ${a}: ${x}`}},
r=>{const w=r(28,45),b=50,n=nm(r);return{q:`${n}’s suitcase can weigh ${b} pounds. It weighs ${w} pounds now. Solve ${w} + ${X} = ${b} to find how many more pounds ${n} can pack.`,a:b-w,w:`Subtract ${w} from both sides: ${b} − ${w} = ${b-w}`}});
A('1.7',
r=>{const a=r(3,9),x=r(4,12);return{q:`Solve ${a}${X} = ${a*x}. What is ${X}?`,a:x,w:`Divide both sides by ${a}: ${a*x} ÷ ${a} = ${x}`}},
r=>{const a=r(3,12),x=r(3,15);return{q:`Solve ${fr('x',a)} = ${x}. What is ${X}?`,a:a*x,w:`Multiply both sides by ${a}: ${x} × ${a} = ${a*x}`}},
r=>{const a=r(12,19),x=r(12,29);return{q:`Solve ${a}${X} = ${a*x}. What is ${X}?`,a:x,w:`Divide both sides by ${a}: ${a*x} ÷ ${a} = ${x}`}},
r=>{const a=r(3,8),b=r(2,9),x=b*r(2,5);return{q:`Solve ${a}${X} = ${b} × ${a*x/b}. What is ${X}?`,a:x,w:`Multiply the right side: ${b} × ${a*x/b} = ${a*x}. Then divide by ${a}: ${x}`}},
r=>{const a=r(4,9),x=r(12,35);return{q:`${a} tickets cost $${a*x}. Each ticket costs the same. How many dollars is one ticket?`,a:x,w:`${a}${X} = ${a*x}. Divide both sides by ${a}: ${X} = ${x}`}});
const srt=v=>[...v].sort((a,b)=>a-b),sum=v=>v.reduce((a,b)=>a+b,0);
A('1.8',
r=>{let v;do v=r.some(5,4,20);while(sum(v)%5);return{q:`Find the mean of ${v.join(', ')}.`,a:sum(v)/5,w:`Add them: ${sum(v)}. There are 5 numbers. ${sum(v)} ÷ 5 = ${sum(v)/5}`}},
r=>{const v=r.some(5,3,40),s=srt(v);return{q:`Find the median of ${v.join(', ')}.`,a:s[2],w:`Put them in order: ${s.join(', ')}. The middle one is ${s[2]}.`}},
r=>{const v=r.some(4,2,30),z=r(0,1),m=v[1],w=r.mix([...v,m]);return z?{q:`Find the mode of ${w.join(', ')}.`,a:m,w:`${m} appears twice. The others appear once.`}:{q:`Find the range of ${v.join(', ')}.`,a:Math.max(...v)-Math.min(...v),w:`Largest − smallest: ${Math.max(...v)} − ${Math.min(...v)}`}},
r=>{const v=r.some(6,3,40),s=srt(v);return{q:`Find the median of ${v.join(', ')}.`,a:(s[2]+s[3])/2,w:`In order: ${s.join(', ')}. There are two middle numbers, ${s[2]} and ${s[3]}. Halfway between them is ${(s[2]+s[3])/2}.`}},
r=>{const m=r(9,20),a=r(m-6,m-1),b=r(m-2,m+4);return{q:`The mean of three numbers is ${m}. Two of them are ${a} and ${b}. What is the third?`,a:3*m-a-b,w:`The total is 3 × ${m} = ${3*m}. ${3*m} − ${a} − ${b} = ${3*m-a-b}`}});
const nd=['ten','hundred','thousand'],rd=(k,p)=>Math.floor(k/p+.5)*p;
A('1.9',
r=>{const k=r(11,99);return{q:`Round ${k} to the nearest ten.`,a:rd(k,10),w:`The ones digit is ${k%10}. ${k%10>4?'It is 5 or more, so round up.':'It is less than 5, so round down.'}`}},
r=>{const i=r(1,2),k=i>1?r(2100,98900):r(120,9940);return{q:`Round ${N(k)} to the nearest ${nd[i]}.`,a:rd(k,10**(i+1)),w:`Look at the ${['ones','tens','hundreds'][i]} digit: ${Math.floor(k/10**i)%10}. ${Math.floor(k/10**i)%10>4?'It is 5 or more, so round up':'It is less than 5, so round down'}: ${N(rd(k,10**(i+1)))}`}},
r=>{const p=r(1,2),k=r(10**(p+1)*2,10**(p+1)*20),v=k/10**(p+1);return{q:`Round ${v.toFixed(p+1)} to ${p} decimal place${p>1?'s':''}.`,a:D(rd(k,10)/10**(p+1)),w:`Look at the next digit: ${k%10}. ${k%10>4?'Round up.':'Round down.'}`}},
r=>{const a=r(2,8)*10+r.of([-2,-1,1,2]),b=r(3,9)*10+r.of([-2,-1,1,2]);return{q:`Round each number to the nearest ten to estimate ${a} × ${b}.`,a:rd(a,10)*rd(b,10),w:`${rd(a,10)} × ${rd(b,10)} = ${N(rd(a,10)*rd(b,10))}`}},
r=>{const k=10*r(12,98),z=r(0,1);return{q:`A whole number is ${k} to the nearest ten. What is the ${z?'greatest':'smallest'} number it can be?`,a:z?k+4:k-5,w:`The numbers from ${k-5} to ${k+4} all round to ${k}.`}});
const rom=k=>{let o='';for(const[v,s]of[[1000,'M'],[900,'CM'],[500,'D'],[400,'CD'],[100,'C'],[90,'XC'],[50,'L'],[40,'XL'],[10,'X'],[9,'IX'],[5,'V'],[4,'IV'],[1,'I']])while(k>=v){o+=s;k-=v}return o};
const rw=k=>String(k).split('').map((d,i,a)=>+d*10**(a.length-1-i)).filter(Boolean).map(v=>`${N(v)} = ${rom(v)}`).join(', ');
A('1.10',
r=>{const k=r(3,29);return{q:`What number is ${rom(k)}?`,a:k,w:rw(k)}},
r=>{const k=r(11,39);return{q:`Write ${k} in Roman numerals.`,a:rom(k),t:1,h:'Use the letters I, V, X, L, C, D and M.',w:rw(k)}},
r=>{const k=r(41,399);return{q:`What number is ${rom(k)}?`,a:k,w:rw(k)}},
r=>{const k=r.of([40,90,400,900])+r(1,39);return{q:`Write ${k} in Roman numerals.`,a:rom(k),t:1,h:'Use the letters I, V, X, L, C, D and M.',w:rw(k)}},
r=>{const k=r(1700,2027);return{q:`A clock tower shows the year ${rom(k)}. What year is that?`,a:k,d:String(k),w:rw(k)}});
const ds=k=>[...String(k)].reduce((a,b)=>a+ +b,0);
A('1.11',
r=>{const d=r.of([2,5,10]),k=r(101,999)*r.of([1,d]);return{q:`Can you divide ${N(k)} by ${d} with no remainder?`,...yn(k%d===0),w:`Look at the last digit, ${k%10}. ${d===2?'It must be even.':d===5?'It must be 0 or 5.':'It must be 0.'}`}},
r=>{const d=r.of([3,9]),k=d*r(35,900)+r.of([0,0,1,2]);return{q:`Can you divide ${N(k)} by ${d} with no remainder?`,...yn(k%d===0),w:`Add the digits: ${ds(k)}. ${ds(k)%d?`${ds(k)} is not in the ${d} times table.`:`${ds(k)} is in the ${d} times table.`}`}},
r=>{const d=r.of([4,6]),k=d*r(41,400),o=[k+1,k+3,k+(d===4?2:4)];return{q:`Which number can you divide by ${d} with no remainder?`,a:N(k),o:o.map(N),w:d===4?`The last two digits, ${String(k).slice(-2)}, must divide by 4.`:`${N(k)} is even, and its digits add to ${ds(k)}, which is in the 3 times table.`}},
r=>{const a=r(1,9),b=r(1,9),z=r.of([3,9]);let m=0;while((a+b+m)%z||m===0)m++;return{q:`What is the smallest digit, not 0, that makes ${a}${b}□ divide by ${z} with no remainder?`,a:m,w:`${a} + ${b} = ${a+b}. ${a+b} + ${m} = ${a+b+m}, which is in the ${z} times table.`}},
r=>{const k=30*r(1,13),s=ds(k),h=k/100|0;return{q:`I am between ${100*h} and ${100*h+100}. You can divide me by 2, 3 and 5. My digits add to ${s}. What number am I?`,a:k,w:`2 and 5 mean I end in 0.${h?` I start with ${h}.`:''} So my tens digit is ${s-h}: ${k}`}});
A('1.12',
r=>{const[a,b]=r.of([[4,6],[6,8],[8,12],[6,9],[10,15],[9,12],[4,10],[12,15]]);return{q:`One tap drips every ${a} seconds. Another drips every ${b} seconds. They drip together now. After how many seconds do they next drip together?`,a:lcm(a,b),w:`Find the LCM of ${a} and ${b}: ${lcm(a,b)}`}},
r=>{const[a,b]=r.of([[2,3],[3,4],[3,5],[5,7],[4,7]]),g=r(4,12);return{q:`${a*g} boys and ${b*g} girls make as many teams as they can. Every team is the same. How many teams are there?`,a:g,w:`Find the GCF of ${a*g} and ${b*g}: ${g}. Each team has ${a} boys and ${b} girls.`}},
r=>{const[a,b]=r.of([[6,8],[8,12],[9,12],[6,9],[10,12],[4,6]]),l=lcm(a,b),h=r(7,11);return{q:`Two bells ring every ${a} minutes and every ${b} minutes. They ring together at ${h}:00. When do they next ring together?`,a:l===60?`${h+1}:00`:`${h}:${l}`,t:1,h:'Write it like 10:36.',w:`The LCM of ${a} and ${b} is ${l}, so ${l} minutes later.`}},
r=>{const[a,b]=r.of([[3,2],[5,3],[7,5],[4,3],[5,4]]),g=r(6,15);return{q:`A tray is ${a*g} inches by ${b*g} inches. It is covered with equal square tiles, as big as possible. How many inches long is the side of a tile?`,a:g,w:`Find the GCF of ${a*g} and ${b*g}: ${g}`}},
r=>{const[a,b]=r.of([[6,8],[4,6],[6,9],[8,10],[5,6]]),k=r(1,3);return{q:`You count some beads in groups of ${a}, then in groups of ${b}. Each time ${k} ${k>1?'are':'is'} left over. There are more than ${k}. What is the smallest number of beads there can be?`,a:lcm(a,b)+k,w:`The LCM of ${a} and ${b} is ${lcm(a,b)}. Then add the ${k} left over: ${lcm(a,b)+k}`}});
A('1.13',
r=>{const a=r(3,9),b=r(4,9);const z=r.of([[`How many groups of ${a} can you make from ${a*b}?`,'Divide'],[`${b} boxes hold ${a} toys each. How many toys are there?`,'Multiply'],[`${a*b} birds sit in a tree. ${a} fly away. How many are left?`,'Subtract'],[`You have ${a*b} stamps and get ${b} more. How many do you have now?`,'Add']]);return{q:`What do you do to answer this? “${z[0]}”`,a:z[1],o:['Add','Subtract','Multiply','Divide'],w:z[1]==='Divide'?`Making equal groups: ${a*b} ÷ ${a} = ${b}`:z[1]==='Multiply'?`Equal groups put together: ${b} × ${a} = ${a*b}`:z[1]==='Subtract'?`Taking away: ${a*b} − ${a} = ${a*b-a}`:`Putting together: ${a*b} + ${b} = ${a*b+b}`}},
r=>{const a=r(15,30),b=r(4,9),c=r(3,9);return{q:`${a} people are on a bus. ${b} get off and ${c} get on. How many are on the bus now?`,a:a-b+c,w:`${a} − ${b} = ${a-b}. ${a-b} + ${c} = ${a-b+c}`}},
r=>{const a=r(3,6),b=r(3,5);return{q:`You have ${a} shirts and ${b} pairs of pants. How many different outfits can you make?`,a:a*b,w:`Each shirt goes with ${b} pairs of pants: ${a} × ${b} = ${a*b}`}},
r=>{const c=r(3,6),k=r(4,9),b=r(3,8);return{q:`A bag has ${c*k+b} oranges. ${b} are bad. ${c} children share the rest equally. How many does each child get?`,a:k,w:`${c*k+b} − ${b} = ${c*k}. ${c*k} ÷ ${c} = ${k}`}},
r=>{const b=r(2,5),n=r.of([10,12]),p=r(5,8),c=10*r(2,4);return{q:`A store buys ${b} boxes of caps at $${c} a box. Each box has ${n} caps. The store sells every cap for $${p}. How many dollars does it make after paying for the boxes?`,a:b*n*p-b*c,w:`Caps: ${b} × ${n} = ${b*n}. Sales: ${b*n} × ${p} = ${b*n*p}. Cost: ${b} × ${c} = ${b*c}. ${b*n*p} − ${b*c} = ${b*n*p-b*c}`}});
A('1.14',
r=>{const a=r(5,15);return{q:`${a}${up(2)} = ?`,a:a*a,w:`${a} × ${a} = ${a*a}`}},
r=>{const a=r(4,15);return{q:`${rt(a*a)} = ?`,a,w:`${a} × ${a} = ${a*a}`}},
r=>{const a=r(2,6),z=r(0,1);return z?{q:`${a}${up(3)} = ?`,a:a**3,w:`${a} × ${a} × ${a} = ${a**3}`}:{q:`${rt(a**3,3)} = ?`,a,w:`${a} × ${a} × ${a} = ${a**3}`}},
r=>{const[a,b]=r.of([[2,3],[3,4],[3,5],[5,6],[4,7],[2,9]]),z=r(0,1);return z?{q:`(${fr(a,b)})${up(2)} = ?`,a:`${a*a}/${b*b}`,h:H,w:`Square the top and the bottom: ${a} × ${a} = ${a*a} and ${b} × ${b} = ${b*b}`}:{q:`${rt(a*a+'/'+b*b)} = ?`,a:`${a}/${b}`,h:H,w:`Take the root of the top and the bottom: ${rt(a*a)} = ${a} and ${rt(b*b)} = ${b}`}},
r=>{const s=5*r(3,12),c=r(3,9);return{q:`A square field has an area of ${N(s*s)} square meters. A fence costs $${c} a meter. How many dollars does a fence all the way around cost?`,a:4*s*c,w:`Side: ${rt(N(s*s))} = ${s} m. Around: 4 × ${s} = ${4*s} m. Cost: ${4*s} × ${c} = ${N(4*s*c)}`}});
// ---- 2 The integers
A('2.1',
r=>{const a=r.nz(-40,40);return{q:`|${N(a)}| = ?`,a:Math.abs(a),w:`${N(a)} is ${Math.abs(a)} steps from 0.`}},
r=>{const a=r.nz(-40,40);return{q:`What is the opposite of ${N(a)}?`,a:-a,w:`It is the same distance from 0, on the other side: ${N(-a)}`}},
r=>{const v=r.some(4,-20,-1),m=Math.max(...v);return{q:'Which integer is the greatest?',a:N(m),o:v.map(N),w:`${N(m)} is the farthest to the right on the number line.`}},
r=>{const v=r.some(4,-15,12),s=srt(v),o=[[...s].reverse(),srt(v.map(Math.abs)).map(a=>v.includes(-a)&&!v.includes(a)?-a:a),[s[1],s[0],s[2],s[3]]];return{q:`Which list goes from least to greatest?`,a:s.map(N).join(', '),o:o.map(l=>l.map(N).join(', ')).concat([[s[0],s[2],s[1],s[3]].map(N).join(', ')]).slice(0,4),w:'Start with the integer farthest to the left on the number line.'}},
r=>{const a=-r(5,20),b=-r(2,12);return{q:`|${N(a)}| − |${N(b)}| = ?`,a:-a+b,w:`|${N(a)}| = ${-a} and |${N(b)}| = ${-b}. ${-a} − ${-b} = ${N(-a+b)}`}});
const why=(a,b)=>a*b>0?`Same signs: add ${Math.abs(a)} and ${Math.abs(b)}, keep the sign: ${N(a+b)}`:`Different signs: subtract the sizes, and keep the sign of the bigger size: ${N(a+b)}`;
A('2.2',
r=>{const a=-r(2,15),b=-r(2,15);return{q:`${N(a)} + (${N(b)}) = ?`,a:a+b,w:why(a,b)}},
r=>{const a=-r(3,20),b=r(2,19);return{q:`${N(a)} + ${b} = ?`,a:a+b,w:why(a,b)}},
r=>{const a=r(12,70),b=-r(20,95);return{q:`${a} + (${N(b)}) = ?`,a:a+b,w:why(a,b)}},
r=>{const a=r(4,20),b=-r(3,15),c=-r(5,25);return{q:`${a} + (${N(b)}) + (${N(c)}) = ?`,a:a+b+c,w:`${a} + (${N(b)}) = ${N(a+b)}. ${N(a+b)} + (${N(c)}) = ${N(a+b+c)}`}},
r=>{const a=-r(5,20),b=r.nz(-9,18);return{q:`${N(a)} + □ = ${N(a+b)}. What integer goes in the box?`,a:b,w:`From ${N(a)} to ${N(a+b)} you move ${Math.abs(b)} ${b>0?'right':'left'}: ${N(b)}`}});
A('2.3',
r=>{const a=r(1,9),b=a+r(1,12);return{q:`${a} − ${b} = ?`,a:a-b,w:`${a} + (−${b}) = ${N(a-b)}`}},
r=>{const a=-r(2,15),b=r(2,15);return{q:`${N(a)} − ${b} = ?`,a:a-b,w:`Add the opposite: ${N(a)} + (−${b}) = ${N(a-b)}`}},
r=>{const a=r.nz(-15,15),b=-r(2,15);return{q:`${N(a)} − (${N(b)}) = ?`,a:a-b,w:`Add the opposite: ${N(a)} + ${-b} = ${N(a-b)}`}},
r=>{const a=-r(3,12),b=-r(2,9),c=r(3,12);return{q:`${N(a)} − (${N(b)}) − ${c} = ?`,a:a-b-c,w:`${N(a)} + ${-b} = ${N(a-b)}. ${N(a-b)} − ${c} = ${N(a-b-c)}`}},
r=>{const a=-r(2,12),b=r(1,7);return{q:`It is ${N(a)}°C in the morning and ${b}°C in the afternoon. How many degrees did the temperature rise?`,a:b-a,w:`${b} − (${N(a)}) = ${b} + ${-a} = ${b-a}`}});
A('2.4',
r=>{const a=-r(3,12),b=r(3,12);return{q:`(${N(a)})(${b}) = ?`,a:a*b,w:`Different signs give a negative: ${N(a*b)}`}},
r=>{const a=-r(3,12),b=-r(3,12);return{q:`(${N(a)})(${N(b)}) = ?`,a:a*b,w:`Same signs give a positive: ${a*b}`}},
r=>{const b=r.nz(-9,9)||3,k=r(3,12)*(r(0,1)?1:-1),d=Math.abs(b)<2?-4:b;return{q:`${N(d*k)} ÷ ${P(d)} = ?`,a:k,w:`${Math.abs(d*k)} ÷ ${Math.abs(d)} = ${Math.abs(k)}. ${k>0?'Same signs: positive.':'Different signs: negative.'}`}},
r=>{const a=-r(2,5),e=r(2,3);return{q:`(${N(a)})${up(e)} = ?`,a:a**e,w:`${Array(e).fill(`(${N(a)})`).join('')} = ${N(a**e)}`}},
r=>{const a=-r(2,6),b=r(2,6)*(r(0,1)?1:-1),c=-r(2,5);return{q:`(${N(a)})(${N(b)})(${N(c)}) = ?`,a:a*b*c,w:`(${N(a)})(${N(b)}) = ${N(a*b)}. Then ${N(a*b)} × (${N(c)}) = ${N(a*b*c)}`}});
A('2.5',
r=>{const a=-r(2,12),b=r(2,6),c=-r(2,7);return{q:`${N(a)} + ${b}(${N(c)}) = ?`,a:a+b*c,w:`${b} × (${N(c)}) = ${N(b*c)}. ${N(a)} + (${N(b*c)}) = ${N(a+b*c)}`}},
r=>{const a=r(2,12),b=r(2,6),c=-r(2,7);return{q:`${a} − ${b}(${N(c)}) = ?`,a:a-b*c,w:`${b} × (${N(c)}) = ${N(b*c)}. ${a} − (${N(b*c)}) = ${a} + ${-b*c} = ${a-b*c}`}},
r=>{const a=r(2,6),b=r(5,40);return{q:`(−${a})${up(2)} − ${b} = ?`,a:a*a-b,w:`(−${a})(−${a}) = ${a*a}. ${a*a} − ${b} = ${N(a*a-b)}`}},
r=>{const a=r(3,7),b=r(2,9);return{q:`−${a}${up(2)} + ${b} = ?`,a:-a*a+b,w:`The exponent is only on the ${a}: −${a*a}. Then −${a*a} + ${b} = ${N(-a*a+b)}`}},
r=>{const c=r(2,5),d=c+r(2,4),k=r(2,6),e=r(2,4),m=c-d,g=-r(3,8),f=r(1,2);return{q:`${N(m*k)} ÷ (${c} − ${d}) − ${e}|${N(g)} + ${f}| = ?`,a:k-e*Math.abs(g+f),w:`${c} − ${d} = ${N(m)}, and ${N(m*k)} ÷ (${N(m)}) = ${k}. |${N(g)} + ${f}| = ${Math.abs(g+f)}, times ${e} is ${e*Math.abs(g+f)}. ${k} − ${e*Math.abs(g+f)} = ${N(k-e*Math.abs(g+f))}`}});
A('2.6',
r=>{const x=-r(2,12),a=r(3,15);return{q:`Solve ${X} + ${a} = ${N(x+a)}. What is ${X}?`,a:x,w:`Subtract ${a} from both sides: ${N(x+a)} − ${a} = ${N(x)}`}},
r=>{const a=-r(3,9),x=r.nz(-9,9);return{q:`Solve ${N(a)}${X} = ${N(a*x)}. What is ${X}?`,a:x,w:`Divide both sides by ${N(a)}: ${N(x)}`}},
r=>{const a=r(3,9),x=-r(2,9);return{q:`Solve ${fr('x',a)} = ${N(x)}. What is ${X}?`,a:a*x,w:`Multiply both sides by ${a}: ${N(a*x)}`}},
r=>{const a=r(2,7),x=-r(2,9),b=r(2,12);return{q:`Solve ${a}${X} + ${b} = ${N(a*x+b)}. What is ${X}?`,a:x,w:`Subtract ${b}: ${a}${X} = ${N(a*x)}. Divide by ${a}: ${N(x)}`}},
r=>{const a=r(2,7),x=-r(2,9),b=r(2,12);return{q:`Solve ${b} − ${a}${X} = ${b-a*x}. What is ${X}?`,a:x,w:`Subtract ${b}: −${a}${X} = ${-a*x}. Divide by −${a}: ${N(x)}`}});
// ---- 3 The fundamentals of algebra
A('3.1',
r=>{const a=r(3,12),v=r.of(['n','x','y']),V=v_(v);const z=r.of([[`${words(a)} more than ${V}`,`${V} + ${a}`,[`${V} − ${a}`,`${a}${V}`,`${a} − ${V}`]],[`${words(a)} less than ${V}`,`${V} − ${a}`,[`${a} − ${V}`,`${V} + ${a}`,`${a}${V}`]],[`the product of ${words(a)} and ${V}`,`${a}${V}`,[`${V} + ${a}`,`${V}${up(a)}`,`${V} − ${a}`]]]);return{q:`Write as an expression: ${z[0]}.`,a:z[1],o:z[2],w:`“${z[0]}” is ${z[1]}.`}},
r=>{const a=r(2,6),b=r(2,9),V=v_('n');const z=r(0,1);return{q:`Write as an expression: ${words(b)} ${z?'less':'more'} than ${words(a)} times ${V}.`,a:`${a}${V} ${z?'−':'+'} ${b}`,o:[`${b}${V} ${z?'−':'+'} ${a}`,`${b} − ${a}${V}`,`${a}(${V} ${z?'−':'+'} ${b})`],w:`${words(a)} times ${V} is ${a}${V}. Then ${z?'take away':'add'} ${b}.`}},
r=>{const b=r(2,9),z=r(0,1);return{q:`Write as an expression: the square of ${Y}, ${z?'minus':'plus'} ${words(b)}.`,a:`${Y}${up(2)} ${z?'−':'+'} ${b}`,o:[`2${Y} ${z?'−':'+'} ${b}`,`(${Y} ${z?'−':'+'} ${b})${up(2)}`,`${b}${up(2)} ${z?'−':'+'} ${Y}`],w:`The square of ${Y} is ${Y}${up(2)}. Then ${z?'take away':'add'} ${b}.`}},
r=>{const f=5*r(3,8),c=r(2,5),k=r(4,12);return{q:`A phone plan costs $${f} a month plus $${c} for each movie. How many dollars is one month with ${k} movies?`,a:f+c*k,w:`${c}${X} + ${f} with ${X} = ${k}: ${c*k} + ${f} = ${f+c*k}`}},
r=>{const k=r(2,9),n=nm(r);return{q:`${n} is ${X} years old. How old was ${n} ${words(k)} years ago?`,a:`${X} − ${k}`,o:[`${X} + ${k}`,`${k} − ${X}`,`${k}${X}`],w:`${words(k)} years ago is ${k} less: ${X} − ${k}`}});
const a_=v_('a'),b_=v_('b');
A('3.2',
r=>{const p=r(2,8),q=r(1,9),x=r(2,9);return{q:`What is ${p}${X} − ${q} when ${X} = ${x}?`,a:p*x-q,w:`${p} × ${x} = ${p*x}. ${p*x} − ${q} = ${N(p*x-q)}`}},
r=>{const p=r(2,6),q=r(2,8),x=r(-3,6);return{q:`What is ${p}(${Y} − ${q}) when ${Y} = ${N(x)}?`,a:p*(x-q),w:`${N(x)} − ${q} = ${N(x-q)}. ${p} × ${P(x-q)} = ${N(p*(x-q))}`}},
r=>{const p=r(2,3),q=r(2,4),c=r(1,6),x=-r(2,4);return{q:`What is ${p}${X}${up(2)} − ${q}${X} + ${c} when ${X} = ${N(x)}?`,a:p*x*x-q*x+c,w:`${p} × ${x*x} = ${p*x*x}. −${q} × (${N(x)}) = ${-q*x}. ${p*x*x} + ${-q*x} + ${c} = ${p*x*x-q*x+c}`}},
r=>{const p=r(2,5),s=r(2,4),a=r(2,6),b=-r(2,6);return{q:`What is ${p}${a_} − ${s}${b_} when ${a_} = ${a} and ${b_} = ${N(b)}?`,a:p*a-s*b,w:`${p} × ${a} = ${p*a}. ${s} × (${N(b)}) = ${N(s*b)}. ${p*a} − (${N(s*b)}) = ${p*a-s*b}`}},
r=>{const b=2*r(3,9),h=r(3,11);return{q:`Use ${v_('A')} = ${fr('bh',2)}. What is ${v_('A')} when ${b_} = ${b} and ${v_('h')} = ${h}?`,a:b*h/2,w:`${b} × ${h} = ${b*h}. ${b*h} ÷ 2 = ${b*h/2}`}});
A('3.3',
r=>{const a=r(3,9),b=r(2,9),V=v_('n');return{q:`Simplify ${a}(${b}${V}).`,a:a*b+V,o:[a+b+V,`${a}${V} + ${b}`,a*b+V+up(2)],w:`Multiply the numbers: ${a} × ${b} = ${a*b}`}},
r=>{const p=r(2,8),a=r(2,6),b=r(2,9);return{q:`Simplify ${p}(${a}${X} − ${b}).`,a:lin(p*a,-p*b),o:[lin(p*a,-b),lin(p*a,p*b),lin(a,-p*b)],w:`Multiply both terms by ${p}: ${p*a}${X} and −${p*b}`}},
r=>{const p=r(2,7),a=r(2,6),b=r(2,9);return{q:`Simplify −${p}(${b} − ${a}${X}).`,a:`−${p*b} + ${p*a}${X}`,o:[`−${p*b} − ${p*a}${X}`,`${p*b} − ${p*a}${X}`,`−${p*b} − ${a}${X}`],w:`−${p} × ${b} = −${p*b}. −${p} × (−${a}${X}) = +${p*a}${X}`}},
r=>{const a=r(2,6),b=r(2,6),c=r(2,9);return{q:`Simplify −(${a}${X} − ${b}${Y} + ${c}).`,a:`−${a}${X} + ${b}${Y} − ${c}`,o:[`−${a}${X} − ${b}${Y} + ${c}`,`−${a}${X} − ${b}${Y} − ${c}`,`${a}${X} + ${b}${Y} − ${c}`],w:'The minus sign changes the sign of every term.'}},
r=>{const p=r(2,4),a=r(2,4),b=r(1,5),q=r(2,5),d=r(1,5);const A1=p*a+q,B1=p*b-q*d;return{q:`Simplify ${p}(${a}${X} + ${b}) + ${q}(${X} − ${d}).`,a:lin(A1,B1),o:[lin(A1,p*b+q*d),lin(p*a,B1),lin(A1,b-d)],w:`${p*a}${X} + ${p*b} + ${q}${X} − ${q*d} = ${lin(A1,B1)}`}});
A('3.4',
r=>{const a=r(3,12),b=r(2,9);return{q:`Simplify ${a}${X} + ${b}${X}.`,a:a+b+X,o:[a+b+X+up(2),a*b+X,a+b],w:`${a} + ${b} = ${a+b}, so ${a+b}${X}`}},
r=>{const a=r(2,9),b=r(10,15),c=r(2,9);const s=-a+b-c;return{q:`Simplify −${a}${v_('c')} + ${b}${v_('c')} − ${c}${v_('c')}.`,a:s?co(s,v_('c')):'0',o:[co(-a+b+c,v_('c')),co(a+b-c,v_('c')),co(s,v_('c')+up(2))||'1'].map(x=>x||'1'),w:`−${a} + ${b} − ${c} = ${N(s)}`}},
r=>{const a=r(4,8),b=r(2,6),d=r(2,6),f=(p,s)=>co(p,X)+T(s,Y);return{q:`Simplify ${a}${X} + ${b}${Y} − ${X} + ${d}${Y}.`,a:f(a-1,b+d),o:[f(a+1,b+d),`${a-1+b+d}${X}${Y}`,f(a,b+d)],w:`${a}${X} − ${X} = ${co(a-1,X)}. ${b}${Y} + ${d}${Y} = ${b+d}${Y}`}},
r=>{const p=r(2,6),a=r(2,6),q=r(2,5),b=r(1,6);return{q:`Simplify ${p}(${X} + ${a}) + ${q}(${X} − ${b}).`,a:lin(p+q,p*a-q*b),o:[lin(p+q,p*a+q*b),lin(p+q,a-b),lin(p*q,p*a-q*b)],w:`${p}${X} + ${p*a} + ${q}${X} − ${q*b} = ${lin(p+q,p*a-q*b)}`}},
r=>{const p=r(4,8),q=r(2,p-1),a=r(2,5),b=r(2,5);return{q:`Simplify ${p}(${X} − ${a}) − ${q}(${X} − ${b}).`,a:lin(p-q,q*b-p*a),o:[lin(p-q,-q*b-p*a),lin(p+q,q*b-p*a),lin(p-q,p*a-q*b)],w:`${p}${X} − ${p*a} − ${q}${X} + ${q*b} = ${lin(p-q,q*b-p*a)}`}});
A('3.5',
r=>{const a=r(2,8),x=r(2,9),b=r(2,12);return{q:`Solve ${a}${X} + ${b} = ${a*x+b}. What is ${X}?`,a:x,w:`Subtract ${b}: ${a}${X} = ${a*x}. Divide by ${a}: ${x}`}},
r=>{const a=r(2,7),x=r(2,9),b=r(2,12);return{q:`Solve −${a}${X} + ${b} = ${N(b-a*x)}. What is ${X}?`,a:x,w:`Subtract ${b}: −${a}${X} = ${N(-a*x)}. Divide by −${a}: ${x}`}},
r=>{const c=r(2,4),a=c+r(2,5),x=r.nz(-8,9),b=r(1,12),e=(a-c)*x+b;return{q:`Solve ${a}${X} + ${b} = ${c}${X}${T(e)}. What is ${X}?`,a:x,w:`Subtract ${c}${X}: ${a-c}${X} + ${b} = ${N(e)}. Subtract ${b}: ${a-c}${X} = ${N((a-c)*x)}. Divide: ${N(x)}`}},
r=>{const p=r(3,6),q=r(1,p-1),x=r.nz(-6,8),k=(p-q);let a=r(1,6);while((p*x+p*a-q*x)%q||p*x+p*a===q*x)a++;const d=(p*x+p*a-q*x)/q;return{q:`Solve ${p}(${X} + ${a}) = ${q===1?'':q}(${X}${T(d)}). What is ${X}?`,a:x,w:`${p}${X} + ${p*a} = ${co(q,X)}${T(q*d)}. Then ${co(k,X)} = ${N(k*x)}${k>1?`, so ${X} = ${N(x)}`:''}`}},
r=>{const a=r(2,7),b=r(2,9),z=r(0,1),c=z?a*b:a*b+r(1,5);return{q:`What is true about ${a}(${X} + ${b}) = ${a}${X} + ${c}?`,a:z?'Every number is a solution':'It has no solution',o:['Every number is a solution','It has no solution',`${X} = 0 is the only solution`],w:`Expand: ${a}${X} + ${a*b} = ${a}${X} + ${c}. Take ${a}${X} from both sides: ${a*b} = ${c}. That is ${z?'always true.':'never true.'}`}});
A('3.6',
r=>{const[a,b]=r.of([[2,3],[3,4],[5,8],[3,5],[4,9],[5,6]]),k=r(5,9),m=r(2,4);return{q:`Solve ${fr('x',b*k)} = ${fr(a*m,b*m)}. What is ${X}?`,a:a*k,w:`Cross multiply: ${b*m}${X} = ${b*k} × ${a*m} = ${b*k*a*m}. Divide by ${b*m}: ${a*k}`}},
r=>{const[p,q]=r.of([[3,2],[5,3],[4,3],[5,2]]),k=r(2,5),b=r(1,5),x=p*k-b;return{q:`Solve ${fr('x + '+b,q*k)} = ${fr(p,q)}. What is ${X}?`,a:x,w:`Cross multiply: ${q}(${X} + ${b}) = ${q*k*p}. Then ${X} + ${b} = ${k*p}, so ${X} = ${N(x)}`}},
r=>{const q=r(2,4),p=q+r(1,3),x=r(3,12),b=r(1,4),c=(p*(x-b)-q*x);return c%q===0?{q:`Solve ${p}(${X} − ${b}) = ${q}(${X}${T(c/q)}). What is ${X}?`,a:x,w:`${p}${X} − ${p*b} = ${q}${X}${T(c)}. Then ${co(p-q,X)} = ${(p-q)*x}, so ${X} = ${x}`}:{q:`Solve ${p}(${X} − ${b}) = ${q}${X}${T(c)}. What is ${X}?`,a:x,w:`${p}${X} − ${p*b} = ${q}${X}${T(c)}. Then ${co(p-q,X)} = ${(p-q)*x}, so ${X} = ${x}`}},
r=>{const[a,b]=r.of([[2,3],[3,6],[2,5],[4,6],[3,4],[2,6]]),l=lcm(a,b),k=r(1,4),z=l/a-l/b;return{q:`Solve ${fr('x',a)} − ${fr('x',b)} = ${z*k}. What is ${X}?`,a:l*k,w:`Multiply every term by ${l}: ${l/a}${X} − ${co(l/b,X)} = ${z*k*l}. So ${co(z,X)} = ${z*k*l}${z>1?` and ${X} = ${l*k}`:''}`}},
r=>{const a=r(4,9),c=r(1,3),x=r(2,9),b=r(2,15);return{q:`Solve ${a/10}${X} − ${b/10} = ${c/10}${X}${T(D(((a-c)*x-b)/10))}. What is ${X}?`,a:x,w:`Multiply every term by 10: ${a}${X} − ${b} = ${co(c,X)}${T((a-c)*x-b)}. Then ${co(a-c,X)} = ${(a-c)*x}${a-c>1?`, so ${X} = ${x}`:''}`}});
A('3.7',
r=>{const x=r(8,40),a=r(5,20);return{q:`When you add ${a} to a number, the result is ${x+a}. What is the number?`,a:x,w:`${X} + ${a} = ${x+a}, so ${X} = ${x}`}},
r=>{const k=r(2,4),x=r(5,15);return{q:`The sum of a number and ${k===2?'twice':k+' times'} the number is ${(k+1)*x}. What is the number?`,a:x,w:`${X} + ${k}${X} = ${k+1}${X} = ${(k+1)*x}, so ${X} = ${x}`}},
r=>{const w=r(4,14);return{q:`A rectangle is twice as long as it is wide. Its perimeter is ${6*w} cm. How many cm long is it?`,a:2*w,w:`Width ${X}, length 2${X}: 6${X} = ${6*w}, so ${X} = ${w}. The length is 2 × ${w} = ${2*w}`}},
r=>{const x=r(8,40);return{q:`Three whole numbers in a row add up to ${3*x+3}. What is the smallest?`,a:x,w:`${X} + (${X} + 1) + (${X} + 2) = 3${X} + 3 = ${3*x+3}. So 3${X} = ${3*x} and ${X} = ${x}`}},
r=>{const s=r(5,20)*10,g=r(5,9)*5,k=r(5,14);return{q:`${nm(r)} has $${s} and saves $${g} every week. After how many weeks will there be $${s+g*k}?`,a:k,w:`${s} + ${g}${X} = ${s+g*k}. Then ${g}${X} = ${g*k}, so ${X} = ${k}`}});
A('3.8',
r=>{const p=r.of([['A','A','B'],['A','B','B'],['A','B','C'],['A','B','C','D'],['A','A','B','C']]),k=r(14,40),c=p[(k-1)%p.length];return{q:`A pattern repeats: ${[...p,...p].join(', ')}, … What is letter number ${k}?`,a:c,o:[...new Set(p)],w:`The pattern has ${p.length} letters. ${k} ÷ ${p.length} leaves a remainder of ${k%p.length}${k%p.length?`, so it is letter ${k%p.length} of the pattern.`:', so it is the last letter of the pattern.'}`}},
r=>{const d=r.of([-9,-7,-6,6,7,8,11]),a=d<0?r(70,100):r(2,20);return{q:`What number comes next? ${[0,1,2,3].map(i=>a+i*d).join(', ')}, …`,a:a+4*d,w:`Each step ${d<0?'takes away':'adds'} ${Math.abs(d)}: ${a+4*d}`}},
r=>{const a=r(2,30);let v=[a];for(let i=1;i<6;i++)v.push(v[i-1]+i);return{q:`What number comes next? ${v.slice(0,5).join(', ')}, …`,a:v[5],w:`The steps are +1, +2, +3, +4. The next step is +5: ${v[5]}`}},
r=>{const d=r(3,8),c=r.nz(-2,7),k=r(20,50),V=v_('n');return{q:`The sequence is ${[1,2,3,4].map(i=>d*i+c).join(', ')}, … What is term number ${k}?`,a:d*k+c,w:`The ${V}th term is ${lin(d,c,V)}. ${d} × ${k}${T(c)} = ${d*k+c}`}},
r=>{const a=r(2,6),m=r(2,3),k=r(5,6);return{q:`What is the ${k}th term of ${a}, ${a*m}, ${a*m*m}, …?`,a:a*m**(k-1),w:`Each term is ${m} times the one before: ${Array.from({length:k},(_,i)=>N(a*m**i)).join(', ')}`}});
A('3.9',
r=>{const k=r(4,15),v=r.some(3,2,12),x=r(13,25);return{q:`${v.map(a=>`${a} → ${a+k}`).join(', ')}. What does ${x} go to?`,a:x+k,w:`The rule is “add ${k}”.`}},
r=>{const m=r(2,4),c=r.nz(-3,5),v=[4,6,10],x=r.of([7,8,9,12]);return{q:`${v.map(a=>`${a} → ${m*a+c}`).join(', ')}. What does ${x} go to?`,a:m*x+c,w:`The rule is “multiply by ${m}, then ${c<0?'subtract':'add'} ${Math.abs(c)}”.`}},
r=>{const z=r(0,1),a=r(5,9),b=r(5,9);return z?{q:`(2, 3) → 6, (4, 5) → 20. What does (${a}, ${b}) go to?`,a:a*b,w:`The rule is “multiply the two numbers”.`}:{q:`(2, 3) → 7, (4, 5) → 13. The rule is “double the first number, then add the second”. What does (${a}, ${b}) go to?`,a:2*a+b,w:`2 × ${a} + ${b} = ${2*a+b}`}},
r=>{const p=r(2,4),a=r(4,9),b=r(2,7);return{q:`The sign ▲ means “multiply the first number by ${p}, then subtract the second”. What is ${a} ▲ ${b}?`,a:p*a-b,w:`${a} × ${p} = ${p*a}. ${p*a} − ${b} = ${p*a-b}`}},
r=>{const c=r(1,5),x=r(7,12);return{q:`${[2,3,4,5].map(a=>`${a} → ${a*a+c}`).join(', ')}. What does ${x} go to?`,a:x*x+c,w:`The rule is “square it, then add ${c}”. ${x*x} + ${c} = ${x*x+c}`}});
A('3.10',
r=>{const[L,v]=r.of([['P','s'],['D','t'],['C','n'],['A','w'],['T','x']]),b=r(3,60),V=v_(v);return{q:`Make ${V} the subject of ${v_(L)} = ${b}${V}.`,a:`${V} = ${fr(L,b)}`,o:[`${V} = ${b}${v_(L)}`,`${V} = ${v_(L)} − ${b}`,`${V} = ${fr(b,L)}`],w:`Divide both sides by ${b}.`}},
r=>{const m=r(2,9),c=r(2,9);return{q:`Make ${X} the subject of ${Y} = ${m}${X} + ${c}.`,a:`${X} = ${fr('y − '+c,m)}`,o:[`${X} = ${fr('y + '+c,m)}`,`${X} = ${m}(${Y} − ${c})`,`${X} = ${fr('y',m)} − ${c}`],w:`Subtract ${c} from both sides. Then divide by ${m}.`}},
r=>{const l=r(5,15),w=r(3,12);return{q:`Use ${v_('P')} = 2(${v_('l')} + ${v_('w')}). Find ${v_('l')} when ${v_('P')} = ${2*(l+w)} and ${v_('w')} = ${w}.`,a:l,w:`${v_('l')} = ${fr('P',2)} − ${v_('w')} = ${l+w} − ${w} = ${l}`}},
r=>{const c=r(2,9);return{q:`Make ${X} the subject of ${Y} = ${rt('x')} + ${c}.`,a:`${X} = (${Y} − ${c})${up(2)}`,o:[`${X} = ${Y}${up(2)} − ${c}`,`${X} = ${rt('y − '+c)}`,`${X} = (${Y} + ${c})${up(2)}`],w:`Subtract ${c} from both sides. Then square both sides.`}},
r=>{const c=5*r(-4,20);return{q:`Use ${v_('F')} = ${fr('9C',5)} + 32. Find ${v_('C')} when ${v_('F')} = ${N(c*9/5+32)}.`,a:c,w:`${v_('C')} = ${fr('5(F − 32)',9)}. ${N(c*9/5+32)} − 32 = ${N(c*9/5)}. Times 5, divided by 9: ${N(c)}`}});
const SG=['&lt;','&gt;','≤','≥'],flip=[1,0,3,2];
A('3.11',
r=>{const a=r(2,9),b=r(1,9),s=r(0,3);return{q:`Solve ${X} − ${a} ${SG[s]} ${b}.`,a:`${X} ${SG[s]} ${a+b}`,o:[`${X} ${SG[flip[s]]} ${a+b}`,`${X} ${SG[s]} ${N(b-a)}`,`${X} ${SG[flip[s]]} ${N(b-a)}`],w:`Add ${a} to both sides. The sign stays the same.`}},
r=>{const a=r(2,6),x=r(2,8),b=r(1,9),s=r(0,3);return{q:`Solve ${a}${X} + ${b} ${SG[s]} ${a*x+b}.`,a:`${X} ${SG[s]} ${x}`,o:[`${X} ${SG[flip[s]]} ${x}`,`${X} ${SG[s]} ${a*x}`,`${X} ${SG[flip[s]]} ${a*x}`],w:`Subtract ${b}: ${a}${X} ${SG[s]} ${a*x}. Divide by ${a}, which is positive, so the sign stays the same.`}},
r=>{const k=r(-4,4),op=r(0,1),R=r(0,1),i=op?(R?1:0):(R?3:2);return{q:`Which inequality does the number line show?${ray(k,op,R)}`,a:`${X} ${SG[i]} ${N(k)}`,o:SG.map(s=>`${X} ${s} ${N(k)}`),w:`${op?`An open circle means ${N(k)} is not included.`:`A filled circle means ${N(k)} is included.`} The arrow goes to the ${R?'greater':'smaller'} numbers.`}},
r=>{const a=r(2,6),x=r(-3,6),b=r(1,9),s=r(0,3);return{q:`Solve ${b} − ${a}${X} ${SG[s]} ${N(b-a*x)}.`,a:`${X} ${SG[flip[s]]} ${N(x)}`,o:[`${X} ${SG[s]} ${N(x)}`,`${X} ${SG[flip[s]]} ${N(x+b)}`,`${X} ${SG[s]} ${N(x+b)}`],w:`Subtract ${b}: −${a}${X} ${SG[s]} ${N(-a*x)}. Divide by −${a} and turn the sign around.`}},
r=>{const a=r(2,5),b=r(1,6),m=r(3,8);return{q:`How many whole numbers (0, 1, 2, …) make ${a}${X} − ${b} &lt; ${a*m-b} true?`,a:m,w:`${a}${X} &lt; ${a*m}, so ${X} &lt; ${m}. The whole numbers are 0 to ${m-1}. That is ${m} numbers.`}});
})();
