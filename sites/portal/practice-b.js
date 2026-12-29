// Practice makers for Volume 1, chapters 4 to 7.
(()=>{const{gcd,lcm,D,N,P,$,fr,rt,mx,up,F,X,Y,v_,co,T,words,yn,NAMES,low,H,HS}=PRACTICE.u,A=PRACTICE.add,nm=r=>r.of(NAMES);
const HM='Write a fraction, such as 7/3, or a mixed number, such as 2 1/3.',val=s=>s.split('/').reduce((a,b)=>a/b);
// A proper fraction in lowest terms with a denominator from the list
const pf=(r,ds)=>{const b=r.of(ds);let a;do a=r(1,b-1);while(gcd(a,b)>1);return[a,b]},M=(a,b)=>a>b&&a%b?mx(a/b|0,a%b,b):F(a,b),two=(a,b)=>{const[p,q]=low(a,b).split('/').map(Number);return q&&p>q?`${F(a,b)} = ${M(p,q)}`:F(a,b)};
// ---- 4 Fractions
A('4.1',
r=>{const[a,b]=pf(r,[3,4,5,6,8,9]),k=r(2,9);return{q:`Write ${fr(a*k,b*k)} in lowest terms.`,a:`${a}/${b}`,s:1,h:HS,w:`Divide the top and the bottom by ${k}: ${fr(a,b)}`}},
r=>{const[a,b]=pf(r,[5,7,8,9,11]),k=r(2,7);return{q:`${fr(a,b)} = ${fr(a*k,'?')}. What is the missing number?`,a:b*k,w:`${a} × ${k} = ${a*k}, so ${b} × ${k} = ${b*k}`}},
r=>{const w=r(2,6),[a,b]=pf(r,[3,4,5,6,8]);return{q:`Write ${mx(w,a,b)} as an improper fraction.`,a:`${w*b+a}/${b}`,h:H,w:`${w} × ${b} + ${a} = ${w*b+a}. Put it over ${b}.`}},
r=>{const w=r(2,7),[a,b]=pf(r,[3,4,5,6,8,9]);return{q:`Write ${fr(w*b+a,b)} as a mixed number.`,a:mx(w,a,b),o:[mx(w+1,a,b),mx(a,w,b),mx(w-1,a,b)],w:`${w*b+a} ÷ ${b} = ${w} remainder ${a}`}},
r=>{const c=r.mix([[1,2],[3,8],[5,12],[2,3],[3,4],[5,6],[7,12],[5,8],[1,3],[1,4]]).slice(0,4),m=c.reduce((p,q)=>q[0]/q[1]>p[0]/p[1]?q:p);return{q:'Which fraction is the greatest?',a:fr(...m),o:c.map(x=>fr(...x)),w:`Write each one with 24 at the bottom: ${c.map(x=>fr(x[0]*24/x[1],24)).join(', ')}`}});
A('4.2',
r=>{const[a,b]=pf(r,[3,4,5,7]),[c,d]=pf(r,[4,5,7,8]);return{q:`${fr(a,b)} × ${fr(c,d)} = ?`,a:low(a*c,b*d),s:1,h:HS,w:`Multiply the tops and the bottoms: ${fr(a*c,b*d)}${gcd(a*c,b*d)>1?` = ${F(a*c,b*d)}`:''}`}},
r=>{const[a,b]=pf(r,[3,4,5,6,8]),k=r(3,9);return{q:`What is ${fr(a,b)} of ${b*k}?`,a:a*k,w:`${b*k} ÷ ${b} = ${k}. ${k} × ${a} = ${a*k}`}},
r=>{const p=r(2,5),q=r(2,5),a=r.of([1,3,5,7]),b=r.of([5,7,11,13]);const A1=a*p,B1=b*q,C1=q*r(1,2),D1=p*r(2,3);return C1===D1||A1===B1?null:{q:`${fr(A1,B1)} × ${fr(C1,D1)} = ?`,a:low(A1*C1,B1*D1),s:1,h:HS,w:`Cancel first, or multiply and simplify: ${fr(A1*C1,B1*D1)}${gcd(A1*C1,B1*D1)>1?` = ${F(A1*C1,B1*D1)}`:''}`}},
r=>{const[a,b]=pf(r,[3,4,5,6]),[c,d]=pf(r,[5,7,8,9]),z=r(0,1);return{q:z?`(−${fr(a,b)})(−${fr(c,d)}) = ?`:`−${fr(a,b)} × ${fr(c,d)} = ?`,a:low((z?1:-1)*a*c,b*d),s:1,h:HS,w:`${z?'Same signs give a positive':'Different signs give a negative'}: ${F((z?1:-1)*a*c,b*d)}`}},
r=>{const[a,b]=pf(r,[2,3,4,5,6,7]),e=r(2,3),z=r(0,1);return{q:`(${z?'−':''}${fr(a,b)})${up(e)} = ?`,a:`${(z?-a:a)**e}/${b**e}`,h:H,w:`Use it as a factor ${e} times. Top: ${N((z?-a:a)**e)}. Bottom: ${b**e}`}});
const flipw=(a,b,c,d)=>`Multiply by the reciprocal: ${fr(a,b)} × ${fr(d,c)} = ${F(a*d,b*c)}`;
A('4.3',
r=>{const[a,b]=pf(r,[3,4,5]),k=r(2,4);return{q:`${fr(a,b)} ÷ ${fr(1,b*k)} = ?`,a:a*k,w:flipw(a,b,1,b*k)}},
r=>{const[a,b]=pf(r,[3,4,5,7]),[c,d]=pf(r,[4,5,7,8]);return{q:`${fr(a,b)} ÷ ${fr(c,d)} = ?`,a:low(a*d,b*c),s:1,h:HS,w:flipw(a,b,c,d)}},
r=>{const[c,d]=pf(r,[3,4,5,6]),k=r(1,5)*c;return{q:`${k} ÷ ${fr(c,d)} = ?`,a:k/c*d,w:`${k} × ${fr(d,c)} = ${fr(k*d,c)} = ${k/c*d}`}},
r=>{const[a,b]=pf(r,[3,4,5,7,8]),k=r(2,9);return{q:`${fr(a,b)} ÷ ${k} = ?`,a:low(a,b*k),s:1,h:HS,w:`${fr(a,b)} × ${fr(1,k)} = ${F(a,b*k)}`}},
r=>{const[a,b]=pf(r,[2,3,4,5]),[c,d]=pf(r,[3,5,6,8]),z=r(0,1);return{q:`−${fr(a,b)} ÷ ${z?`(−${fr(c,d)})`:fr(c,d)} = ?`,a:low((z?1:-1)*a*d,b*c),s:1,h:HS,w:`${z?'Same signs: positive.':'Different signs: negative.'} ${fr(a,b)} × ${fr(d,c)} = ${F(a*d,b*c)}, so the answer is ${F((z?1:-1)*a*d,b*c)}`}});
const lcd=(a,b,c,d,s)=>{const l=lcm(b,d),t=a*l/b+s*c*l/d;return`Use ${l} at the bottom: ${fr(a*l/b,l)} ${s>0?'+':'−'} ${fr(c*l/d,l)} = ${t<0?'−':''}${fr(Math.abs(t),l)}${gcd(t,l)>1?` = ${F(t,l)}`:''}`};
A('4.4',
r=>{const b=r.of([5,7,9,11,12]),a=r(1,b-2),c=r(1,b-1-a);return{q:`${fr(a,b)} + ${fr(c,b)} = ?`,a:low(a+c,b),s:1,h:HS,w:`The bottoms match, so add the tops: ${fr(a+c,b)}${gcd(a+c,b)>1?` = ${F(a+c,b)}`:''}`}},
r=>{const[a,b]=pf(r,[2,3,4]),[c,d]=pf(r,[5,6,8]);return{q:`${fr(a,b)} + ${fr(c,d)} = ?`,a:low(a*d+b*c,b*d),s:1,h:HS+' A mixed number is fine too.',w:lcd(a,b,c,d,1)}},
r=>{let a,b,c,d;do{[a,b]=pf(r,[4,5,6,8,12]);[c,d]=pf(r,[3,4,6,10])}while(b===d||a/b<=c/d);return{q:`${fr(a,b)} − ${fr(c,d)} = ?`,a:low(a*d-b*c,b*d),s:1,h:HS,w:lcd(a,b,c,d,-1)}},
r=>{let a,b,c,d;do{[a,b]=pf(r,[3,4,5,6]);[c,d]=pf(r,[2,4,6,8])}while(b===d||a*d===b*c);return{q:`−${fr(a,b)} + ${fr(c,d)} = ?`,a:low(-a*d+b*c,b*d),s:1,h:HS,w:(l=>`Use ${l} at the bottom: −${fr(a*l/b,l)} + ${fr(c*l/d,l)} = ${F(-a*d+b*c,b*d)}`)(lcm(b,d))}},
r=>{let a,b,c,d;do{[a,b]=pf(r,[3,4,5,6]);[c,d]=pf(r,[2,4,6,8])}while(b===d);return{q:`${fr(a,b)} − (−${fr(c,d)}) = ?`,a:low(a*d+b*c,b*d),s:1,h:HS+' A mixed number is fine too.',w:`Taking away a negative is adding. ${lcd(a,b,c,d,1)}`}});
A('4.5',
r=>{const b=r.of([2,3,4,5]),w=r(1,4),k=r(2,4)*b;return{q:`${mx(w,1,b)} × ${k} = ?`,a:(w*b+1)*k/b,w:`${mx(w,1,b)} = ${fr(w*b+1,b)}. ${fr(w*b+1,b)} × ${k} = ${(w*b+1)*k/b}`}},
r=>{const w=r(1,4),[a,b]=pf(r,[2,3,4,5]),[c,d]=pf(r,[3,4,5,7]),t=w*b+a;return{q:`${mx(w,a,b)} × ${fr(c,d)} = ?`,a:low(t*c,b*d),s:1,h:HM,w:`${fr(t,b)} × ${fr(c,d)} = ${two(t*c,b*d)}`}},
r=>{const w=r(1,3),[a,b]=pf(r,[2,3,4,5]),v=r(1,3),[c,d]=pf(r,[2,3,4,5]),t=w*b+a,u=v*d+c;return{q:`${mx(w,a,b)} × ${mx(v,c,d)} = ?`,a:low(t*u,b*d),s:1,h:HM,w:`${fr(t,b)} × ${fr(u,d)} = ${two(t*u,b*d)}`}},
r=>{const w=r(1,5),[a,b]=pf(r,[2,3,4,5]),k=r(2,6),t=w*b+a;return{q:`${mx(w,a,b)} ÷ ${k} = ?`,a:low(t,b*k),s:1,h:HM,w:`${fr(t,b)} × ${fr(1,k)} = ${two(t,b*k)}`}},
r=>{const w=r(1,4),[a,b]=pf(r,[2,3,4,5]),v=r(1,2),[c,d]=pf(r,[2,3,4,5]),t=w*b+a,u=v*d+c;return{q:`${mx(w,a,b)} ÷ ${mx(v,c,d)} = ?`,a:low(t*d,b*u),s:1,h:HM,w:`${fr(t,b)} ÷ ${fr(u,d)} = ${fr(t,b)} × ${fr(d,u)} = ${two(t*d,b*u)}`}});
A('4.6',
r=>{const b=r.of([5,7,8,9]),a=r(1,b-2),c=r(1,b-1-a),w=r(1,5),v=r(1,5);return{q:`${mx(w,a,b)} + ${mx(v,c,b)} = ?`,a:low((w+v)*b+a+c,b),s:1,h:HM,w:`Wholes: ${w+v}. Fractions: ${fr(a+c,b)}. Together: ${M((w+v)*b/gcd(a+c,b)+(a+c)/gcd(a+c,b),b/gcd(a+c,b))}`}},
r=>{let a,b,c,d;do{[a,b]=pf(r,[3,4,5,8]);[c,d]=pf(r,[2,4,6])}while(b===d||a/b+c/d<=1);const w=r(1,5),v=r(1,5),l=lcm(b,d),t=a*l/b+c*l/d;return{q:`${mx(w,a,b)} + ${mx(v,c,d)} = ?`,a:low((w+v)*l+t,l),s:1,h:HM,w:`Fractions: ${fr(a*l/b,l)} + ${fr(c*l/d,l)} = ${fr(t,l)}, which is more than 1. The total is ${(([p,q])=>q?M(+p,+q):p)(low((w+v)*l+t,l).split('/'))}`}},
r=>{let a,b,c,d;do{[a,b]=pf(r,[4,5,6,8,10]);[c,d]=pf(r,[2,3,4])}while(b===d||a/b<=c/d);const v=r(1,4),w=v+r(1,4),l=lcm(b,d),t=a*l/b-c*l/d;return{q:`${mx(w,a,b)} − ${mx(v,c,d)} = ?`,a:low((w-v)*l+t,l),s:1,h:HM,w:`Wholes: ${w} − ${v} = ${w-v}. Fractions: ${fr(a*l/b,l)} − ${fr(c*l/d,l)} = ${fr(t,l)}${gcd(t,l)>1?` = ${F(t,l)}`:''}`}},
r=>{const[a,b]=pf(r,[3,4,5,8]),v=r(1,4),w=v+r(2,5);return{q:`${w} − ${mx(v,a,b)} = ?`,a:low((w-v)*b-a,b),s:1,h:HM,w:`Write ${w} as ${mx(w-1,b,b)}. Then ${w-1} − ${v} = ${w-1-v} and ${fr(b,b)} − ${fr(a,b)} = ${fr(b-a,b)}`}},
r=>{let a,b,c,d;do{[a,b]=pf(r,[3,4,5,6]);[c,d]=pf(r,[2,3,4,8])}while(b===d||a/b>=c/d);const v=r(1,4),w=v+r(2,5),l=lcm(b,d),x=a*l/b,y=c*l/d;return{q:`${mx(w,a,b)} − ${mx(v,c,d)} = ?`,a:low((w-v)*l+x-y,l),s:1,h:HM,w:`${mx(w,x,l)} − ${mx(v,y,l)}. Regroup: ${mx(w-1,x+l,l)} − ${mx(v,y,l)} = ${(([p,q])=>M(+p,+q))(low((w-v)*l+x-y,l).split('/'))}`}});
A('4.7',
r=>{const[a,b]=pf(r,[2,3,4]),[c,d]=pf(r,[3,4,5]),k=r(2,4);const p=low(c*k,d),[x,y=1]=p.split('/').map(Number);return{q:`${fr(a,b)} + ${fr(c,d)} × ${k} = ?`,a:low(a*y+x*b,b*y),s:1,h:HM,w:`Multiply first: ${fr(c,d)} × ${k} = ${F(x,y)}. Then ${fr(a,b)} + ${F(x,y)} = ${two(a*y+x*b,b*y)}`}},
r=>{let a,b,c,d;do{[a,b]=pf(r,[3,4,5,6]);[c,d]=pf(r,[2,3,4,6])}while(b===d||a/b<=c/d);const[e,f]=pf(r,[2,3,5]),t=a*d-b*c;return{q:`${fr(e,f)}(${fr(a,b)} − ${fr(c,d)}) = ?`,a:low(e*t,f*b*d),s:1,h:HS,w:`Parentheses first: ${F(t,b*d)}. Then ${fr(e,f)} × ${F(t,b*d)} = ${F(e*t,f*b*d)}`}},
r=>{const[a,b]=pf(r,[2,3,4]),[c,d]=pf(r,[3,4,5]);return{q:`(${fr(a,b)})${up(2)} × ${fr(c,d)} = ?`,a:low(a*a*c,b*b*d),s:1,h:HS,w:`Exponent first: ${fr(a*a,b*b)}. Then ${fr(a*a,b*b)} × ${fr(c,d)} = ${F(a*a*c,b*b*d)}`}},
r=>{const[a,b]=pf(r,[3,4,5,6]),k=r(2,4),[c,d]=pf(r,[2,3,4]);return{q:`${fr(a,b)} − ${fr(c,d)} ÷ ${k} = ?`,a:low(a*d*k-b*c,b*d*k),s:1,h:HS,w:`Divide first: ${fr(c,d)} ÷ ${k} = ${F(c,d*k)}. Then ${fr(a,b)} − ${F(c,d*k)} = ${F(a*d*k-b*c,b*d*k)}`}},
r=>{const[a,b]=pf(r,[2,3,4]),[c,d]=pf(r,[3,4,5]),x=a*d+b*c,[e,f]=pf(r,[2,3,5]);return{q:`Work out (${fr(a,b)} + ${fr(c,d)}) ÷ ${fr(e,f)}.`,a:low(x*f,b*d*e),s:1,h:HM,w:`Parentheses first: ${F(x,b*d)}. Then ${F(x,b*d)} × ${fr(f,e)} = ${two(x*f,b*d*e)}`}});
A('4.8',
r=>{const a=r(3,9),x=r(2,9);return{q:`Solve ${fr('x',a)} = ${x}. What is ${X}?`,a:a*x,w:`Multiply both sides by ${a}: ${a*x}`}},
r=>{const[a,b]=pf(r,[3,4,5,7]),k=r(2,7);return{q:`Solve ${fr(a,b)}${X} = ${a*k}. What is ${X}?`,a:b*k,w:`Multiply both sides by the reciprocal: ${a*k} × ${fr(b,a)} = ${b*k}`}},
r=>{const[a,b]=pf(r,[3,4,5]),[c,d]=pf(r,[2,4,6,8]);return{q:`Solve ${X} − ${fr(a,b)} = ${fr(c,d)}. What is ${X}?`,a:low(a*d+b*c,b*d),s:1,h:HM,w:`Add ${fr(a,b)} to both sides: ${fr(c,d)} + ${fr(a,b)} = ${two(a*d+b*c,b*d)}`}},
r=>{const b=r.of([2,3,4,5]),k=r(2,8),c=r(1,9);return{q:`Solve ${fr('x',b)} + ${c} = ${k+c}. What is ${X}?`,a:b*k,w:`Subtract ${c}: ${fr('x',b)} = ${k}. Multiply by ${b}: ${b*k}`}},
r=>{const[a,b]=r.of([[2,3],[3,4],[2,5],[3,6],[4,6]]),l=lcm(a,b),k=r(1,4),t=l/a+l/b;return{q:`Solve ${fr('x',a)} + ${fr('x',b)} = ${t*k}. What is ${X}?`,a:l*k,w:`Multiply every term by ${l}: ${l/a}${X} + ${co(l/b,X)} = ${t*k*l}. So ${t}${X} = ${t*k*l} and ${X} = ${l*k}`}});
A('4.9',
r=>{const b=r(4,10),a=r(1,b-1);return{q:`A line from 0 to 1 is cut into ${b} equal parts. What fraction is at mark number ${a} after 0?`,a:`${a}/${b}`,h:H,w:`Each part is ${fr(1,b)}. ${a} part${a>1?'s':''} make ${fr(a,b)}${gcd(a,b)>1?`, which equals ${F(a,b)}`:''}.`}},
r=>{const z=r.some(4,2,10),m=Math.min(...z);return{q:'Which fraction is the greatest?',a:fr(1,m),o:z.map(b=>fr(1,b)),w:`Fewer equal parts means bigger parts. ${fr(1,m)} is the greatest.`}},
r=>{const[a,b]=pf(r,[2,3,4,5]),k=r(2,4);return{q:`${fr('□',b*k)} = ${fr(a,b)}. What number goes in the box?`,a:a*k,w:`${b} × ${k} = ${b*k}, so ${a} × ${k} = ${a*k}`}},
r=>{const[a,b]=pf(r,[2,3,4]),k=r(2,3);return{q:`A line from 0 to 1 is cut into ${b*k} equal parts. Which mark after 0 is at the same place as ${fr(a,b)}? Give its number.`,a:a*k,w:`${fr(a,b)} = ${fr(a*k,b*k)}`}},
r=>{const b=r.of([7,8,9,10,12]),a=r(2,4),c=r(1,b-a-1);return{q:`Three friends share a pizza. One eats ${fr(a,b)} and another eats ${fr(c,b)}. What fraction is left for the third?`,a:low(b-a-c,b),s:1,h:HS,w:`${fr(a,b)} + ${fr(c,b)} = ${fr(a+c,b)}. ${fr(b,b)} − ${fr(a+c,b)} = ${fr(b-a-c,b)}${gcd(b-a-c,b)>1?` = ${F(b-a-c,b)}`:''}`}});
A('4.10',
r=>{const w=r(2,12);let a,b;do[a,b]=pf(r,[3,4,5,8,10]);while(2*a===b);return{q:`Round ${mx(w,a,b)} to the nearest whole number.`,a:2*a>b?w+1:w,w:`${fr(a,b)} is ${2*a>b?'more':'less'} than a half, so round ${2*a>b?'up':'down'}.`}},
r=>{const[a,b]=r.of([[1,2],[1,3],[1,4],[2,3],[3,4]]),[c,d]=r.of([[1,2],[1,3],[2,3],[1,4],[3,4]]),k=r(1,4),t=b*d*k,m=t-t*a/b;return{q:`${nm(r)} has ${t} oranges and sells ${fr(a,b)} of them in the morning. In the afternoon ${fr(c,d)} of the rest are sold. How many oranges are left?`,a:m-m*c/d,w:`Morning: ${t*a/b} sold, ${m} left. Afternoon: ${fr(c,d)} of ${m} = ${m*c/d} sold. ${m} − ${m*c/d} = ${m-m*c/d}`}},
r=>{const[a,b]=r.of([[2,3],[3,4],[1,3],[1,4],[2,5]]),h=r(1,3);let m=60*h+b*r(1,3)*5;if(m%b)m=b*30;return{q:`How many minutes are in ${fr(a,b)} of ${m/60|0} hour${m>119?'s':''}${m%60?` ${m%60} minutes`:''}?`,a:m*a/b,w:`${m/60|0} hour${m>119?'s':''}${m%60?` ${m%60} minutes`:''} is ${m} minutes. ${m} ÷ ${b} × ${a} = ${m*a/b}`}},
r=>{const[a,b]=pf(r,[2,3,4,5]),[c,d]=pf(r,[3,4,5,9]);return{q:`Write as one fraction: the top is ${fr(a,b)} and the bottom is ${fr(c,d)}.`,a:low(a*d,b*c),s:1,h:HM,w:`${fr(a,b)} ÷ ${fr(c,d)} = ${fr(a,b)} × ${fr(d,c)} = ${two(a*d,b*c)}`}},
r=>{const[a,b,c,d]=r.of([[3,4,1,3],[2,3,1,4],[4,5,1,2],[3,4,1,2],[5,6,1,5],[2,3,1,2]]),k=r(2,8)*10,l=a*(d-c)*k/gcd(a*(d-c),b*d),t=b*d*k/gcd(a*(d-c),b*d);return{q:`A tank is ${fr(a,b)} full. After ${fr(c,d)} of the water in it is used, ${N(l)} liters are left. How many liters does the full tank hold?`,a:t,w:`${fr(d-c,d)} of the water is left, and ${fr(d-c,d)} × ${fr(a,b)} = ${F(a*(d-c),b*d)} of the tank. ${N(l)} ÷ ${F(a*(d-c),b*d)} = ${N(t)}`}});
// ---- 5 Decimals
const pn=['tenths','hundredths','thousandths','ten-thousandths'],rd=(v,p)=>D(Math.floor(D(v*10**p)+.5)/10**p),pt=(k,p)=>(k/10**p).toFixed(p);
A('5.1',
r=>{const p=r(1,3),k=r(2,p>1?99:9),w=r(1,30),z=k%10?k:k+1;return{q:`Write in digits: ${words(w)} and ${words(z)} ${pn[p-1]}.`,a:D(w+z/10**p),d:w+pt(z,p).slice(1),w:`${pn[p-1][0].toUpperCase()+pn[p-1].slice(1)} means ${p} place${p>1?'s':''} after the point.`}},
r=>{const d=r.some(4,1,9),i=r(0,2);return{q:`What is the ${d[i+1]} worth in ${d[0]}.${d.slice(1).join('')}?`,a:D(d[i+1]/10**(i+1)),w:`It is in the ${pn[i]} place: ${D(d[i+1]/10**(i+1))}`}},
r=>{const k=r.of([2,4,5,6,8,12,15,24,25,28,35,36,45,48,55,64,65,72,75,84,85,95]),p=k<10?1:2;return{q:`Write ${pt(k,p)} as a fraction in lowest terms.`,a:low(k,10**p),s:1,h:HS,w:`${fr(k,10**p)} = ${F(k,10**p)}`}},
r=>{const w=r(0,9),a=r(1,8),b=r(a+1,9),v=[`${w}.${b}`,`${w}.${b}0${a}`,`${w}.${a}${b}`,`${w}.0${b}${a}`],m=`${w}.${b}0${a}`;return{q:'Which number is the greatest?',a:m,o:v,w:`Compare one place at a time from the left. ${m} is a little more than ${w}.${b}.`}},
r=>{const p=r(1,2),k=r(2*10**(p+1),30*10**(p+1));return{q:`Round ${pt(k,p+1)} to the nearest ${['tenth','hundredth'][p-1]}.`,a:rd(k/10**(p+1),p),d:rd(k/10**(p+1),p).toFixed(p),w:`Look at the next digit: ${k%10}. ${k%10>4?'Round up.':'Round down.'}`}});
A('5.2',
r=>{const a=r(21,98),b=r(105,989);return{q:`${pt(a,1)} + ${pt(b,2)} = ?`,a:D(a/10+b/100),w:`Line up the points: ${pt(a*10,2)} + ${pt(b,2)} = ${pt(a*10+b,2)}`}},
r=>{const b=r(105,489),a=b+r(120,480);return{q:`${pt(a,2)} − ${pt(b,2)} = ?`,a:D((a-b)/100),w:`Line up the points and subtract. Check: ${pt(a-b,2)} + ${pt(b,2)} = ${pt(a,2)}`}},
r=>{const w=r(5,20),b=r(105,489);return{q:`${w} − ${pt(b,2)} = ?`,a:D(w-b/100),w:`Write ${w} as ${w}.00. ${w}.00 − ${pt(b,2)} = ${pt(w*100-b,2)}`}},
r=>{const a=r(11,89),b=r(11,89),z=r(0,1);return a===b?null:{q:z?`−${pt(a,1)} + ${pt(b,1)} = ?`:`−${pt(a,1)} − ${pt(b,1)} = ?`,a:D((z?b-a:-a-b)/10),w:z?`Different signs: subtract the sizes and keep the sign of the bigger one: ${N((b-a)/10)}`:`Both are negative: add the sizes: ${N((-a-b)/10)}`}},
r=>{const a=r(125,875),t=r(9,15);return{q:`□ + ${pt(a,2)} = ${t}. What number goes in the box?`,a:D(t-a/100),w:`${t}.00 − ${pt(a,2)} = ${pt(t*100-a,2)}`}});
A('5.3',
r=>{const a=r(102,989),b=r(3,9);return{q:`${pt(a,2)} × ${b} = ?`,a:D(a*b/100),w:`${a} × ${b} = ${N(a*b)}. Two places after the point: ${pt(a*b,2)}`}},
r=>{const p=r(1,3),a=r(12,985);return{q:`${pt(a,3)} × ${N(10**p)} = ?`,a:D(a*10**p/1000),w:`Move the point ${p} place${p>1?'s':''} to the right: ${N(a*10**p/1000)}`}},
r=>{const a=r(2,9),b=r(2,9);return{q:`0.0${a} × 0.${b} = ?`,a:D(a*b/1000),w:`${a} × ${b} = ${a*b}. Count 2 + 1 = 3 places: ${N(a*b/1000)}`}},
r=>{const a=r(112,589),b=r(12,48);return{q:`${pt(a,2)} × ${pt(b,1)} = ?`,a:D(a*b/1000),w:`${a} × ${b} = ${N(a*b)}. Count 2 + 1 = 3 places: ${N(a*b/1000)}`}},
r=>{const a=r(2,6)/10,b=r(2,9),z=r(0,1);return z?{q:`(−${b}.5)(${a}) = ?`,a:D(-(b+.5)*a),w:`${b}.5 × ${a} = ${N((b+.5)*a)}. Different signs: negative.`}:{q:`${a}${up(3)} = ?`,a:D(a**3),w:`${a} × ${a} = ${D(a*a)}. ${D(a*a)} × ${a} = ${D(a**3)}`}});
A('5.4',
r=>{const d=r(2,9),k=r(12,98);return{q:`${pt(d*k,1)} ÷ ${d} = ?`,a:k/10,w:`Divide as usual and keep the point in line: ${pt(k,1)}`}},
r=>{const d=r(2,9),k=r(3,25);return{q:`${pt(d*k,1)} ÷ 0.${d} = ?`,a:k,w:`Multiply both by 10: ${d*k} ÷ ${d} = ${k}`}},
r=>{const d=r(12,45),k=r(3,12);return{q:`${N(d*k/100)} ÷ ${pt(d,2)} = ?`,a:k,w:`Multiply both by 100: ${d*k} ÷ ${d} = ${k}`}},
r=>{const p=r(1,3),a=r(12,985);return{q:`${pt(a,1)} ÷ ${N(10**p)} = ?`,a:D(a/10/10**p),w:`Move the point ${p} place${p>1?'s':''} to the left: ${N(a/10/10**p)}`}},
r=>{const d=r.of([3,6,7,9]),a=r(10,60),x=rd(a/d,2);return a%d?{q:`${a} ÷ ${d} = ? Round to the nearest hundredth.`,a:x,d:x.toFixed(2),w:`${a} ÷ ${d} = ${(Math.floor(a/d*1000+1e-9)/1000).toFixed(3)}…, which rounds to ${x.toFixed(2)}`}:null});
A('5.5',
r=>{const[a,b]=pf(r,[2,4,5,10,20,25]);return{q:`Write ${fr(a,b)} as a decimal.`,a:D(a/b),h:'Write your answer as a decimal, such as 0.35.',w:`${a} ÷ ${b} = ${D(a/b)}`}},
r=>{const[a,b]=pf(r,[8,16]);return{q:`Write ${fr(a,b)} as a decimal.`,a:D(a/b),h:'Write your answer as a decimal, such as 0.35.',w:`${a} ÷ ${b} = ${D(a/b)}`}},
r=>{const k=r.of([4,5,6,8,12,15,16,24,28,32,35,36,44,45,48,55,64,65,68,75,84,85,96]);return{q:`Write ${pt(k,2)} as a fraction in lowest terms.`,a:low(k,100),s:1,h:HS,w:`${fr(k,100)} = ${F(k,100)}`}},
r=>{const z=r(0,1);if(z){const a=r(1,8);return{q:`Write 0.${a}${a}${a}… as a fraction in lowest terms.`,a:low(a,9),s:1,h:HS,w:`One digit repeats, so put it over 9: ${fr(a,9)}${gcd(a,9)>1?` = ${F(a,9)}`:''}`}}const k=r(12,87);return k%11?{q:`Write 0.${k}${k}${k}… as a fraction in lowest terms.`,a:low(k,99),s:1,h:HS,w:`Two digits repeat, so put them over 99: ${fr(k,99)}${gcd(k,99)>1?` = ${F(k,99)}`:''}`}:null},
r=>{const c=r.mix([[1,2,'0.5'],[3,4,'0.75'],[2,3,'0.666…'],[5,8,'0.625'],[4,5,'0.8'],[7,10,'0.7'],[3,5,'0.6']]).slice(0,3),x=r.of([.55,.65,.68,.72,.78]),v=[...c.map(k=>[k[0]/k[1],fr(k[0],k[1])]),[x,String(x)]],m=v.reduce((p,q)=>q[0]>p[0]?q:p);return{q:'Which number is the greatest?',a:m[1],o:v.map(k=>k[1]),w:`Write them all as decimals: ${c.map(k=>`${fr(k[0],k[1])} = ${k[2]}`).join(', ')}, ${x}`}});
A('5.6',
r=>{const x=r(15,89),a=r(12,75),z=r(0,1);return{q:`Solve ${X} ${z?'+':'−'} ${pt(a,1)} = ${N((z?x+a:x-a)/10)}. What is ${X}?`,a:x/10,w:`${z?'Subtract':'Add'} ${pt(a,1)} ${z?'from':'to'} both sides: ${X} = ${N(x/10)}`}},
r=>{const a=r(3,9),x=r(11,49);return{q:`Solve ${a}${X} = ${N(a*x/10)}. What is ${X}?`,a:x/10,w:`Divide both sides by ${a}: ${N(a*x/10)} ÷ ${a} = ${N(x/10)}`}},
r=>{const a=r(2,9),x=r(3,15);return{q:`Solve ${fr('x','0.'+a)} = ${x}. What is ${X}?`,a:D(a*x/10),w:`Multiply both sides by 0.${a}: ${N(a*x/10)}`}},
r=>{const a=r.of([15,25,12,18,35]),x=r(3,12),b=r(11,65);return{q:`Solve ${a/10}${X} − ${pt(b,1)} = ${N((a*x-b)/10)}. What is ${X}?`,a:x,w:`Add ${pt(b,1)}: ${a/10}${X} = ${N(a*x/10)}. Divide by ${a/10}: ${x}`}},
r=>{const c=r(1,4),a=c+r(2,5),x=r(2,12),b=r(2,19);return{q:`Solve 0.${a}${X} + ${N(b/10)} = 0.${c}${X} + ${N(((a-c)*x+b)/10)}. What is ${X}?`,a:x,w:`Multiply every term by 10: ${a}${X} + ${b} = ${co(c,X)} + ${(a-c)*x+b}. Then ${a-c}${X} = ${(a-c)*x}, so ${X} = ${x}`}});
A('5.7',
r=>{const a=r(4,15),z=r(0,1);return{q:`${z?'−':''}${rt(a*a)} = ?`,a:z?-a:a,w:`${a} × ${a} = ${a*a}${z?`. Keep the minus sign in front: −${a}`:''}`}},
r=>{const[a,b]=pf(r,[3,4,5,6,7,8,9,10]);return{q:`${rt(a*a+'/'+b*b)} = ?`,a:`${a}/${b}`,h:H,w:`${rt(a*a)} = ${a} and ${rt(b*b)} = ${b}`}},
r=>{const a=r(2,12);return{q:`${rt(pt(a*a,2))} = ?`,a:a/10,w:`${a/10} × ${a/10} = ${pt(a*a,2)}`}},
r=>{const a=r(4,14),k=r(a*a+1,(a+1)**2-1);return{q:`${rt(k)} is between two whole numbers in a row. What is the smaller one?`,a,w:`${a}${up(2)} = ${a*a} and ${a+1}${up(2)} = ${(a+1)**2}. ${k} is between them.`}},
r=>{const a=r(2,9),b=r(2,9),k=r(2,4),z=r(0,1);return z?{q:`${rt(a*a)} + ${k}${rt(b*b)} = ?`,a:a+k*b,w:`${a} + ${k} × ${b} = ${a+k*b}`}:{q:`${rt(a*a+' × '+b*b)} = ?`,a:a*b,w:`${rt(a*a)} × ${rt(b*b)} = ${a} × ${b} = ${a*b}`}});
const TR=[[3,4,5],[5,12,13],[8,15,17],[7,24,25],[20,21,29],[9,40,41]];
A('5.8',
r=>{const t=r.of(TR.slice(0,3)),k=r(1,4);return{q:`Find ${X}, the longest side.${PRACTICE.u.rtri(t[0]*k,t[1]*k,'x')}`,a:t[2]*k,w:`${t[0]*k}${up(2)} + ${t[1]*k}${up(2)} = ${(t[0]*k)**2} + ${(t[1]*k)**2} = ${(t[2]*k)**2}. ${rt((t[2]*k)**2)} = ${t[2]*k}`}},
r=>{const t=r.of(TR.slice(0,5)),k=r(1,3);return{q:`Find the short side ${X}.${PRACTICE.u.rtri('x',t[1]*k,t[2]*k)}`,a:t[0]*k,w:`${t[2]*k}${up(2)} − ${t[1]*k}${up(2)} = ${(t[2]*k)**2} − ${(t[1]*k)**2} = ${(t[0]*k)**2}. ${rt((t[0]*k)**2)} = ${t[0]*k}`}},
r=>{const t=r.of(TR.slice(0,4)),z=r(0,1),c=t[2]+(z?0:r.of([1,-1])),k=r(1,2);return{q:`Do sides of ${t[0]*k}, ${t[1]*k} and ${c*k} make a right triangle?`,...yn(!!z),w:`${(t[0]*k)**2} + ${(t[1]*k)**2} = ${(t[2]*k)**2}. The longest side squared is ${(c*k)**2}. They are ${z?'equal':'not equal'}.`}},
r=>{const t=r.of(TR.slice(0,3)),k=r(1,3);return{q:`A ladder is ${t[2]*k} feet long. Its foot is ${t[0]*k} feet from a wall. How many feet up the wall does it reach?`,a:t[1]*k,w:`${t[2]*k}${up(2)} − ${t[0]*k}${up(2)} = ${(t[1]*k)**2}, and ${rt((t[1]*k)**2)} = ${t[1]*k}`}},
r=>{const a=r(2,9),b=r(2,9),c=Math.sqrt(a*a+b*b),v=rd(c,1);return Number.isInteger(c)?null:{q:`A right triangle has short sides of ${a} cm and ${b} cm. How many cm long is the longest side? Round to the nearest tenth. You may use a calculator.`,a:v,d:v.toFixed(1),w:`${rt(a*a+b*b)} = ${c.toFixed(3)}…, which rounds to ${v.toFixed(1)}`}});
const sig=(v,s)=>{const p=s-1-Math.floor(Math.log10(v)+1e-12);return p>=0?rd(v,p):Math.floor(v*10**p+.5)*10**-p};
A('5.9',
r=>{const p=r(1,3),k=r(2*10**4,99*10**3);return{q:`Round ${pt(k,4)} to ${p} decimal place${p>1?'s':''}.`,a:rd(k/1e4,p),d:rd(k/1e4,p).toFixed(p),w:`Look at digit ${p+1} after the point: ${Math.floor(k/10**(3-p))%10}.`}},
r=>{const a=r(1,9),b=r(1,9),c=r(1,9);const z=r.of([[`0.00${a}${b}`,2,'Zeros at the start do not count.'],[`${a}.0${b}`,3,'A zero between two digits counts.'],[`${a}.${b}${c}0`,4,'A zero at the end after the point counts.'],[`0.${a}0${b}`,3,'The zero at the start does not count. The zero in the middle does.'],[`${a}0${b}${c}`,4,'A zero between two digits counts.']]);return{q:`How many significant figures does ${z[0]} have?`,a:z[1],w:z[2]}},
r=>{const s=r(1,3),k=r(1200,98900);return{q:`Round ${N(k)} to ${s} significant figure${s>1?'s':''}.`,a:sig(k,s),w:`Keep the first ${s>1?s+' digits':'digit'}, round, and fill the other places with 0: ${N(sig(k,s))}`}},
r=>{const s=r(1,2),k=r(112,9870);return{q:`Round ${pt(k,6)} to ${s} significant figure${s>1?'s':''}.`,a:sig(k/1e6,s),w:`Start at the first digit that is not 0: ${N(sig(k/1e6,s))}`}},
r=>{const a=r(2,9),b=r(2,9),A1=a*100+r.of([-13,11,24]),B1=b*10+r.of([-2,-1,1,3]);return{q:`Round each number to 1 significant figure to estimate ${A1} × ${B1}.`,a:sig(A1,1)*sig(B1,1),w:`${sig(A1,1)} × ${sig(B1,1)} = ${N(sig(A1,1)*sig(B1,1))}`}});
A('5.10',
r=>{const k=r.of([125,375,45,64,16,72,35,85,625,875]),p=k>99?3:2;return{q:`Write ${pt(k,p)} as a fraction in lowest terms.`,a:low(k,10**p),s:1,h:HS,w:`${fr(k,10**p)} = ${F(k,10**p)}. So it is rational.`}},
r=>{const w=r(1,3),a=r(1,8);return{q:`Write ${w}.${a}${a}${a}… as a fraction in lowest terms.`,a:low(9*w+a,9),s:1,h:HM,w:`0.${a}${a}${a}… = ${fr(a,9)}. ${w} + ${fr(a,9)} = ${two(9*w+a,9)}`}},
r=>{const a=r(2,12),b=r.of([2,3,5,6,7,10,11,13,14,15]),z=r.of([[rt(a*a),1,`${rt(a*a)} = ${a}, a whole number.`],[rt(b),0,`${b} is not a perfect square, so its square root never ends or repeats.`],[`0.${b}${b}${b}…`,1,'A decimal that repeats can be written as a fraction.'],[`${a}π`,0,'π is irrational, so this number is too.'],[pt(a*7,2),1,'A decimal that ends can be written as a fraction.']]);return{q:`Is ${z[0]} rational or irrational?`,a:z[1]?'Rational':'Irrational',o:['Rational','Irrational'],w:z[2]}},
r=>{const ir=r.of([2,3,5,6,7,8,10,11,12,13]),o=[rt(r(2,12)**2),fr(r(1,6),7),`0.${r(12,89)}`];return{q:'Which number is irrational?',a:rt(ir),o,w:`${ir} is not a perfect square. The others are fractions, decimals that end, or whole numbers.`}},
r=>{const a=r(3,12),k=r(a*a+1,(a+1)**2-1);return{q:`${rt(k)} is between two whole numbers in a row. What is the larger one?`,a:a+1,w:`${a}${up(2)} = ${a*a} and ${a+1}${up(2)} = ${(a+1)**2}. ${k} is between them.`}});
// ---- 6 Ratios, rates, unit conversions and proportions
const rat=(a,b)=>`${a/gcd(a,b)}:${b/gcd(a,b)}`,HR='Write it like 2:5.';
A('6.1',
r=>{const[a,b]=pf(r,[3,4,5,7,8]),k=r(2,9),z=r(0,1);return{q:`Simplify ${z?a*k:b*k}:${z?b*k:a*k}.`,a:z?`${a}:${b}`:`${b}:${a}`,t:1,h:HR,w:`Divide both numbers by ${k}.`}},
r=>{const h=r(2,6),v=5*r(8,18);return{q:`A car goes ${h*v} km in ${h} hours. How many km does it go in one hour?`,a:v,w:`${h*v} ÷ ${h} = ${v}`}},
r=>{const k=r(3,8),c=r.of([25,50,75,120,150,225,250]);return{q:`${k} kg of rice costs ${$(k*c/100)}. How many dollars is one kg?`,a:c/100,d:$(c/100),w:`${$(k*c/100)} ÷ ${k} = ${$(c/100)}`}},
r=>{const[a,b]=pf(r,[3,4,5,7]),k=r(4,15);return{q:`${nm(r)} and a friend share $${(a+b)*k} in the ratio ${a}:${b}. How many dollars is the larger share?`,a:b*k,w:`${a} + ${b} = ${a+b} parts. ${(a+b)*k} ÷ ${a+b} = ${k}. The larger share is ${b} × ${k} = ${b*k}`}},
r=>{const[a,b]=pf(r,[3,5,7,8]),k=r(3,9);return{q:`Two numbers are in the ratio ${b}:${a}. Their difference is ${(b-a)*k}. What is the larger number?`,a:b*k,w:`${b} − ${a} = ${b-a} part${b-a>1?'s make':' makes'} ${(b-a)*k}, so one part is ${k}. ${b} × ${k} = ${b*k}`}});
A('6.2',
r=>{const[a,b]=pf(r,[3,4,5,7]),k=r(2,5),m=r(6,8),z=r(0,1);return{q:`Is ${fr(a*k,b*k)} = ${fr(a*m+(z?0:1),b*m)} true?`,...yn(!!z),w:`Cross multiply: ${a*k} × ${b*m} = ${a*k*b*m} and ${b*k} × ${a*m+(z?0:1)} = ${b*k*(a*m+(z?0:1))}`}},
r=>{const[a,b]=pf(r,[3,5,7,8,9]),k=r(2,9);return{q:`Solve ${fr(a,b)} = ${fr('x',b*k)}. What is ${X}?`,a:a*k,w:`${b} × ${k} = ${b*k}, so ${X} = ${a} × ${k} = ${a*k}`}},
r=>{const b=r.of([4,5,8,10]),a=r(3,9),c=r(3,15),v=a*c/b;return Number.isInteger(v*10)?{q:`Solve ${fr('x',c)} = ${fr(a,b)}. What is ${X}?`,a:v,w:`Cross multiply: ${b}${X} = ${c} × ${a} = ${a*c}. ${X} = ${a*c} ÷ ${b} = ${v}`}:null},
r=>{const c=r(2,5),k=r(6,12),m=r(2,6)+c;return{q:`${c} cups of flour make ${c*k} cookies. How many cups make ${m*k} cookies?`,a:m,w:`One cup makes ${k} cookies. ${m*k} ÷ ${k} = ${m}`}},
r=>{const a=r.of([2,4,5]),b=r(1,3)*a/2+a,h=r(3,9);const s=h*b/a;return Number.isInteger(s*2)&&b!==a?{q:`A stick ${a} feet tall makes a shadow ${b} feet long. At the same time a tree makes a shadow ${N(s*2)} feet long. How many feet tall is the tree?`,a:2*h,w:`${fr(a,b)} = ${fr('x',s*2)}. ${N(b)}${X} = ${N(a*s*2)}, so ${X} = ${2*h}`}:null});
const conv=(r,L)=>{const[a,b,f]=r.of(L),k=r(2,9),z=r(0,1);return z?{q:`How many ${b} are in ${k} ${a}?`,a:k*f,w:`${k} × ${N(f)} = ${N(k*f)}`}:{q:`How many ${a} are in ${N(k*f)} ${b}?`,a:k,w:`${N(k*f)} ÷ ${N(f)} = ${k}`}};
A('6.3',
r=>conv(r,[['feet','inches',12],['yards','feet',3]]),
r=>conv(r,[['pounds','ounces',16],['tons','pounds',2000],['gallons','quarts',4],['quarts','pints',2],['pints','cups',2]]),
r=>{const k=r(2,6),z=r.of([['quarts','cups',4,'1 quart = 2 pints, and 1 pint = 2 cups'],['yards','inches',36,'1 yard = 3 feet, and 1 foot = 12 inches'],['gallons','cups',16,'1 gallon = 4 quarts, and 1 quart = 4 cups'],['days','hours',24,'1 day = 24 hours']]);return{q:`How many ${z[1]} are in ${k} ${z[0]}?`,a:k*z[2],w:`${z[3]}.${z[2]===24?'':` So 1 ${z[0].slice(0,-1)} = ${z[2]} ${z[1]}.`} ${k} × ${z[2]} = ${k*z[2]}`}},
r=>{const h=r(1,3),m=r(5,55),s=r(5,55);return{q:`Change ${N(h*3600+m*60)} seconds to minutes.`,a:h*60+m,w:`${N(h*3600+m*60)} ÷ 60 = ${h*60+m}`}},
r=>{const v=15*r(1,6);return{q:`A car goes ${v} miles per hour. How many feet per second is that? Use 1 mile = 5,280 feet.`,a:v*22/15,w:`${v} × 5,280 = ${N(v*5280)} feet in one hour. ${N(v*5280)} ÷ 3,600 = ${v*22/15}`}});
const met=(r,L)=>{const[a,b,f]=r.of(L),k=r.of([r(2,95)/10,r(2,40)]),z=r(0,1);return z?{q:`How many ${b} are in ${N(k)} ${a}?`,a:D(k*f),w:`Multiply by ${N(f)}: ${N(k*f)}`}:{q:`How many ${a} are in ${N(k*f)} ${b}?`,a:D(k),w:`Divide by ${N(f)}: ${N(k)}`}};
A('6.4',
r=>met(r,[['meters','centimeters',100],['kilometers','meters',1000],['centimeters','millimeters',10]]),
r=>met(r,[['kilograms','grams',1000],['grams','milligrams',1000]]),
r=>met(r,[['liters','milliliters',1000]]),
r=>{const a=r(1,4),b=r(12,95),c=5*r(5,19);return{q:`A board is ${a}.${b} meters long. You cut off ${c} centimeters. How many centimeters are left?`,a:a*100+b-c,w:`${a}.${b} m = ${a*100+b} cm. ${a*100+b} − ${c} = ${a*100+b-c}`}},
r=>{const v=5*r(2,8);return{q:`Change ${v*18/5} km per hour to meters per second.`,a:v,w:`${v*18/5} km = ${N(v*3600)} m, and 1 hour = 3,600 seconds. ${N(v*3600)} ÷ 3,600 = ${v}`}});
A('6.5',
r=>{const k=r(2,20),z=r(0,1);return z?{q:`Change ${k} inches to centimeters. Use 1 inch = 2.54 cm.`,a:D(k*2.54),w:`${k} × 2.54 = ${D(k*2.54)}`}:{q:`Change ${D(k*2.54)} centimeters to inches. Use 1 inch = 2.54 cm.`,a:k,w:`${D(k*2.54)} ÷ 2.54 = ${k}`}},
r=>{const k=5*r(1,16);return{q:`Change ${k} kg to pounds. Use 1 kg = 2.2 pounds.`,a:D(k*2.2),w:`${k} × 2.2 = ${D(k*2.2)}`}},
r=>{const k=r(2,15);return{q:`Change ${k} gallons to liters. Use 1 gallon = 3.8 liters.`,a:D(k*3.8),w:`${k} × 3.8 = ${D(k*3.8)}`}},
r=>{const k=5*r(5,14);return{q:`Change ${k} miles per hour to km per hour. Use 1 mile = 1.6 km.`,a:D(k*1.6),w:`${k} × 1.6 = ${D(k*1.6)}`}},
r=>{const m=r(3,30),k=Math.round(m*1.6)+r.of([-2,2]),a=k>m*1.6;return{q:`Which is longer: ${m} miles or ${k} km? Use 1 mile = 1.6 km.`,a:a?`${k} km`:`${m} miles`,o:[`${m} miles`,`${k} km`],w:`${m} miles = ${m} × 1.6 = ${D(m*1.6)} km`}});
A('6.6',
r=>{const[a,b]=pf(r,[3,4,5,7]),k=r(5,15);return{q:`Share ${(a+b)*k} in the ratio ${a}:${b}. What is the smaller share?`,a:a*k,w:`${a+b} parts. One part is ${(a+b)*k} ÷ ${a+b} = ${k}. ${a} × ${k} = ${a*k}`}},
r=>{const a=r(1,3),b=r(a+1,5),c=r(b+1,7),k=r(4,12);return{q:`Share ${(a+b+c)*k} in the ratio ${a}:${b}:${c}. What is the largest share?`,a:c*k,w:`${a+b+c} parts. One part is ${k}. ${c} × ${k} = ${c*k}`}},
r=>{const[a,b]=pf(r,[4,5,7,8]),k=r(3,12);return{q:`${nm(r)} and a friend share some money in the ratio ${a}:${b}. The smaller share is $${a*k}. How many dollars is the larger share?`,a:b*k,w:`One part is ${a*k} ÷ ${a} = ${k}. ${b} × ${k} = ${b*k}`}},
r=>{const a=r(3,7),b=a+r(1,3),k=r(4,15),z=r(0,1);return gcd(a,b)>1?null:{q:`${z?'Increase':'Decrease'} ${(z?a:b)*k} in the ratio ${z?`${a}:${b}`:`${b}:${a}`}.`,a:(z?b:a)*k,w:`${(z?a:b)*k} ÷ ${z?a:b} = ${k}. ${k} × ${z?b:a} = ${(z?b:a)*k}`}},
r=>{const[a,b,c,d]=r.of([[2,3,3,4],[1,2,2,3],[3,4,4,5],[1,3,1,2],[3,5,2,3],[1,2,3,5]]),m=(b*c-a*d),t=(d-c),g=gcd(m,t),k=r(1,4)*t/g,ad=k*m/t;return{q:`Two numbers are in the ratio ${a}:${b}. Add ${ad} to each and the ratio is ${c}:${d}. What is the smaller number at the start?`,a:a*k,w:`Call them ${co(a,X)} and ${co(b,X)}. ${d}(${co(a,X)} + ${ad}) = ${c===1?'':c}(${co(b,X)} + ${ad}) gives ${X} = ${k}. The smaller number is ${a*k}.`}});
A('6.7',
r=>{const a=r(3,8),c=r.of([25,40,50,75,120,150]),b=r(9,15);return{q:`${a} oranges cost ${$(a*c/100)}. How many dollars do ${b} oranges cost?`,a:D(b*c/100),d:$(b*c/100),w:`One orange: ${$(a*c/100)} ÷ ${a} = ${$(c/100)}. ${b} × ${$(c/100)} = ${$(b*c/100)}`}},
r=>{const m=r(2,5),k=r(12,20),n=r(6,12);return{q:`A printer prints ${m*k} pages in ${m} minutes. How many pages does it print in ${n} minutes?`,a:n*k,w:`${m*k} ÷ ${m} = ${k} pages a minute. ${n} × ${k} = ${n*k}`}},
r=>{const[w,d,v]=r.of([[8,6,12],[4,9,6],[6,10,12],[5,12,10],[3,8,6],[10,6,15],[9,8,12],[4,15,10]]);return{q:`${w} workers dig a ditch in ${d} days. How many days do ${v} workers take at the same speed?`,a:w*d/v,w:`The whole job is ${w} × ${d} = ${w*d} days of work. ${w*d} ÷ ${v} = ${w*d/v}`}},
r=>{const z=r.of([['the number of tickets and the total cost',1],['the speed of a car and the time for one trip',0],['the number of workers and the time to finish a job',0],['the hours you work and your pay',1],['the number of taps filling a pool and the time to fill it',0],['the length of a wire and its weight',1]]);return{q:`Is this direct or inverse proportion: ${z[0]}?`,a:z[1]?'Direct':'Inverse',o:['Direct','Inverse'],w:z[1]?'When one doubles, the other doubles.':'When one doubles, the other is cut in half.'}},
r=>{const a=r(2,5),b=a+r(2,4),p=r(12,30)*10,q=p+r.of([-20,-10,10,20]),s=`${a} kg for ${$(a*p/100)}`,t=`${b} kg for ${$(b*q/100)}`;return{q:'Which is the better buy?',a:p<q?s:t,o:[s,t],w:`One kg costs ${$(p/100)} in the first and ${$(q/100)} in the second.`}});
A('6.8',
r=>{const h=r(2,6),v=5*r(8,18);return{q:`A bus goes ${h*v} km in ${h} hours. What is its speed in km per hour?`,a:v,w:`Speed = distance ÷ time = ${h*v} ÷ ${h} = ${v}`}},
r=>{const h=r(2,7),v=5*r(8,18);return{q:`How many hours does it take to go ${h*v} km at ${v} km per hour?`,a:h,w:`Time = distance ÷ speed = ${h*v} ÷ ${v} = ${h}`}},
r=>{const v=r.of([48,60,72,84,96,108,120]),m=r.of([10,15,20,30,40,45,50]);return{q:`A car goes ${v} km per hour. How many km does it go in ${m} minutes?`,a:v*m/60,w:`${m} minutes is ${F(m,60)} of an hour. ${v} × ${F(m,60)} = ${v*m/60}`}},
r=>{const a=r(1,3),b=r(1,3),v=10*r(4,8),w=v+10*r(1,3),t=a*v+b*w;return Number.isInteger(t/(a+b)*10)?{q:`A car goes ${a*v} km in ${a} hour${a>1?'s':''} and then ${b*w} km in ${b} hour${b>1?'s':''}. What is its average speed in km per hour?`,a:t/(a+b),w:`Total distance ${t} km, total time ${a+b} hours. ${t} ÷ ${a+b} = ${t/(a+b)}`}:null},
r=>{const v=5*r(3,7),s=r(6,12),b=r(0,1)?0:v*r(2,5),l=v*s;return{q:b?`A train ${l} m long goes over a bridge ${b} m long at ${v} m per second. How many seconds does it take to clear the bridge?`:`A train ${l} m long passes a pole in ${s} seconds. What is its speed in m per second?`,a:b?s+b/v:v,w:b?`It must go ${l} + ${b} = ${l+b} m. ${l+b} ÷ ${v} = ${s+b/v}`:`${l} ÷ ${s} = ${v}`}});
A('6.9',
r=>{const s=r.of([10000,25000,50000,100000,200000]),k=r(2,12);return{q:`The scale of a map is 1:${N(s)}. A path is ${k} cm on the map. How many km is it?`,a:D(k*s/1e5),w:`${k} × ${N(s)} = ${N(k*s)} cm. Divide by 100,000: ${N(k*s/1e5)} km`}},
r=>{const s=r.of([20000,25000,50000,100000]),k=r(2,9)*2,c=k;return{q:`The scale of a map is 1:${N(s)}. How many cm long is a road of ${D(c*s/1e5)} km on the map?`,a:c,w:`${D(c*s/1e5)} km = ${N(c*s)} cm. ${N(c*s)} ÷ ${N(s)} = ${c}`}},
r=>{const c=r(3,12),s=r.of([25000,50000,100000,200000,500000]);return{q:`A river is ${D(c*s/1e5)} km long. On a map it is ${c} cm. The scale is 1:n. What is n?`,a:s,w:`${D(c*s/1e5)} km = ${N(c*s)} cm. ${N(c*s)} ÷ ${c} = ${N(s)}`}},
r=>{const m=r(2,5),w=r(3,8),l=r(4,9);return{q:`On a plan, 1 cm stands for ${m} m. A room is ${l} cm by ${w} cm on the plan. How many square meters is the real room?`,a:m*m*l*w,w:`${l*m} m by ${w*m} m. ${l*m} × ${w*m} = ${m*m*l*w}`}},
r=>{const k=10*r(3,30),v=r.of([1200,1500,1600]),z=r(0,1);return z?{q:`Change $${k} to naira. Use 1 dollar = ${N(v)} naira.`,a:k*v,w:`${k} × ${N(v)} = ${N(k*v)}`}:{q:`Change ${N(k*v)} naira to dollars. Use 1 dollar = ${N(v)} naira.`,a:k,w:`${N(k*v)} ÷ ${N(v)} = ${k}`}});
A('6.10',
r=>{const k=r(2,9),a=r(2,6),b=r(7,12);return{q:`${Y} varies directly as ${X}. ${Y} = ${k*a} when ${X} = ${a}. What is ${Y} when ${X} = ${b}?`,a:k*b,w:`${Y} = k${X}, so k = ${k*a} ÷ ${a} = ${k}. ${k} × ${b} = ${k*b}`}},
r=>{const k=r(2,5),a=r(2,3),b=r(4,7);return{q:`${Y} varies directly as the square of ${X}. ${Y} = ${k*a*a} when ${X} = ${a}. What is ${Y} when ${X} = ${b}?`,a:k*b*b,w:`${Y} = k${X}${up(2)}, so k = ${k*a*a} ÷ ${a*a} = ${k}. ${k} × ${b*b} = ${k*b*b}`}},
r=>{const[a,b,c]=r.of([[4,9,12],[6,8,16],[3,20,12],[5,12,10],[8,6,4],[9,4,12],[10,6,15]]);return{q:`${Y} varies inversely as ${X}. ${Y} = ${b} when ${X} = ${a}. What is ${Y} when ${X} = ${c}?`,a:a*b/c,w:`${X}${Y} = ${a} × ${b} = ${a*b}. ${a*b} ÷ ${c} = ${a*b/c}`}},
r=>{const k=r(2,9),z=r(0,1),p=[1,2,3].map(x=>z?[x,k*x]:[x,D(k*12/x)]);return{q:`Do these pairs show direct or inverse variation? ${p.map(([x,y])=>`(${x}, ${y})`).join(', ')}`,a:z?'Direct':'Inverse',o:['Direct','Inverse'],w:z?`${Y} ÷ ${X} is always ${k}.`:`${X} × ${Y} is always ${12*k}.`}},
r=>{const k=r.of([1.5,2,2.5,3,4.5]),a=2*r(1,4),b=2*r(5,9);return{q:`A spring stretches ${k*a} cm under a ${a} kg weight. The stretch varies directly as the weight. How many cm does it stretch under ${b} kg?`,a:k*b,w:`${k*a} ÷ ${a} = ${k} cm for each kg. ${k} × ${b} = ${k*b}`}});
A('6.11',
r=>{const k=r(2,5),a=r(2,4),b=r(2,6),c=r(3,7),d=r(2,8),Z=v_('z');return{q:`${Y} varies jointly as ${X} and ${Z}. ${Y} = ${k*a*b} when ${X} = ${a} and ${Z} = ${b}. What is ${Y} when ${X} = ${c} and ${Z} = ${d}?`,a:k*c*d,w:`${Y} = k${X}${Z}. k = ${k*a*b} ÷ ${a*b} = ${k}. ${k} × ${c} × ${d} = ${k*c*d}`}},
r=>{const k=r(2,6),R=r(2,5),q=R*r(1,3),S=r(2,6),p=S*r(2,4),[a,b,c]=['P','Q','R'].map(v_);return{q:`${a} varies directly as ${b} and inversely as ${c}. ${a} = ${k*q/R} when ${b} = ${q} and ${c} = ${R}. What is ${a} when ${b} = ${p} and ${c} = ${S}?`,a:k*p/S,w:`${a} = k${b} ÷ ${c}. k = ${k*q/R} × ${R} ÷ ${q} = ${k}. ${k} × ${p} ÷ ${S} = ${k*p/S}`}},
r=>{const a=r(2,9),b=r(2,6),x=r(1,3),y=r(4,7);return{q:`${Y} = ${v_('a')} + ${v_('b')}${X}. ${Y} = ${a+b*x} when ${X} = ${x}, and ${Y} = ${a+b*y} when ${X} = ${y}. What is ${v_('b')}?`,a:b,w:`${Y} goes up ${b*(y-x)} when ${X} goes up ${y-x}. ${b*(y-x)} ÷ ${y-x} = ${b}`}},
r=>{const f=5*r(2,8),c=r(2,6),a=10*r(1,3),b=a+10*r(1,3),m=b+10*r(1,3);return{q:`A job costs a fixed amount plus an amount for each hour. ${a} hours cost $${f+c*a}. ${b} hours cost $${f+c*b}. How many dollars do ${m} hours cost?`,a:f+c*m,w:`${b-a} more hours cost $${c*(b-a)}, so one hour is $${c}. The fixed amount is ${f+c*a} − ${c*a} = ${f}. ${f} + ${c} × ${m} = ${f+c*m}`}},
r=>{const w=r(2,5),d=r(2,5),p=10*r(2,6),W=r(3,8),E=r(3,7);return{q:`Pay varies jointly as the number of workers and the number of days. ${w} workers get $${w*d*p} for ${d} days. How many dollars do ${W} workers get for ${E} days?`,a:W*E*p,w:`One worker gets ${w*d*p} ÷ ${w*d} = $${p} a day. ${W} × ${E} × ${p} = ${N(W*E*p)}`}});
// ---- 7 Percent
A('7.1',
r=>{const k=r.of([r(3,99),r(101,250),r(1,9)*10+.5]);return{q:`Write ${k}% as a decimal.`,a:D(k/100),h:'Write a decimal, such as 0.35.',w:`Divide by 100: move the point 2 places to the left: ${D(k/100)}`}},
r=>{const k=r.of([r(3,99),r(12,99)*10+5]);const v=k>99?k/1000:k/100;return{q:`${v} is what percent?`,a:D(v*100),d:D(v*100)+'%',w:`Multiply by 100: ${D(v*100)}%`}},
r=>{const[a,b]=pf(r,[2,4,5,8,10,20,25]);return{q:`${fr(a,b)} is what percent?`,a:D(a/b*100),d:D(a/b*100)+'%',w:`${a} ÷ ${b} = ${D(a/b)}. Multiply by 100: ${D(a/b*100)}%`}},
r=>{const k=r.of([4,5,8,12,15,16,18,24,25,28,32,35,36,45,48,55,64,65,72,75,84,85]);return{q:`Write ${k}% as a fraction in lowest terms.`,a:low(k,100),s:1,h:HS,w:`${fr(k,100)} = ${F(k,100)}`}},
r=>{const[a,b]=r.of([[3,4],[2,5],[3,5],[1,4],[5,8],[7,10]]),v=a/b*100,p=v+r.of([-3,2,4]),q=D((v+r.of([-6,-5,6,7]))/100),L=[[v,fr(a,b)],[p,p+'%'],[q*100,String(q)]],m=L.reduce((x,y)=>y[0]>x[0]?y:x);return{q:'Which is the greatest?',a:m[1],o:L.map(x=>x[1]),w:`As percents: ${L.map(x=>D(x[0])+'%').join(', ')}`}});
A('7.2',
r=>{const p=r.of([10,20,25,30,40,50,60,75]),k=r(2,15)*20;return{q:`What is ${p}% of ${k}?`,a:p*k/100,w:`${D(p/100)} × ${k} = ${p*k/100}`}},
r=>{const p=r.of([4,6,8,12,15,35,45,4.5,7.5]),k=r(1,8)*100;return{q:`What is ${p}% of ${k}?`,a:p*k/100,w:`${D(p/100)} × ${k} = ${p*k/100}`}},
r=>{const p=5*r(2,19),k=20*r(1,12);return{q:`${p*k/100} is what percent of ${k}?`,a:p,d:p+'%',w:`${p*k/100} ÷ ${k} = ${D(p/100)} = ${p}%`}},
r=>{const p=r.of([10,15,20,25,30,40,60,75,80]),k=20*r(1,15);return{q:`${p*k/100} is ${p}% of what number?`,a:k,w:`${p*k/100} ÷ ${D(p/100)} = ${k}`}},
r=>{const p=r.of([20,25,30,40,60]),q=r.of([10,50,70,80,90]),k=20*r(1,10);return{q:`${p}% of a number is ${p*k/100}. What is ${q}% of the same number?`,a:q*k/100,w:`The number is ${p*k/100} ÷ ${D(p/100)} = ${k}. ${D(q/100)} × ${k} = ${q*k/100}`}});
A('7.3',
r=>{const p=4*r(5,40),t=r.of([5,6,7.5,8]);return{q:`A toy costs $${p}. The sales tax is ${t}%. How many dollars is the tax?`,a:D(p*t/100),d:$(p*t/100),w:`${D(t/100)} × ${p} = ${$(p*t/100)}`}},
r=>{const p=5*r(4,30),t=r.of([10,15,20,25,30]);return{q:`A shirt costs $${p}. It is ${t}% off. How many dollars is the sale price?`,a:D(p*(1-t/100)),d:$(p*(1-t/100)),w:`Discount: ${D(t/100)} × ${p} = ${$(p*t/100)}. ${p} − ${D(p*t/100)} = ${$(p*(1-t/100))}`}},
r=>{const p=10*r(2,9),t=r.of([15,18,20]);return{q:`A meal costs $${p}. You leave a ${t}% tip. How many dollars do you pay in all?`,a:D(p*(1+t/100)),d:$(p*(1+t/100)),w:`Tip: ${D(t/100)} × ${p} = ${$(p*t/100)}. Total: ${$(p*(1+t/100))}`}},
r=>{const s=1000*r(4,20),t=r(2,8),b=100*r(3,8);return{q:`A salesperson earns $${b} plus ${t}% of sales. Sales are $${N(s)}. How many dollars does the salesperson earn?`,a:b+s*t/100,w:`${D(t/100)} × ${N(s)} = ${N(s*t/100)}. ${b} + ${N(s*t/100)} = ${N(b+s*t/100)}`}},
r=>{const t=r.of([10,20,25,30,40]),p=20*r(2,12);return{q:`After a ${t}% discount, a game costs $${p*(100-t)/100}. How many dollars was the original price?`,a:p,w:`You pay ${100-t}%. ${p*(100-t)/100} ÷ ${D((100-t)/100)} = ${p}`}});
A('7.4',
r=>{const a=20*r(1,12),p=r.of([5,10,15,20,25,30,40,50,75]);return{q:`What is the percent increase from ${a} to ${a+a*p/100}?`,a:p,d:p+'%',w:`Change: ${a*p/100}. ${a*p/100} ÷ ${a} = ${D(p/100)} = ${p}%`}},
r=>{const a=20*r(1,12),p=r.of([5,10,15,20,25,30,40,50,75]);return{q:`What is the percent decrease from ${a} to ${a-a*p/100}?`,a:p,d:p+'%',w:`Change: ${a*p/100}. ${a*p/100} ÷ ${a} = ${D(p/100)} = ${p}%`}},
r=>{const a=20*r(2,20),p=5*r(1,12),z=r(0,1);return{q:`${z?'Increase':'Decrease'} ${a} by ${p}%.`,a:D(a+(z?1:-1)*a*p/100),w:`${D(p/100)} × ${a} = ${a*p/100}. ${a} ${z?'+':'−'} ${a*p/100} = ${D(a+(z?1:-1)*a*p/100)}`}},
r=>{const a=100*r(2,9),p=r.of([10,20,25,50]),q=r.of([10,20,25]),b=a+a*p/100;return{q:`${a} goes up ${p}%. Then the new value goes down ${q}%. What is the final value?`,a:D(b-b*q/100),w:`${a} + ${a*p/100} = ${b}. Then ${q}% of ${b} is ${D(b*q/100)}. ${b} − ${D(b*q/100)} = ${D(b-b*q/100)}`}},
r=>{const p=r.of([10,20,25,30,40,50]),z=r(0,1),a=20*r(2,15),m=100+(z?p:-p);return{q:`After a ${p}% ${z?'increase':'decrease'}, a number is ${a*m/100}. What was the original number?`,a:a,w:`It is now ${m}% of the original. ${a*m/100} ÷ ${D(m/100)} = ${a}`}});
A('7.5',
r=>{const p=100*r(2,12),t=r(2,8),y=r(2,5);return{q:`Find the simple interest in dollars on $${N(p)} at ${t}% a year for ${y} years.`,a:p*t*y/100,w:`${N(p)} × ${D(t/100)} × ${y} = ${N(p*t*y/100)}`}},
r=>{const p=600*r(1,5),t=r(2,8),m=r.of([3,4,6,8,9]);return{q:`Find the simple interest in dollars on $${N(p)} at ${t}% a year for ${m} months.`,a:p*t*m/1200,w:`${m} months is ${F(m,12)} of a year. ${N(p)} × ${D(t/100)} × ${F(m,12)} = ${N(p*t*m/1200)}`}},
r=>{const p=100*r(5,30),t=r(3,8),y=r(2,5);return{q:`$${N(p)} earns simple interest at ${t}% a year. How many dollars are in the account after ${y} years?`,a:p+p*t*y/100,w:`Interest: ${N(p*t*y/100)}. ${N(p)} + ${N(p*t*y/100)} = ${N(p+p*t*y/100)}`}},
r=>{const p=100*r(4,20),t=r(3,8),y=r(2,6);return{q:`$${N(p)} earns $${N(p*t*y/100)} at ${t}% simple interest a year. How many years does it take?`,a:y,w:`One year earns ${N(p*t/100)}. ${N(p*t*y/100)} ÷ ${N(p*t/100)} = ${y}`}},
r=>{const p=1000*r(1,8),t=r.of([5,10,20]),b=p*(1+t/100);return{q:`$${N(p)} earns ${t}% interest compounded once a year. How many dollars are in the account after 2 years?`,a:D(b*(1+t/100)),d:$(b*(1+t/100)),w:`After 1 year: ${N(b)}. After 2 years: ${N(b)} × ${1+t/100} = ${N(b*(1+t/100))}`}});
A('7.6',
r=>{const p=5*r(1,18);return{q:`A sector is ${p}% of a circle. How many degrees is its central angle?`,a:p*3.6,w:`${D(p/100)} × 360 = ${D(p*3.6)}`}},
r=>{const p=5*r(1,18);return{q:`A sector has a central angle of ${D(p*3.6)}°. What percent of the circle is it?`,a:p,d:p+'%',w:`${D(p*3.6)} ÷ 360 = ${D(p/100)} = ${p}%`}},
r=>{const p=r.of([10,15,20,25,30,35,40]),t=20*r(2,20);return{q:`A pie chart shows ${t} students. The soccer sector is ${p}%. How many students is that?`,a:p*t/100,w:`${D(p/100)} × ${t} = ${p*t/100}`}},
r=>{const a=r.of([30,40,45,60,72,90,120]),k=r(4,20);return{q:`A ${a}° sector stands for ${k} people. How many people are in the whole circle?`,a:k*360/a,w:`360 ÷ ${a} = ${360/a}. ${360/a} × ${k} = ${k*360/a}`}},
r=>{const[a,b,c]=r.of([[1,2,3],[2,3,4],[1,3,4],[2,3,5],[1,4,5],[3,4,5]]);return{q:`Three sectors fill a circle in the ratio ${a}:${b}:${c}. How many degrees is the largest angle?`,a:c*360/(a+b+c),w:`${a+b+c} parts make 360°, so one part is ${360/(a+b+c)}°. ${c} × ${360/(a+b+c)} = ${c*360/(a+b+c)}`}});
A('7.7',
r=>{const p=r.of([10,1,25,50]),k=p===1?100*r(2,30):20*r(2,40);return{q:`What is ${p}% of ${N(k)}?`,a:k*p/100,w:`${p}% is ${F(p,100)}. ${N(k)} ÷ ${100/p} = ${N(k*p/100)}`}},
r=>{const k=5*r(21,60);return{q:`${D(k/100)} is what percent?`,a:k,d:k+'%',w:`Multiply by 100: ${k}%`}},
r=>{const p=r.of([5,8,12,15,18,25,35]),z=r(0,1);return{q:`A price goes ${z?'up':'down'} ${p}%. What decimal do you multiply the old price by to get the new price?`,a:D(1+(z?p:-p)/100),w:`The new price is ${100+(z?p:-p)}% of the old price: ${D(1+(z?p:-p)/100)}`}},
r=>{const k=1000*r(2,9),p=r.of([5,10,20]);return{q:`A town of ${N(k)} people gets ${p}% smaller each year. How many people are there after 2 years?`,a:D(k*(1-p/100)**2),w:`Multiply by ${D(1-p/100)} twice: ${N(k*(1-p/100))}, then ${N(k*(1-p/100)**2)}`}},
r=>{const a=r.of([10,20,30,40,50]),b=r.of([10,20,30,40,50]),m=(100+a)*(100-b)/100-100;return m===0?null:{q:`The length of a rectangle goes up ${a}% and the width goes down ${b}%. By what percent does the area ${m>0?'increase':'decrease'}?`,a:Math.abs(D(m)),d:Math.abs(D(m))+'%',w:`${1+a/100} × ${D(1-b/100)} = ${D((100+a)*(100-b)/1e4)}. That is ${D(m+100)}% of the old area, ${m>0?'an increase':'a decrease'} of ${Math.abs(D(m))}%.`}});
A('7.8',
r=>{const c=50*r(4,30),d=50*r(1,8),z=r(0,1),s=z?c+d:c-d;return s<=0?null:{q:`A bag costs a store $${c} and sells for $${s}. How many dollars is the ${z?'profit':'loss'}?`,a:d,w:`${Math.max(c,s)} − ${Math.min(c,s)} = ${d}`}},
r=>{const c=20*r(2,20),p=5*r(1,10),z=r(0,1);return{q:`A store buys a chair for $${c} and sells it for $${c+(z?1:-1)*c*p/100}. What is the percent ${z?'profit':'loss'}?`,a:p,d:p+'%',w:`${z?'Profit':'Loss'}: ${c*p/100}. ${c*p/100} ÷ ${c} = ${D(p/100)} = ${p}%`}},
r=>{const c=100*r(2,20),p=r.of([5,8,10,12,15,20,25]),z=r(0,1);return{q:`A store buys a table for $${N(c)}. How many dollars must it sell for to make ${p===8?'an':'a'} ${p}% ${z?'profit':'loss'}?`,a:c+(z?1:-1)*c*p/100,w:`${D(1+(z?p:-p)/100)} × ${N(c)} = ${N(c+(z?1:-1)*c*p/100)}`}},
r=>{const c=100*r(2,20),p=r.of([10,20,25,30,40]),z=r(0,1),s=c+(z?1:-1)*c*p/100;return{q:`A phone sells for $${N(s)} at a ${p}% ${z?'profit':'loss'}. How many dollars did it cost the store?`,a:c,w:`${N(s)} ÷ ${D(1+(z?p:-p)/100)} = ${N(c)}`}},
r=>{const n=r.of([20,25,40,50]),c=r(2,6)*50/ (n===20?1:1),p=r.of([20,40,50,60]);const cost=c*n/50*10,unit=cost/n,s=unit*(1+p/100);return Number.isInteger(s*100)?{q:`${n} pens cost ${$(cost/10)}. They sell for ${$(s/10)} each. What is the percent profit?`,a:p,d:p+'%',w:`One pen costs ${$(unit/10)}. Profit on each: ${$((s-unit)/10)}. ${D((s-unit)/10)} ÷ ${D(unit/10)} = ${p}%`}:null});
A('7.9',
r=>{const p=r(2,35),z=r(0,1);return{q:`A value ${z?'gains':'loses'} ${p}% a year. What decimal do you multiply by each year?`,a:D(1+(z?p:-p)/100),w:`${z?`100% + ${p}%`:`100% − ${p}%`} = ${100+(z?p:-p)}% = ${D(1+(z?p:-p)/100)}`}},
r=>{const v=1000*r(4,40),p=r.of([5,8,10,12,15,20,25]);return{q:`A car worth $${N(v)} loses ${p}% of its value in a year. How many dollars is it worth after 1 year?`,a:v*(100-p)/100,w:`${D(1-p/100)} × ${N(v)} = ${N(v*(100-p)/100)}`}},
r=>{const v=100000*r(1,5),p=r.of([5,10,20]);return{q:`A house worth $${N(v)} gains ${p}% a year. How many dollars is it worth after 2 years?`,a:D(v*(1+p/100)**2),w:`After 1 year: ${N(v*(1+p/100))}. After 2 years: ${N(v*(1+p/100)**2)}`}},
r=>{const p=r.of([5,10,15,20,25,30,40,50]);return{q:`A machine loses ${p}% of its value each year. What percent has it lost after 2 years?`,a:D(100-(100-p)**2/100),d:D(100-(100-p)**2/100)+'%',w:`${D(1-p/100)} × ${D(1-p/100)} = ${D((1-p/100)**2)}, so ${D((100-p)**2/100)}% is left. 100 − ${D((100-p)**2/100)} = ${D(100-(100-p)**2/100)}`}},
r=>{const v=1000*r(2,30),p=r.of([10,20,50]),w=D(v*(1+p/100)**2);return{q:`Land gained ${p}% a year for 2 years. Now it is worth $${N(w)}. How many dollars was it worth at first?`,a:v,w:`${N(w)} ÷ ${1+p/100} = ${N(w/(1+p/100))}. Divide by ${1+p/100} again: ${N(v)}`}});
A('7.10',
r=>{const p=r.of([10,15,20,25,30]),c=100*r(3,20);return{q:`A sofa costs $${N(c)}. The deposit is ${p}%. How many dollars is the deposit?`,a:p*c/100,w:`${D(p/100)} × ${N(c)} = ${p*c/100}`}},
r=>{const n=r.of([6,10,12]),m=5*r(4,20),d=50*r(1,6);return{q:`A laptop costs $${N(n*m+d)}. You pay a deposit of $${d}, then ${n} equal payments. How many dollars is each payment?`,a:m,w:`${N(n*m+d)} − ${d} = ${n*m}. ${n*m} ÷ ${n} = ${m}`}},
r=>{const n=r.of([6,10,12]),u=r(15,40)*10,s=r.of([10,20,25,50]);return{q:`One drink costs ${$(u/100)}. A box of ${n} costs ${$(n*(u-s)/100)}. How many cents do you save on each drink when you buy the box?`,a:s,w:`${$(n*(u-s)/100)} ÷ ${n} = ${$((u-s)/100)} each. ${$(u/100)} − ${$((u-s)/100)} = ${s} cents`}},
r=>{const a=10*r(210,890),k=10*r(8,40),c=r.of([10,12,15,20]),f=r(5,15);return{q:`An electric meter read ${N(a)}. Now it reads ${N(a+k)}. One unit costs ${c} cents, and there is a fixed charge of $${f}. How many dollars is the bill?`,a:D(k*c/100+f),d:$(k*c/100+f),w:`Units: ${k}. ${k} × ${c} cents = ${$(k*c/100)}. Add $${f}: ${$(k*c/100+f)}`}},
r=>{const p=r.of([5,7.5,10,20]),b=40*r(2,20);return{q:`A phone costs $${D(b*(1+p/100))} with a ${p}% tax included. How many dollars is the price before tax?`,a:b,w:`${D(b*(1+p/100))} ÷ ${D(1+p/100)} = ${b}`}});
A('7.11',
r=>{const i=100*r(20,60),e=100*r(10,19);return{q:`A family earns $${N(i)} a month and spends $${N(e)}. How many dollars do they save?`,a:i-e,w:`${N(i)} − ${N(e)} = ${N(i-e)}`}},
r=>{const i=100*r(10,50),p=5*r(1,8);return{q:`${nm(r)} saves $${N(i*p/100)} out of an income of $${N(i)}. What percent is that?`,a:p,d:p+'%',w:`${N(i*p/100)} ÷ ${N(i)} = ${D(p/100)} = ${p}%`}},
r=>{const i=100*r(20,60),a=5*r(4,7),b=5*r(2,5),c=5*r(1,4);return{q:`A family earns $${N(i)}. Food is ${a}%, rent is ${b}% and transport is ${c}%. The rest is saved. How many dollars is that?`,a:i*(100-a-b-c)/100,w:`100 − ${a} − ${b} − ${c} = ${100-a-b-c}%. ${D((100-a-b-c)/100)} × ${N(i)} = ${N(i*(100-a-b-c)/100)}`}},
r=>{const s=r(5,20)*5,k=r(6,30),h=10*r(2,12);return{q:`${nm(r)} wants a bike that costs $${s*k+h}. $${h} is saved already, and $${s} more is saved each week. How many weeks will it take?`,a:k,w:`${s*k+h} − ${h} = ${s*k}. ${s*k} ÷ ${s} = ${k}`}},
r=>{const i=300*r(4,12),[a,b]=r.of([[2,3],[3,4],[4,5],[5,6]]),m=i*(b-a)/b,k=r(3,10);return Number.isInteger(m)?{q:`${nm(r)} earns $${N(i)} a month and spends ${fr(a,b)} of it. The rest is saved. How many months does it take to save $${N(m*k)}?`,a:k,w:`${F(b-a,b)} of ${N(i)} is ${N(m)} saved each month. ${N(m*k)} ÷ ${N(m)} = ${k}`}:null});
})();
