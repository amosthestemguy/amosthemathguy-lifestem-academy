// Practice for the Nigerian books. Primary 1 to JSS 3 (j-) uses the Volume 1 makers as they are, because the lessons are the same.
// Primary 1 to 6 (p-) and the SS review chapter (s-0.) pick five skills for each lesson: 'lesson:number' names a Volume 1 maker, and the rest are written here.
(()=>{const{gcd,lcm,D,N,P,fr,mx,up,F,X,co,T,words,low,H,HS}=PRACTICE.u,B=PRACTICE.BANK,nr=v=>'₦'+N(v),nm=r=>r.of(['Tunde','Bisi','Emeka','Ngozi','Kemi','Musa','Aisha','Chidi','Zainab','Femi','Ada','Bola']),pi=F(22,7),cm2='cm'+up(2),cm3='cm'+up(3);
for(const id of Object.keys(B))B['j-'+id]=B[id];
const use=(id,...x)=>PRACTICE.add(id,...x.flatMap(v=>typeof v==='function'?[v]:v.includes(':')?(([l,k])=>[...k].map(i=>B[l][+i]))(v.split(':')):B[v]));
// ---- 1 Numbers and place value
use('p-1.1','0.1');use('p-1.2','0.3');use('p-1.3','0.2');
use('p-1.4','1.1:023',
r=>{const a=r(11,99)*10**r(1,4),z=r.of([10,100,1000]);return{q:`${N(a)} × ${N(z)} = ?`,a:a*z,w:`Every digit moves ${String(z).length-1} place${z>10?'s':''} to the left: ${N(a*z)}`}},
r=>{const z=r.of([['one thousand',3],['ten thousand',4],['one hundred thousand',5],['one million',6],['ten million',7],['one hundred million',8],['one billion',9]]);return{q:`How many zeros does ${z[0]} have when you write it in digits?`,a:z[1],w:`It is ${N(10**z[1])}. Count the zeros: ${z[1]}`}});
use('p-1.5','1.1:13',
r=>{const a=r(2,19),b=r(2,99);return{q:`Write ${words(a)} million, ${words(b)} thousand in digits.`,a:a*1e6+b*1000,w:`${N(a*1e6)} + ${N(b*1000)} = ${N(a*1e6+b*1000)}`}},
r=>{const a=r(2,9)*10**r(3,5),z=r(0,1);return{q:z?`What is 1 less than ${N(a)}?`:`What is 1 more than ${N(a-1)}?`,a:z?a-1:a,w:z?`${N(a)} − 1 = ${N(a-1)}`:`${N(a-1)} + 1 = ${N(a)}`}},
r=>{const a=r(11,98)*1000+r(100,999),z=r.of([100,1000]);return{q:`What number is ${N(z)} more than ${N(a)}?`,a:a+z,w:`${N(a)} + ${N(z)} = ${N(a+z)}`}});
use('p-1.6','1.1:4','1.9:0134');use('p-1.7','1.10');
// ---- 2 Adding and subtracting
use('p-2.1',
r=>{const a=r(4,9),b=r(4,9);return{q:`${a} + ${b} = ?`,a:a+b,w:`Start at ${Math.max(a,b)} and count on ${Math.min(a,b)}: ${a+b}`}},
r=>{const b=r(3,9),c=r(3,9);return{q:`${b+c} − ${b} = ?`,a:c,w:`${b} + ${c} = ${b+c}, so ${b+c} − ${b} = ${c}`}},
r=>{const a=r(1,5),b=r(1,4),c=r(1,4),d=r(1,5);return{q:`${10*a+c} + ${10*b+d} = ?`,a:10*(a+b)+c+d,w:`Tens: ${10*a} + ${10*b} = ${10*(a+b)}. Ones: ${c} + ${d} = ${c+d}. The total is ${10*(a+b)+c+d}.`}},
r=>{const a=r(1,5),b=r(1,4),c=r(1,4),d=r(1,5);return{q:`${10*(a+b)+c+d} − ${10*b+d} = ?`,a:10*a+c,w:`Ones: ${c+d} − ${d} = ${c}. Tens: ${10*(a+b)} − ${10*b} = ${10*a}. The answer is ${10*a+c}.`}},
r=>{const a=r(20,50),b=r(5,15),c=r(3,9);return{q:`A bus has ${a} people. At a stop, ${b} get off and ${c} get on. How many people are on the bus now?`,a:a-b+c,w:`${a} − ${b} = ${a-b}. Then ${a-b} + ${c} = ${a-b+c}`}});
use('p-2.2','0.4');
use('p-2.3','1.2:01',
r=>{const a=r(1,4)*10+r(5,9),b=r(1,4)*10+r(5,9);return{q:`${a} + ${b} = ?`,a:a+b,w:`Ones: ${a%10} + ${b%10} = ${a%10+b%10}. Write ${(a+b)%10} and carry 1. Tens: 1 + ${a/10|0} + ${b/10|0} = ${(a+b)/10|0}. The total is ${a+b}.`}},
r=>{const a=r(120,480),b=r(35,99),c=r(110,390);return{q:`${a} + ${b} + ${c} = ?`,a:a+b+c,w:`${a} + ${b} = ${a+b}. Then ${a+b} + ${c} = ${a+b+c}`}},
r=>{const a=r(145,480),b=r(155,490);return{q:`A school has ${a} boys and ${b} girls. How many children are in the school?`,a:a+b,w:`${a} + ${b} = ${a+b}`}});
use('p-2.4','1.2:23',
r=>{const a=r(4,9)*10+r(0,4),b=r(1,3)*10+r(5,9);return{q:`${a} − ${b} = ?`,a:a-b,w:`Borrow 1 ten: ${a%10+10} − ${b%10} = ${a%10+10-b%10}. Tens: ${(a/10|0)-1} − ${b/10|0} = ${(a/10|0)-1-(b/10|0)}. The answer is ${a-b}.`}},
r=>{const a=r.of([200,300,400,500,1000,2000]),b=r(23,178);return{q:`${N(a)} − ${b} = ?`,a:a-b,w:`Check by adding: ${a-b} + ${b} = ${N(a)}`}},
r=>{const a=r(320,900),b=r(125,290);return{q:`A farmer has ${a} yams and sells ${b}. How many yams are left?`,a:a-b,w:`${a} − ${b} = ${a-b}`}});
use('p-2.5',
r=>{const a=r(16,60),b=r(16,60),n=nm(r);return{q:`${n} has ${a} red beads and ${b} blue beads. How many beads is that?`,a:a+b,w:`Two parts make the whole: ${a} + ${b} = ${a+b}`}},
r=>{const a=r(16,60),b=r(16,60);return{q:`A class has ${a+b} books. ${a} are story books. The rest are maths books. How many are maths books?`,a:b,w:`Whole − part = the other part: ${a+b} − ${a} = ${b}`}},
r=>{const a=r(60,150),b=r(12,48),n=nm(r);return{q:`${n} reads ${a} pages. A friend reads ${b} pages more. How many pages does the friend read?`,a:a+b,w:`The longer bar is ${a} + ${b} = ${a+b}`}},
r=>{const a=r(80,150),b=r(25,70);return{q:`One rope is ${a} m long. Another is ${b} m long. How many meters longer is the first rope?`,a:a-b,w:`Compare the bars: ${a} − ${b} = ${a-b}`}},
r=>{const t=r.of([200,250,300,400]),a=r(40,90),b=r(35,85);return{q:`A tank holds ${t} liters of water. ${a} liters are used on Monday and ${b} liters on Tuesday. How many liters are left?`,a:t-a-b,w:`Used: ${a} + ${b} = ${a+b}. Left: ${t} − ${a+b} = ${t-a-b}`}});
// ---- 3 Multiplying and dividing
use('p-3.1','0.5:04',
r=>{const a=r(3,9),b=r(2,9);return{q:`How many is ${a} groups of ${b}?`,a:a*b,w:`${a} × ${b} = ${a*b}`}},
r=>{const a=r(2,6),b=a+r(1,4);return{q:`An array has ${a} rows with ${b} dots in each row. You turn it on its side. How many rows does it have now?`,a:b,w:`${a} rows of ${b} become ${b} rows of ${a}. The total is still ${a*b}.`}},
r=>{const a=r(3,8),b=r(3,9);return{q:`${a*b} mangoes are put in ${a} equal groups. How many mangoes are in each group?`,a:b,w:`${a} × ${b} = ${a*b}, so each group has ${b}.`}});
use('p-3.2','0.5:123',
r=>{const a=r(6,9),b=r(6,9);return{q:`${a} × ${b} = ?`,a:a*b,w:`${a} × ${b-1} = ${a*(b-1)}. Add one more ${a}: ${a*b}`}},
r=>{const a=r(3,9),b=r(10,12);return{q:`${a} × ${b} = ?`,a:a*b,w:b===10?`${a} tens are ${a*b}`:`${a} × 10 = ${a*10} and ${a} × ${b-10} = ${a*(b-10)}. ${a*10} + ${a*(b-10)} = ${a*b}`}});
use('p-3.3','1.3:0',
r=>{const a=r(112,489),b=r(3,8);return{q:`${a} × ${b} = ?`,a:a*b,w:`${a-a%100} × ${b} = ${N((a-a%100)*b)} and ${a%100} × ${b} = ${a%100*b}. The total is ${N(a*b)}.`}},
r=>{const a=r(1012,4980),b=r(3,8);return{q:`${N(a)} × ${b} = ?`,a:a*b,w:`${N(a-a%1000)} × ${b} = ${N((a-a%1000)*b)} and ${a%1000} × ${b} = ${N(a%1000*b)}. The total is ${N(a*b)}.`}},
r=>{const a=r(24,96),b=r(4,9);return{q:`A box holds ${a} bottles. How many bottles are in ${b} boxes?`,a:a*b,w:`${b} groups of ${a}: ${a} × ${b} = ${a*b}`}},
r=>{const a=10*r(12,65),b=r(3,9);return{q:`One exercise book costs ${nr(a)}. How many naira do ${b} books cost?`,a:a*b,w:`${nr(a)} × ${b} = ${nr(a*b)}`}});
use('p-3.4','1.3:1',
r=>{const a=r(23,89),b=10*r(2,9);return{q:`${a} × ${b} = ?`,a:a*b,w:`${a} × ${b/10} = ${a*b/10}. Then × 10: ${N(a*b)}`}},
r=>{const a=r(112,389),b=r(12,48);return{q:`${a} × ${b} = ?`,a:a*b,w:b%10?`${a} × ${b%10} = ${N(a*(b%10))} and ${a} × ${b-b%10} = ${N(a*(b-b%10))}. The total is ${N(a*b)}.`:`${a} × ${b/10} = ${N(a*b/10)}. Then × 10: ${N(a*b)}`}},
r=>{const a=r(23,480),b=r.of([100,200,300,500]);return{q:`${a} × ${b} = ?`,a:a*b,w:b===100?`Every digit moves 2 places to the left: ${N(a*b)}`:`${a} × ${b/100} = ${N(a*b/100)}. Then × 100: ${N(a*b)}`}},
r=>{const a=r(12,36),b=r(24,48);return{q:`A hall has ${a} rows with ${b} seats in each row. How many seats does it have?`,a:a*b,w:`${a} × ${b} = ${N(a*b)}`}});
use('p-3.5','0.6:0124','1.3:3');
use('p-3.6','0.6:3','1.3:24',
r=>{const b=r(12,25),c=r(12,40),d=r(1,b-1);return{q:`What is the remainder when you divide ${N(b*c+d)} by ${b}?`,a:d,w:`${b} × ${c} = ${N(b*c)}. ${N(b*c+d)} − ${N(b*c)} = ${d}`}},
r=>{const b=r(12,24),c=r(21,45);return{q:`${N(b*c)} oranges are packed in boxes of ${b}. How many boxes are full?`,a:c,w:`${N(b*c)} ÷ ${b} = ${c}`}});
use('p-3.7',
r=>{const a=r(4,15),b=r(3,6),n=nm(r);return{q:`${n} has ${a} mangoes. A friend has ${b} times as many. How many mangoes does the friend have?`,a:a*b,w:`${b} bars of ${a}: ${b} × ${a} = ${a*b}`}},
r=>{const u=r(6,15),b=r(2,6);return{q:`Two ropes are ${u*(b+1)} m long in all. One is ${b} times as long as the other. How many meters long is the short rope?`,a:u,w:`There are 1 + ${b} = ${b+1} equal bars. ${u*(b+1)} ÷ ${b+1} = ${u}`}},
r=>{const u=r(5,14),b=r(3,6);return{q:`A shirt costs ${b} times as much as a cap. The shirt costs ${nr(u*(b-1)*100)} more. How many naira does the cap cost?`,a:u*100,w:`${b} bars − 1 bar = ${b-1} bars. ${nr(u*(b-1)*100)} ÷ ${b-1} = ${nr(u*100)}`}},
'1.13:12');
use('p-3.8','1.13');
use('p-3.9','1.5:012',
r=>{const a=r(18,40),b=r(3,8),c=r(2,8);return{q:`${a} − (${b} + ${c}) = ?`,a:a-b-c,w:`Brackets first: ${b} + ${c} = ${b+c}. Then ${a} − ${b+c} = ${a-b-c}`}},
r=>{const d=r(2,5),a=d*r(2,6),b=r(6,12),c=r(2,5);return{q:`${a} ÷ ${d} × (${b} − ${c}) = ?`,a:a/d*(b-c),w:`Brackets first: ${b} − ${c} = ${b-c}. Then left to right: ${a} ÷ ${d} = ${a/d}, and ${a/d} × ${b-c} = ${a/d*(b-c)}`}});
// ---- 4 Factors, multiples and powers
const pr=[2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97];
use('p-4.1','1.4:1',
r=>{const a=r(4,12),k=r(4,9);return{q:`What is the ${k}th multiple of ${a}? (The 1st multiple is ${a}.)`,a:a*k,w:`${k} × ${a} = ${a*k}`}},
r=>{const a=r(4,9),k=r(3,9),o=[a*k,a*k+1,a*k+2,a*k-1];return{q:`Which number is a multiple of ${a}?`,a:o[0],o,w:`${a} × ${k} = ${a*k}`}},
r=>{const n=r.of([12,18,20,24,28,30,36,40,42,45]),f=[...Array(n).keys()].map(i=>i+1),y=f.filter(i=>n%i===0&&i>1&&i<n),x=f.filter(i=>n%i&&i<n);const a=r.of(y);return{q:`Which number is a factor of ${n}?`,a,o:[a,...r.mix(x).slice(0,3)],w:`${a} × ${n/a} = ${n}`}},
r=>{const a=r(3,9),b=r(6,12);return{q:`${a} × □ = ${a*b}. What factor goes in the box?`,a:b,w:`${a*b} ÷ ${a} = ${b}`}});
use('p-4.2','1.11');
use('p-4.3','1.4:02',
r=>{const i=r(3,20);return{q:`What is the next prime number after ${pr[i]}?`,a:pr[i+1],w:`Test each number after ${pr[i]}. ${pr[i+1]} is the first with only two factors, 1 and itself.`}},
r=>{const a=r(1,3),b=r(1,2),c=r.of([5,7,11]);return{q:`2${a>1?up(a):''} × 3${b>1?up(b):''} × ${c} = ?`,a:2**a*3**b*c,w:`${2**a} × ${3**b} = ${2**a*3**b}. Then ${2**a*3**b} × ${c} = ${2**a*3**b*c}`}},
r=>{const p=r.of([5,7,11,13]),k=r.of([2,3,6,4]);return{q:`What is the greatest prime factor of ${p*k}?`,a:p,w:`${p*k} = ${k} × ${p}. ${p} is prime, and the primes in ${k} are smaller.`}});
use('p-4.4','1.4:3',
r=>{const g=r(2,6),[a,b]=r.of([[2,3],[1,3],[3,4],[2,5],[1,4]]);return{q:`What is the greatest common factor (HCF) of ${g*a} and ${g*b}?`,a:g,w:`${g*a} = ${g} × ${a} and ${g*b} = ${g} × ${b}. ${a} and ${b} share no factor but 1.`}},
r=>{const g=r(3,12),[a,b,c]=r.of([[2,3,4],[1,2,3],[2,3,5],[3,4,5]]);return{q:`What is the greatest common factor of ${g*a}, ${g*b} and ${g*c}?`,a:g,w:`Divide each one by ${g}: ${a}, ${b} and ${c}. They share no factor but 1.`}},
'1.12:13');
use('p-4.5','1.4:4',
r=>{const[a,b]=r.of([[2,3],[3,4],[4,6],[3,5],[2,7],[6,8],[4,10],[6,9]]);return{q:`What is the least common multiple (LCM) of ${a} and ${b}?`,a:lcm(a,b),w:`Count in ${b}s until ${a} divides the number: ${lcm(a,b)}`}},
r=>{const[a,b,c]=r.of([[2,3,4],[2,3,5],[3,4,6],[2,5,6],[4,5,10],[3,6,9],[4,6,8],[2,4,7],[3,5,6]]),m=lcm(lcm(a,b),c);return{q:`What is the least common multiple of ${a}, ${b} and ${c}?`,a:m,w:`The LCM of ${a} and ${b} is ${lcm(a,b)}. The LCM of ${lcm(a,b)} and ${c} is ${m}.`}},
'1.12:02');
use('p-4.6','1.12');
use('p-4.7','1.14:0','9.1:0',
r=>{const a=r(2,10);return{q:`What is ${a} cubed (${a}${up(3)})?`,a:a**3,w:`${a} × ${a} × ${a} = ${N(a**3)}`}},
r=>{const a=r(2,9),b=r(2,5);return{q:`${a}${up(2)} + ${b}${up(3)} = ?`,a:a*a+b**3,w:`${a*a} + ${b**3} = ${a*a+b**3}`}},
r=>{const a=r(4,15);return{q:`Chairs stand in a square: ${a} rows with ${a} chairs in each row. How many chairs are there?`,a:a*a,w:`${a}${up(2)} = ${a} × ${a} = ${a*a}`}});
use('p-4.8','1.14:12','5.7:3',
r=>{const a=r(5,20);return{q:`A square has an area of ${a*a} ${cm2}. How many cm long is each side?`,a,w:`${a} × ${a} = ${a*a}`}},
r=>{const a=r(2,10),b=r(2,5);return{q:`Add the square root of ${a*a} and the cube root of ${b**3}. What do you get?`,a:a+b,w:`${a} × ${a} = ${a*a} and ${b} × ${b} × ${b} = ${b**3}. ${a} + ${b} = ${a+b}`}});
// ---- 5 Fractions
use('p-5.1','0.7:0',
r=>{const a=4*r(2,10);return{q:`What is a quarter of ${a}?`,a:a/4,w:`Share ${a} into 4 equal parts: ${a} ÷ 4 = ${a/4}`}},
r=>{const a=3*r(2,11);return{q:`What is a third of ${a}?`,a:a/3,w:`Share ${a} into 3 equal parts: ${a} ÷ 3 = ${a/3}`}},
r=>{const z=r.of([['halves',2],['thirds',3],['quarters',4]]),k=r(1,4);return{q:`How many ${z[0]} are in ${k} whole orange${k>1?'s':''}?`,a:z[1]*k,w:`1 whole has ${z[1]} ${z[0]}. ${k} × ${z[1]} = ${z[1]*k}`}},
r=>{const d=r(2,4),z=r(1,d-1),y=r.of(['cake','pizza','yam','loaf']);return{q:`A ${y} is cut into ${d} equal parts. ${z} ${z>1?'parts are':'part is'} eaten. What fraction is left?`,a:low(d-z,d),h:HS,s:1,w:`${d} − ${z} = ${d-z}, so ${d-z} out of ${d} equal parts ${d-z>1?'are':'is'} left.`}});
use('p-5.2','0.7:0134','4.2:1');use('p-5.3','4.9');use('p-5.4','4.1');
use('p-5.5','4.4:012','4.9:4',
r=>{const d=r(7,12),a=r(1,3),b=r(1,3),c=d-a-b>1?r(1,Math.min(3,d-a-b)):1;return{q:`${fr(a,d)} + ${fr(b,d)} + ${fr(c,d)} = ?`,a:low(a+b+c,d),h:HS,s:1,w:`The bottoms match, so add the tops: ${a} + ${b} + ${c} = ${a+b+c}. The sum is ${fr(a+b+c,d)}${gcd(a+b+c,d)>1?`, which is ${F(a+b+c,d)} in lowest terms`:''}.`}});
use('p-5.6','4.6');use('p-5.7','4.2:012','4.5:01');use('p-5.8','4.3:0123','4.5:3');
use('p-5.9','4.10:014','0.7:3',
r=>{const d=r(3,8),k=r(3,12),z=r(0,1),n=d*k;return{q:`${z?'Increase':'Decrease'} ${n} by ${F(1,d)}. What do you get?`,a:z?n+k:n-k,w:`${F(1,d)} of ${n} is ${k}. ${n} ${z?'+':'−'} ${k} = ${z?n+k:n-k}`}});
use('p-5.10','4.7');
// ---- 6 Decimals
use('p-6.1','5.1:0123',
r=>{const a=r(1,9),z=r(0,1);return{q:`Write ${a} ${z?'hundredth':'tenth'}${a>1?'s':''} as a decimal.`,a:z?a/100:a/10,w:`The first place after the point is tenths. The second is hundredths. So it is ${z?a/100:a/10}.`}});
use('p-6.2','5.1:1','5.2:0124');
use('p-6.3','5.3:0123',
r=>{const a=r(11,48)/10,b=r(3,9);return{q:`One bag of rice weighs ${a} kg. How many kg do ${b} bags weigh?`,a:D(a*b),w:`${a} × ${b} = ${D(a*b)}`}});
use('p-6.4','5.4');use('p-6.5','5.9');
// ---- 7 Percent
use('p-7.1','7.1');use('p-7.2','7.2');use('p-7.3','7.4');use('p-7.4','7.7');
// ---- 8 Ratio, proportion and speed
use('p-8.1','6.1:0134','6.2:1');use('p-8.2','6.6:0123','6.1:3');use('p-8.3','6.7:01','6.2:3','6.1:12');
use('p-8.4','6.7:234',
r=>{const a=r.of([12,20,24,30]),d=r.of([6,10,12,15]),b=r.of([15,18,20,30,40,60]);if(a*d%b||a===b)return null;return{q:`Food lasts ${a} children for ${d} days. How many days does the same food last ${b} children?`,a:a*d/b,w:`1 child: ${a} × ${d} = ${a*d} days. ${b} children: ${a*d} ÷ ${b} = ${a*d/b}`}},
r=>{const v=r.of([40,50,60,80]),t=r(2,6),w=r.of([30,60,80,100,120]);if(v*t%w||v===w)return null;return{q:`A trip takes ${t} hours at ${v} km per hour. How many hours does it take at ${w} km per hour?`,a:v*t/w,w:`The distance is ${v} × ${t} = ${v*t} km. ${v*t} ÷ ${w} = ${v*t/w}`}});
use('p-8.5','6.9:0134','6.5:4');
use('p-8.6','6.8:012','6.1:1',
r=>{const v=r.of([12,15,40,60,75,80]),t=r(2,6);return{q:`A ${v<20?'cyclist':'car'} goes ${v} km per hour for ${t} hours. How many km is that?`,a:v*t,w:`distance = speed × time: ${v} × ${t} = ${v*t}`}});
use('p-8.7','6.8:32','6.4:4','6.3:3',
r=>{const d=r(8,50),m=r.of([10,15,20,30]);return d*60/m>120||d*60/m<30?null:{q:`A car goes ${d} km in ${m} minutes. What is its speed in km per hour?`,a:d*60/m,w:`There are ${60/m} lots of ${m} minutes in 1 hour. ${d} × ${60/m} = ${d*60/m}`}});
// ---- 9 Money
use('p-9.1',
r=>{const a=25*r(9,60),z=r(0,1);return z?{q:`Change ${N(a)} kobo to naira.`,a:a/100,w:`100 kobo make ₦1. ${N(a)} ÷ 100 = ${(a/100).toFixed(a%100?2:0)}`}:{q:`How many kobo are in ₦${(a/100).toFixed(2)}?`,a,w:`₦1 is 100 kobo. ${(a/100).toFixed(2)} × 100 = ${N(a)}`}},
r=>{const a=50*r(4,16),b=50*r(2,9);return{q:`A book costs ${nr(a)} and a pen costs ${nr(b)}. How many naira do they cost together?`,a:a+b,w:`${nr(a)} + ${nr(b)} = ${nr(a+b)}`}},
r=>{const a=50*r(5,18);return{q:`You buy bread for ${nr(a)} and pay with a ₦1,000 note. How many naira is the change?`,a:1000-a,w:`₦1,000 − ${nr(a)} = ${nr(1000-a)}`}},
r=>{const c=[200,100,50,20,10],k=10*r(9,58);let l=k,n=0,s=[];for(const v of c){const m=Math.floor(l/v);if(m){s.push(m>1?`${m} × ₦${v}`:`₦${v}`);n+=m;l-=m*v}}return{q:`You can use ₦200, ₦100, ₦50, ₦20 and ₦10 notes. What is the smallest number of notes that makes ${nr(k)}?`,a:n,w:`Use the biggest notes first: ${s.join(' + ')}. That is ${n} note${n>1?'s':''}.`}},
'0.9:4');
use('p-9.2','7.8');
use('p-9.3','7.3:134',
r=>{const p=1000*r(4,30),d=r.of([5,10,20,25]);return{q:`A radio costs ${nr(p)}. The discount is ${d}%. How many naira do you pay?`,a:p*(100-d)/100,w:`${d}% of ${nr(p)} is ${nr(p*d/100)}. ${nr(p)} − ${nr(p*d/100)} = ${nr(p*(100-d)/100)}`}},
r=>{const p=10000*r(5,40),d=r(2,10);return{q:`An agent sells land for ${nr(p)} and gets a commission of ${d}%. How many naira is the commission?`,a:p*d/100,w:`${d}% of ${nr(p)} = ${nr(p*d/100)}`}});
use('p-9.4','7.5:0123',
r=>{const p=10000*r(2,9),s=r(3,10),t=r(2,5);return{q:`You borrow ${nr(p)} at ${s}% simple interest a year for ${t} years. How many naira do you pay back in all?`,a:p+p*s*t/100,w:`Interest: ${nr(p)} × ${s}% × ${t} = ${nr(p*s*t/100)}. Pay back ${nr(p)} + ${nr(p*s*t/100)} = ${nr(p+p*s*t/100)}`}});
use('p-9.5','7.10');
use('p-9.6','7.11:0123',
r=>{const s=250*r(3,8),k=r(6,18);return{q:`You save ${nr(s)} every week. How many weeks does it take to save ${nr(s*k)}?`,a:k,w:`${nr(s*k)} ÷ ${nr(s)} = ${k}`}});
// ---- 10 First algebra
use('p-10.1',
r=>{const a=r(12,60),b=r(12,60);return{q:`${a} + □ = ${a+b}. What number goes in the box?`,a:b,w:`Undo adding: ${a+b} − ${a} = ${b}`}},
r=>{const a=r(12,60),b=r(12,60);return{q:`□ − ${a} = ${b}. What number goes in the box?`,a:a+b,w:`Undo subtracting: ${b} + ${a} = ${a+b}`}},
r=>{const a=r(3,9),b=r(4,12);return{q:`${a} × □ = ${a*b}. What number goes in the box?`,a:b,w:`Undo multiplying: ${a*b} ÷ ${a} = ${b}`}},
r=>{const a=r(3,9),b=r(4,12);return{q:`□ ÷ ${a} = ${b}. What number goes in the box?`,a:a*b,w:`Undo dividing: ${b} × ${a} = ${a*b}`}},
r=>{const a=r(2,6),x=r(3,12),c=r(2,15);return{q:`${a} × □ + ${c} = ${a*x+c}. What number goes in the box?`,a:x,w:`Undo adding: ${a*x+c} − ${c} = ${a*x}. Undo multiplying: ${a*x} ÷ ${a} = ${x}`}});
use('p-10.2','3.4:02','3.1:014');use('p-10.3','3.3:01','10.1:013');
use('p-10.4','3.2:014',
r=>{const a=r(2,6),b=r(2,6),x=r(2,9),y=r(2,9);return{q:`What is ${co(a,'x')} + ${co(b,'y')} when x = ${x} and y = ${y}?`,a:a*x+b*y,w:`${a} × ${x} + ${b} × ${y} = ${a*x} + ${b*y} = ${a*x+b*y}`}},
r=>{const x=r(2,9),b=r(2,15);return{q:`What is x${up(2)} + ${b} when x = ${x}?`,a:x*x+b,w:`${x} × ${x} + ${b} = ${x*x} + ${b} = ${x*x+b}`}});
use('p-10.5','1.6:014','1.7:01');
use('p-10.6','3.5:02',
r=>{const a=r(2,7),x=r(3,12),b=r(2,12);if(a*x<=b)return null;return{q:`Solve ${co(a,X)} − ${b} = ${a*x-b}. What is ${X}?`,a:x,w:`Add ${b}: ${co(a,X)} = ${a*x}. Divide by ${a}: ${X} = ${x}`}},
r=>{const a=r(2,7),x=r(2,12),b=r(1,9);return{q:`Solve ${a}(${X} + ${b}) = ${a*(x+b)}. What is ${X}?`,a:x,w:`Divide by ${a}: ${X} + ${b} = ${x+b}. Subtract ${b}: ${X} = ${x}`}},
r=>{const a=r(2,7),k=r(2,9),b=r(2,12);return{q:`Solve ${fr('x',a)} + ${b} = ${k+b}. What is ${X}?`,a:a*k,w:`Subtract ${b}: ${fr('x',a)} = ${k}. Multiply by ${a}: ${X} = ${a*k}`}});
use('p-10.7','4.8:013','3.6:01');use('p-10.8','3.7');use('p-10.9','3.8');use('p-10.10','3.9');
// ---- 11 Integers and number bases
use('p-11.1','2.1');use('p-11.2','2.2:012','2.3:02');use('p-11.3','2.4');use('p-11.4','9.4');
// ---- 12 Measuring and time
use('p-12.1','12.1:0123','6.4:0');
use('p-12.2','6.4:12',
r=>{const a=r(12,95)/10;return{q:`How many grams are in ${a} kilograms?`,a:Math.round(a*1000),w:`1 kilogram is 1,000 grams. ${a} × 1,000 = ${N(Math.round(a*1000))}`}},
r=>{const c=r.of([200,250,500]),l=r(2,6);return{q:`A jug holds ${l} liters. How many cups of ${c} milliliters can you fill from it?`,a:l*1000/c,w:`${l} liters is ${N(l*1000)} milliliters. ${N(l*1000)} ÷ ${c} = ${l*1000/c}`}},
r=>{const a=r(18,28),b=r(3,12);return{q:`It is ${a}°C in the morning. By noon it is ${b}°C warmer. What is the temperature at noon, in °C?`,a:a+b,w:`${a} + ${b} = ${a+b}`}});
use('p-12.3','0.8');use('p-12.4','12.2:0123','6.3:3');
// ---- 13 Perimeter, area and volume
use('p-13.1','12.3');
use('p-13.2','12.4:01','12.5:4',
r=>{const a=r(3,15);return{q:`A square has sides of ${a} cm. How many ${cm2} is its area?`,a:a*a,w:`${a} × ${a} = ${a*a}`}},
r=>{const a=r(3,8),b=r(3,8),c=500*r(4,12);return{q:`Carpet costs ${nr(c)} for each square meter. How many naira does it cost to cover a room ${a} m by ${b} m?`,a:a*b*c,w:`Area: ${a} × ${b} = ${a*b} square meters. ${a*b} × ${nr(c)} = ${nr(a*b*c)}`}});
use('p-13.3','12.5:01',
r=>{const b=2*r(2,9),h=r(3,12);return{q:`A triangle has an area of ${b*h/2} ${cm2} and a base of ${b} cm. How many cm is its height?`,a:h,w:`Twice the area is ${b*h}. ${b*h} ÷ ${b} = ${h}`}},
r=>{const b=r(4,15),h=r(3,12);return{q:`A parallelogram has an area of ${b*h} ${cm2} and a base of ${b} cm. How many cm is its height?`,a:h,w:`area = base × height, so ${b*h} ÷ ${b} = ${h}`}},
r=>{const a=2*r(2,8),b=r(3,12);return{q:`The two short sides of a right triangle are ${a} cm and ${b} cm. How many ${cm2} is its area?`,a:a*b/2,w:`Half of ${a} × ${b} = ${a*b} is ${a*b/2}`}});
const ta=r=>{const a=r(4,12),b=a+2*r(1,4),h=r(3,10);return[a,b,h,(a+b)*h/2]};
use('p-13.4','12.5:2',
r=>{const[a,b,h,s]=ta(r);return{q:`A trapezoid has parallel sides of ${a} cm and ${b} cm. Its area is ${s} ${cm2}. How many cm is its height?`,a:h,w:`Half the sum of the parallel sides is ${(a+b)/2}. ${s} ÷ ${(a+b)/2} = ${h}`}},
r=>{const[a,b,h,s]=ta(r);return{q:`A trapezoid has an area of ${s} ${cm2} and a height of ${h} cm. One parallel side is ${a} cm. How many cm is the other?`,a:b,w:`Twice the area is ${2*s}. ${2*s} ÷ ${h} = ${a+b}, the sum of the parallel sides. ${a+b} − ${a} = ${b}`}},
'12.3:2','12.4:1');
use('p-13.5','12.4:24','12.3:3',
r=>{const a=r(8,16),b=r(7,12),c=r(2,5),d=r(2,5);return{q:`A card is ${a} cm by ${b} cm. A hole ${c} cm by ${d} cm is cut out of it. How many ${cm2} of card are left?`,a:a*b-c*d,w:`${a} × ${b} = ${a*b}. ${c} × ${d} = ${c*d}. ${a*b} − ${c*d} = ${a*b-c*d}`}},
r=>{const a=2*r(3,7),b=r(4,9),h=r(3,8);return{q:`A shape is a rectangle ${a} cm by ${b} cm with a triangle on top. The triangle has a base of ${a} cm and a height of ${h} cm. How many ${cm2} is the whole area?`,a:a*b+a*h/2,w:`Rectangle: ${a} × ${b} = ${a*b}. Triangle: half of ${a} × ${h} = ${a*h/2}. Total: ${a*b+a*h/2}`}});
use('p-13.6','12.6:014',
r=>{const k=7*r(1,9);return{q:`A circle has a radius of ${k} cm. How many cm is its circumference? Use π = ${pi}.`,a:44*k/7,w:`2 × ${pi} × ${k} = ${44*k/7}`}},
r=>{const k=7*r(1,12);return{q:`The circumference of a circle is ${22*k/7} cm. How many cm is its diameter? Use π = ${pi}.`,a:k,w:`${22*k/7} ÷ ${pi} = ${22*k/7} × ${F(7,22)} = ${k}`}});
use('p-13.7','12.6:23','12.7:0',
r=>{const k=7*r(1,6);return{q:`A circle has a diameter of ${2*k} cm. How many ${cm2} is its area? Use π = ${pi}.`,a:22*k*k/7,w:`The radius is ${k}. ${pi} × ${k} × ${k} = ${N(22*k*k/7)}`}},
r=>{const k=7*r(1,6);return{q:`A half circle has a radius of ${k} cm. How many ${cm2} is its area? Use π = ${pi}.`,a:11*k*k/7,w:`The whole circle is ${N(22*k*k/7)}. Half of it is ${N(11*k*k/7)}.`}});
use('p-13.8','12.10:0123',
r=>{const a=r(2,12);return{q:`A cube has sides of ${a} cm. How many ${cm3} is its volume?`,a:a**3,w:`${a} × ${a} × ${a} = ${N(a**3)}`}});
use('p-13.9','12.11:024',
r=>{const k=7*r(1,3),h=r(3,12);return{q:`A cylinder is ${2*k} cm across and ${h} cm high. How many ${cm3} is its volume? Use π = ${pi}.`,a:22*k*k/7*h,w:`The radius is ${k}. Base area: ${pi} × ${k} × ${k} = ${N(22*k*k/7)}. Volume: ${N(22*k*k/7)} × ${h} = ${N(22*k*k/7*h)}`}},
r=>{const k=7*r(1,3),h=2*r(2,8);return{q:`A cylinder with a radius of ${k} cm and a height of ${h} cm is half full of water. How many ${cm3} of water are in it? Use π = ${pi}.`,a:11*k*k/7*h,w:`Full: ${pi} × ${k} × ${k} × ${h} = ${N(22*k*k/7*h)}. Half: ${N(11*k*k/7*h)}`}});
use('p-13.10','12.9:012','12.4:3','12.11:1');
// ---- 14 Shapes, angles and position
use('p-14.1','11.7:0123','11.5:0');
use('p-14.2','12.8:013',
r=>{const z=r.of([['cube','faces',6],['cube','edges',12],['cube','corners',8],['square pyramid','faces',5],['square pyramid','edges',8],['square pyramid','corners',5],['triangular prism','faces',5],['triangular prism','edges',9],['triangular prism','corners',6],['cylinder','flat faces',2],['cone','flat faces',1]]);return{q:`How many ${z[1]} does a ${z[0]} have?`,a:z[2],w:`Point to each one and count: ${z[2]}`}},
r=>{const z=r.of([['a can of milk','cylinder'],['a football','sphere'],['a brick','cuboid'],['a party hat with a round open end','cone'],['a box with 6 equal square faces','cube'],['a tent with 2 triangles and 3 rectangles','triangular prism'],['an orange','sphere'],['a water pipe','cylinder']]),o=['cylinder','sphere','cuboid','cone','cube','triangular prism'];return{q:`Which solid is most like ${z[0]}?`,a:z[1],o:[z[1],...r.mix(o.filter(x=>x!==z[1]&&!(z[1]==='cube'&&x==='cuboid'))).slice(0,3)],w:`It has the shape of a ${z[1]}.`}});
const Q4=[['square',2,4],['rectangle',2,4],['parallelogram that is not a rectangle',2,0],['rhombus that is not a square',2,0],['trapezoid with no right angles',1,0],['regular hexagon',3,0],['equilateral triangle',0,0],['right triangle',0,1],['regular octagon',4,0]];
use('p-14.3',
r=>{const z=r.of(Q4);return{q:`How many pairs of parallel sides does a ${z[0]} have?`,a:z[1],w:z[1]?`Parallel sides stay the same distance apart. There ${z[1]>1?`are ${z[1]} such pairs`:'is 1 such pair'}.`:'All its sides meet when you make them longer, so no two are parallel.'}},
r=>{const z=r.of(Q4);return{q:`How many right angles does a ${z[0]} have?`,a:z[2],w:z[2]?`Test each corner with the corner of a sheet of paper: ${z[2]}`:'Test each corner with the corner of a sheet of paper. None of them match.'}},
r=>{const z=r.of([['a flagpole','vertical'],['a level floor','horizontal'],['the top of still water','horizontal'],['a string with a stone hanging from it','vertical'],['a door frame’s side','vertical'],['a shelf that books rest on','horizontal'],['a lift going up','vertical']]);return{q:`Is this horizontal or vertical: ${z[0]}?`,a:z[1],o:['horizontal','vertical'],w:z[1]==='vertical'?'Vertical means straight up and down.':'Horizontal means level, like the horizon.'}},
r=>{const z=r.of([['the two rails of a straight train track','parallel'],['the two long edges of a ruler','parallel'],['two sides that meet at a corner of a square','perpendicular'],['a flagpole and the level ground','perpendicular'],['the hands of a clock at 3:00','perpendicular'],['the opposite sides of a door','parallel'],['the lines on a page of writing paper','parallel']]);return{q:`Are these parallel or perpendicular: ${z[0]}?`,a:z[1],o:['parallel','perpendicular'],w:z[1]==='parallel'?'They stay the same distance apart and never meet.':'They meet at a right angle.'}},
r=>{const[a,b,c]=r.of([['a','b','c'],['p','q','r'],['k','m','n']]),z=r(0,2);return z===0?{q:`Line ${a} is parallel to line ${b}. Line ${b} is parallel to line ${c}. How do lines ${a} and ${c} meet?`,a:'They never meet',o:['They never meet','At a right angle','At 45°'],w:`${a} and ${c} both go the same way as ${b}, so they are parallel.`}:z===1?{q:`Line ${a} is parallel to line ${b}. Line ${b} is perpendicular to line ${c}. How do lines ${a} and ${c} meet?`,a:'At a right angle',o:['They never meet','At a right angle','At 45°'],w:`${a} goes the same way as ${b}, so ${c} crosses it at 90° too.`}:{q:`On a flat page, lines ${a} and ${b} are both perpendicular to line ${c}. How do lines ${a} and ${b} meet?`,a:'They never meet',o:['They never meet','At a right angle','At 45°'],w:`Both cross ${c} at 90°, so they go the same way. They are parallel.`}});
const cp=['north','east','south','west'];
use('p-14.4','11.1:12',
r=>{const s=r(1,12),z=r.of([['a quarter turn',3],['a half turn',6],['three quarters of a turn',9]]),a=(s+z[1]-1)%12+1;return{q:`A clock hand points to ${s}. It makes ${z[0]} clockwise. What number does it point to now?`,a,w:`${z[0][0].toUpperCase()+z[0].slice(1)} is ${z[1]} numbers forward: ${a}`}},
r=>{const s=r(0,3),k=r(1,3),t=['','a quarter turn','a half turn','three quarters of a turn'][k];return{q:`You face ${cp[s]} and make ${t} clockwise. Which way do you face now?`,a:cp[(s+k)%4],o:cp,w:`Clockwise goes north, east, south, west. Move ${k} step${k>1?'s':''} from ${cp[s]}.`}},
r=>{const a=r(3,9),b=r(1,a-1),e=r(2,8),f=r(0,1);return{q:`You walk ${a} blocks ${f?'north':'east'}, then ${b} block${b>1?'s':''} ${f?'south':'west'}. How many blocks are you from the start?`,a:a-b,w:`The second walk goes back the way you came: ${a} − ${b} = ${a-b}`}});
use('p-14.5','11.1:01',
r=>{const a=r(1,8),k=r(1,4);return{q:`The hour hand of a clock goes from ${a} to ${a+k}. How many degrees does it turn?`,a:30*k,w:`Each hour is 360 ÷ 12 = 30 degrees. ${k} × 30 = ${30*k}`}},
r=>{const z=r.of(['acute','obtuse','reflex']),g={acute:r(12,84),obtuse:r(96,174),reflex:r(190,350)};return{q:`Which angle is ${z==='acute'?'acute':z==='obtuse'?'obtuse':'reflex'}?`,a:g[z]+'°',o:Object.values(g).map(v=>v+'°').concat('90°'),w:`Acute is less than 90°. Obtuse is between 90° and 180°. Reflex is between 180° and 360°.`}},
r=>{const d=r.of([2,3,4,5,6,8,9,10,12]);return{q:`How many degrees is ${F(1,d)} of a full turn?`,a:360/d,w:`A full turn is 360°. 360 ÷ ${d} = ${360/d}`}});
use('p-14.6','11.2:0123',
r=>{const a=r(25,80);return{q:`Two angles make a right angle. One is ${a}°. How many degrees is the other?`,a:90-a,w:`90 − ${a} = ${90-a}`}});
use('p-14.7','11.4:012',
r=>{const a=r(15,75);return{q:`A right triangle has an angle of ${a}°. How many degrees is its third angle?`,a:90-a,w:`180 − 90 − ${a} = ${90-a}`}},
r=>{const z=r.of(['acute','right','obtuse']);const v=z==='right'?(a=>[90,a,90-a])(r(20,44)):z==='obtuse'?(a=>{const b=r(15,30);return[a,b,180-a-b]})(r(100,130)):(a=>{const b=r(55,70);return[a,b,180-a-b]})(r(55,70));return{q:`A triangle has angles of ${r.mix(v).join('°, ')}°. Name it by its angles.`,a:z,o:['acute','right','obtuse'],w:`The largest angle is ${Math.max(...v)}°, so the triangle is ${z}.`}});
use('p-14.8','11.6:0124','11.5:2');use('p-14.9','5.8');
use('p-14.10','8.1:0123',
r=>{const x=r(-3,4),y=r(-3,4),a=r(2,6),b=r(2,6),s=r.of([1,-1]),t=r.of([1,-1]),p=(u,v)=>`(${N(u)}, ${N(v)})`,A=p(x+s*a,y+t*b);return{q:`The point ${p(x,y)} slides ${a} ${s>0?'right':'left'} and ${b} ${t>0?'up':'down'}. Where is it now?`,a:A,o:[A,p(x-s*a,y+t*b),p(x+s*a,y-t*b),p(x+t*b,y+s*a)],w:`${N(x)} ${s>0?'+':'−'} ${a} = ${N(x+s*a)} and ${N(y)} ${t>0?'+':'−'} ${b} = ${N(y+t*b)}`}});
use('p-14.11','12.1:4','11.7:4',
r=>{const n=r(3,9);return{q:`${n} equal squares sit side by side in one row. How many rectangles of every size can you find? Count the squares too.`,a:n*(n+1)/2,w:`${[...Array(n).keys()].map(i=>n-i).join(' + ')} = ${n*(n+1)/2}`}},
r=>{const n=r(3,9);return{q:`Stairs are built from blocks. The bottom layer has ${n} blocks, and each layer above has 1 block fewer. The top layer has 1 block. How many blocks are there?`,a:n*(n+1)/2,w:`${[...Array(n).keys()].map(i=>n-i).join(' + ')} = ${n*(n+1)/2}`}},
r=>{const n=r(2,8);return{q:`A big triangle is cut by ${n-1} straight line${n>2?'s':''} from its top corner to its base. How many triangles of every size can you find?`,a:n*(n+1)/2,w:`The base has ${n} parts. ${[...Array(n).keys()].map(i=>n-i).join(' + ')} = ${n*(n+1)/2}`}});
// ---- 15 Data and chance
use('p-15.1','14.1:01','14.2:012');
use('p-15.2','14.2:3',
r=>{const a=r(4,12),b=r(4,12),c=r(4,12);return{q:`A block diagram has ${a+b+c} blocks in 3 columns. Two columns have ${a} and ${b} blocks. How many blocks are in the third?`,a:c,w:`${a+b+c} − ${a} − ${b} = ${c}`}},
r=>{const a=r(6,15),b=r(6,15),t=a+b+r(5,20);return{q:`A table shows ${t} children. ${a} boys and ${b} girls like maths. How many children do not like maths?`,a:t-a-b,w:`${a} + ${b} = ${a+b} like maths. ${t} − ${a+b} = ${t-a-b}`}},
r=>{const b=r(12,25),c=r(3,b-3),t=b+r(12,25),d=r(3,t-b-2);return{q:`There are ${t} pupils and ${b} of them are boys. ${d} girls walk to school. The other girls ride. How many girls ride?`,a:t-b-d,w:`Girls: ${t} − ${b} = ${t-b}. Girls who ride: ${t-b} − ${d} = ${t-b-d}`}},
r=>{const n=r.of([20,24,30,36,40]),k=r(3,n/2);return{q:`A two-way table shows ${n} cars. ${k} of them are red. What fraction of the cars are red?`,a:low(k,n),h:HS,s:1,w:`${fr(k,n)}${gcd(k,n)>1?` = ${F(k,n)}`:' is in lowest terms already'}`}});
use('p-15.3','8.3:01','8.4:012');use('p-15.4','14.2:4','7.6:0234');
use('p-15.5','1.8:04','14.3:03',
r=>{const n=r(4,9),m=r(8,40);return{q:`The mean of ${n} numbers is ${m}. What do the numbers add up to?`,a:n*m,w:`total = mean × how many: ${m} × ${n} = ${n*m}`}});
use('p-15.6','1.8:123','14.3:24');use('p-15.7','14.6');
use('p-15.8','14.5:4','14.7:23',
r=>{const a=r(2,6),b=r(2,6);return{q:`You choose 1 of ${a} shirts and 1 of ${b} caps. How many different ways can you choose?`,a:a*b,w:`Each shirt goes with ${b} caps: ${a} × ${b} = ${a*b}`}},
r=>{const b=r(3,9),a=r(4,15),c=r(4,15);return{q:`${a+b} children have a cat. ${b} of these children have a dog too. How many have a cat but no dog?`,a,w:`${a+b} − ${b} = ${a}`}});
// ---- SS review chapter: the harder skills of each Volume 1 chapter
Object.entries({1:'0.5:2 0.6:3 0.6:4 0.7:1 0.8:3',2:'1.2:3 1.3:4 1.4:3 1.5:4 1.9:3',3:'2.2:3 2.3:3 2.4:4 2.5:4 2.6:3',4:'3.2:2 3.4:4 3.5:2 3.6:1 3.10:1',5:'4.4:2 4.2:2 4.5:4 4.7:2 4.8:3',6:'5.3:3 5.4:2 5.5:3 5.7:4 5.9:3',7:'6.2:3 6.6:1 6.7:2 6.8:3 6.9:0',8:'7.2:3 7.4:4 7.5:1 7.8:3 7.10:3',9:'8.1:1 8.2:2 8.2:4 8.4:2 8.5:0',10:'9.1:4 9.2:4 9.3:3 9.5:4 9.8:0',11:'10.1:2 10.4:2 10.5:2 10.7:1 10.9:2',12:'11.2:4 11.3:2 11.4:3 11.6:3 11.12:1',13:'12.5:2 12.7:1 12.10:4 12.11:2 12.12:0',14:'13.1:2 13.2:1 13.3:1 13.4:1 13.5:0',15:'14.3:0 14.4:4 14.5:4 14.6:4 14.7:2'}).forEach(([n,l])=>use('s-0.'+n,...l.split(' ')))})();
