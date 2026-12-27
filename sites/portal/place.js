// Placement test for Volume 1. Every question is made from a seed, so the same seed and answers always give the same result.
const PLACE=(()=>{
const VERSION=1;
// Small seeded random generator (mulberry32)
const rng=s=>()=>{s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
const gcd=(a,b)=>b?gcd(b,a%b):Math.abs(a);
const n=v=>String(v).replace('-','−'),par=v=>v<0?`(${n(v)})`:n(v),big=v=>v.toLocaleString('en-US');
const fr=(a,b)=>`<math><mfrac><mn>${a}</mn><mn>${b}</mn></mfrac></math>`,X='<i>x</i>',Y='<i>y</i>';
const low=(a,b)=>{const g=gcd(a,b);return b/g===1?String(a/g):`${a/g}/${b/g}`};
const dec=v=>String(+v.toFixed(8));
const term=(c,v)=>c<0?` − ${c===-1&&v?'':-c}${v}`:` + ${c===1&&v?'':c}${v}`;
// A grid with one point on it
const grid=(px,py)=>{const s=22,o=132,at=v=>o+v*s;let g='';for(let i=-5;i<=5;i++)g+=`<path d="M${at(i)} 11V253M11 ${at(i)}H253" stroke="#cdd6ec"/>`;
 for(const i of[-5,-3,-1,1,3,5])g+=`<text x="${at(i)}" y="${o+15}" text-anchor="middle">${n(i)}</text><text x="${o-6}" y="${at(-i)+4}" text-anchor="end">${n(i)}</text>`;
 return`<svg class="grid" viewBox="0 0 264 264" role="img" aria-label="A point P on a coordinate plane, ${Math.abs(px)} ${px<0?'left':'right'} and ${Math.abs(py)} ${py<0?'down':'up'} from the center"><g fill="#101f4d" font-size="12">${g}</g><path d="M${o} 6V258M6 ${o}H258" stroke="#101f4d" stroke-width="2"/><circle cx="${at(px)}" cy="${at(-py)}" r="6" fill="#E87722"/><text x="${at(px)+9}" y="${at(-py)-8}" font-size="16" font-weight="700" fill="#101f4d">P</text></svg>`};
// Each chapter has three questions: [lesson, lesson title, maker]. A maker returns {q: question, a: answer, o: choices, h: how to write it}.
const F='Write your answer as a fraction.';
const BANK=[
['First Steps',[
 ['0.5','Multiplication: Equal Groups, Arrays and Tables',(r)=>{const a=r(4,9),b=r(6,9);return{q:`${a} × ${b} = ?`,a:a*b}}],
 ['0.2','Numbers to 999 and the Number Line',(r)=>{const a=100*r(3,8)+r(0,9);return{q:`What number is 10 less than ${a}?`,a:a-10}}],
 ['0.7','Halves, Quarters and Fractions of a Quantity',(r)=>{const k=r(4,12);return{q:`What is one quarter of ${4*k}?`,a:k}}]]],
['Whole Numbers',[
 ['1.3','Multiplication and Division of Whole Numbers',(r)=>{const d=r(6,9),k=r(104,409);return{q:`${big(d*k)} ÷ ${d} = ?`,a:k}}],
 ['1.5','Order of Operations',(r)=>{const b=r(2,4),c=r(3,5),a=b*c+r(5,15),d=r(2,9);return{q:`${a} − ${b} × ${c} + ${d} = ?`,a:a-b*c+d}}],
 ['1.6','Solving Equations by Addition and Subtraction',(r)=>{const s=r(14,38),b=r(15,39);return{q:`Solve ${X} + ${b} = ${s+b}. What is ${X}?`,a:s}}]]],
['The Integers',[
 ['2.3','Subtracting Integers',(r)=>{const a=r(3,9),b=r(4,12);return{q:`−${a} − (−${b}) = ?`,a:b-a}}],
 ['2.5','Order of Operations with Integers',(r)=>{const a=r(2,9),b=r(2,5),c=r(2,6);return{q:`${a} − ${b}(−${c}) = ?`,a:a+b*c}}],
 ['2.4','Multiplying and Dividing Integers',(r)=>{const d=r(3,9),k=r(4,12);return{q:`−${d*k} ÷ ${d} = ?`,a:-k}}]]],
['The Fundamentals of Algebra',[
 ['3.2','Evaluating Algebraic Expressions',(r)=>{const p=r(2,5),s=r(2,4),a=r(2,6),b=-r(2,6);return{q:`What is ${p}<i>a</i> − ${s}<i>b</i> when <i>a</i> = ${a} and <i>b</i> = ${n(b)}?`,a:p*a-s*b}}],
 ['3.5','Solving Equations Involving Integers',(r)=>{const x=r(3,9)*(r(0,1)?1:-1),c=r(2,3),a=c+r(2,5);let b=r(2,12);if((a-c)*x+b===0)b++;return{q:`Solve ${a}${X} + ${b} = ${c}${X}${term((a-c)*x+b,'')}. What is ${X}?`,a:x}}],
 ['3.4','Combining Like Terms',(r)=>{const a=r(4,8),b=r(2,6),d=r(2,6);const f=(p,s)=>`${p===1?'':p}${X} + ${s}${Y}`;return{q:`Simplify ${a}${X} + ${b}${Y} − ${X} + ${d}${Y}.`,a:f(a-1,b+d),o:[f(a+1,b+d),`${a-1+b+d}${X}${Y}`,f(a,b+d)]}}]]],
['Fractions',[
 ['4.4','Adding and Subtracting Fractions',(r)=>{const[a,b,c,d]=r.of([[2,3,1,4],[1,2,2,5],[3,4,1,5],[1,6,3,4],[2,5,1,3],[3,8,1,6],[5,6,1,8],[1,4,3,10]]);return{q:`${fr(a,b)} + ${fr(c,d)} = ?`,a:low(a*d+b*c,b*d),h:F}}],
 ['4.3','Dividing Fractions',(r)=>{const[a,b,c,d]=r.of([[3,4,2,5],[2,3,5,7],[5,6,2,3],[4,5,3,10],[3,8,1,4],[7,8,3,4],[5,9,2,3],[2,7,3,5]]);return{q:`${fr(a,b)} ÷ ${fr(c,d)} = ?`,a:low(a*d,b*c),h:F}}],
 ['4.8','Solving Equations with Fractions',(r)=>{const[a,b]=r.of([[2,3],[3,4],[2,5],[3,5],[5,6]]),k=r(2,7);return{q:`Solve ${fr(a,b)}${X} = ${a*k}. What is ${X}?`,a:b*k}}]]],
['Decimals',[
 ['5.3','Multiplying Decimals',(r)=>{const a=r(12,48),b=r(3,9);return{q:`${dec(a/10)} × ${dec(b/10)} = ?`,a:dec(a*b/100)}}],
 ['5.4','Dividing Decimals',(r)=>{const d=r(3,9),k=r(12,45);return{q:`${dec(d*k/100)} ÷ ${dec(d/100)} = ?`,a:k}}],
 ['5.8','The Pythagorean Theorem',(r)=>{const[a,b,c]=r.of([[3,4,5],[5,12,13],[8,15,17],[7,24,25]]),k=c>13?1:r(1,3);return{q:`The two short sides of a right triangle are ${a*k} cm and ${b*k} cm. How long is the longest side, in cm?`,a:c*k}}]]],
['Ratios and Proportions',[
 ['6.2','Introduction to Proportions',(r)=>{const[a,b]=r.of([[2,3],[3,4],[5,8],[3,7],[4,9],[5,6]]),k=r(3,8);return{q:`<math><mfrac><mi>x</mi><mn>${b*k}</mn></mfrac></math> = ${fr(a,b)}. What is ${X}?`,a:a*k}}],
 ['6.6','Sharing, Increasing and Decreasing in a Ratio',(r)=>{const[a,b]=r.of([[2,3],[3,5],[1,4],[4,5],[3,4]]),k=r(5,12);return{q:`Two friends share $${(a+b)*k} in the ratio ${a} : ${b}. How many dollars is the larger share?`,a:b*k}}],
 ['6.8','Speed, Distance and Time',(r)=>{const v=10*r(4,9),h=r(1,3);return{q:`A bus travels at ${v} km per hour for ${h} hour${h>1?'s':''} and 30 minutes. How many km does it travel?`,a:v*h+v/2}}]]],
['Percent',[
 ['7.2','Solving Basic Percent Problems',(r)=>{const p=5*r(3,17),b=20*r(2,9);return{q:`What is ${p}% of ${b}?`,a:dec(p*b/100)}}],
 ['7.4','Percent Increase or Decrease',(r)=>{const[a,p]=r.of([[40,25],[50,30],[80,15],[60,20],[25,40],[120,35],[200,45]]);return{q:`A price goes up from $${a} to $${a+a*p/100}. What is the percent increase?`,a:p,h:'Type the number of percent.'}}],
 ['7.7','Percents over 100%, Repeated Changes and Working Backward',(r)=>{const p=r.of([10,20,25,30,40]),a=20*r(2,9);return{q:`A coat costs $${dec(a*(100-p)/100)} after ${p}% off. How many dollars was it before?`,a}}]]],
['Graphing',[
 ['8.1','The Cartesian Coordinate System',(r)=>{const x=r(1,4)*(r(0,1)?1:-1);let y=r(1,4)*(r(0,1)?1:-1);if(Math.abs(y)===Math.abs(x))y=y<0?-5:5;const f=(a,b)=>`(${n(a)}, ${n(b)})`;return{q:`What are the coordinates of point P?${grid(x,y)}`,a:f(x,y),o:[f(y,x),f(-x,y),f(x,-y)]}}],
 ['8.2','Graphing Linear Equations',(r)=>{const m=r(2,4),b=r(2,7),x=r(2,5),y=m*x-b,f=(a,c)=>`(${n(a)}, ${n(c)})`;return{q:`Which point is on the line ${Y} = ${m}${X} − ${b}?`,a:f(x,y),o:[f(x,m*x+b),f(x+1,y),f(x,y+1)]}}],
 ['8.5','Graphing Inequalities on the Plane',(r)=>{const m=r(2,3),b=r(1,4),x=r(1,4),y=m*x+b,f=(a,c)=>`(${n(a)}, ${n(c)})`;return{q:`Which point makes ${Y} &gt; ${m}${X} + ${b} true?`,a:f(x,y+r(1,4)),o:[f(x,y),f(x+1,y),f(x,y-2)]}}]]],
['Exponents, Number Bases and Logarithms',[
 ['9.1','Laws of Exponents',(r)=>{const b=r(2,7),p=r(3,7),s=r(2,6);return{q:`${b}<sup>${p}</sup> × ${b}<sup>${s}</sup> = ${b}<sup><i>n</i></sup>. What is <i>n</i>?`,a:p+s}}],
 ['9.2','Zero, Negative and Fractional Exponents',(r)=>{const[b,e]=r.of([[2,3],[2,4],[3,2],[4,2],[5,2],[6,2],[10,2]]);return{q:`${b}<sup>−${e}</sup> = ?`,a:`1/${b**e}`,h:F}}],
 ['9.3','Standard Form (Scientific Notation)',(r)=>{const a=r(11,98),e=r(4,6),m=a%10?a:a+1;return{q:`Write ${dec(m/10)} × 10<sup>${e}</sup> as an ordinary number.`,a:Math.round(m*10**(e-1))}}]]],
['More Algebra',[
 ['10.4','Factoring Quadratic Expressions',(r)=>{const a=r(2,5),b=a+r(1,4),f=(c,d)=>`(${X}${term(c,'')})(${X}${term(d,'')})`;return{q:`Factor ${X}<sup>2</sup> + ${a+b}${X} + ${a*b}.`,a:f(a,b),o:[f(1,a*b),f(-a,-b),f(a,b+1)]}}],
 ['10.9','Simultaneous Equations: Elimination',(r)=>{const x=r(3,9),y=r(1,6),a=r(2,4);return{q:`${a}${X} + ${Y} = ${a*x+y} and ${X} − ${Y} = ${n(x-y)}. What is ${X}?`,a:x}}],
 ['10.7','Solving Quadratic Equations by Factoring',(r)=>{const a=r(2,5),b=a+r(1,5);return{q:`Solve ${X}<sup>2</sup> − ${a+b}${X} + ${a*b} = 0. What is the larger solution?`,a:b}}]]],
['Geometry',[
 ['11.4','Triangles: Types and Angles',(r)=>{const a=r(35,75),b=r(36,68);return{q:`Two angles of a triangle are ${a}° and ${b}°. How many degrees is the third angle?`,a:180-a-b}}],
 ['11.12','Similar Triangles and the Intercept Theorem',(r)=>{const a=r(3,6),b=a+r(1,4),k=r(2,5);return{q:`Two triangles are similar. The sides of the small one are ${a} cm and ${b} cm. The side that matches ${a} cm is ${a*k} cm on the large one. How many cm is the side that matches ${b} cm?`,a:b*k}}],
 ['11.6','Angles in Polygons',(r)=>{const[w,s]=r.of([['pentagon (5 sides)',5],['hexagon (6 sides)',6],['octagon (8 sides)',8],['decagon (10 sides)',10]]);return{q:`How many degrees do the inside angles of a ${w} add up to?`,a:(s-2)*180}}]]],
['Measurement',[
 ['12.5','Area of Triangles, Parallelograms and Trapezoids',(r)=>{const b=2*r(3,9),h=r(5,13);return{q:`A triangle has a base of ${b} cm and a height of ${h} cm. What is its area in square cm?`,a:b*h/2}}],
 ['12.10','Volume of Cuboids and Prisms; Capacity',(r)=>{const l=r(6,12),w=r(3,5),h=r(2,9);return{q:`A box is ${l} cm long, ${w} cm wide and ${h} cm high. What is its volume in cubic cm?`,a:l*w*h}}],
 ['12.6','Circles: Circumference and Area',(r)=>{const k=r(1,4);return{q:`A circle has a radius of ${7*k} cm. Use π = ${fr(22,7)}. How many cm is the circumference?`,a:44*k}}]]],
['Trigonometry and Bearings',[
 ['13.2','Trigonometric Ratios: Finding Sides',(r)=>{const h=2*r(5,16);return{q:`In a right triangle the longest side is ${h} cm and one angle is 30°. How many cm is the side opposite the 30° angle? (sin 30° = 0.5)`,a:h/2}}],
 ['13.1','Bearings',(r)=>{const b=5*r(5,34);return{q:`The bearing of B from A is ${String(b).padStart(3,'0')}°. What is the bearing of A from B, in degrees?`,a:b+180}}],
 ['13.3','Trigonometric Ratios: Finding Angles',(r)=>{const a=r(4,15);return{q:`In a right triangle, the side opposite an angle is ${a} cm and the side next to it (not the longest side) is also ${a} cm. How many degrees is the angle?`,a:45}}]]],
['Data, Sets and Probability',[
 ['14.3','Averages from Tables, Range and Outliers',(r)=>{const v=[r(1,4),r(3,6),r(2,5)];const[a,b,c]=v,s=[2,3,4];return{q:`Players scored goals like this. 2 goals: ${a} players. 3 goals: ${b} players. 4 goals: ${c} players. How many goals were scored altogether?`,a:s[0]*a+s[1]*b+s[2]*c}}],
 ['14.6','Probability',(r)=>{const a=r(2,6),b=r(3,7),c=r(2,5);return{q:`A bag holds ${a} red, ${b} blue and ${c} green marbles. You take one without looking. What is the probability that it is blue?`,a:low(b,a+b+c),h:F}}],
 ['14.7','Experiments and Combined Events',(r)=>{const a=r(1,3),t=a+r(2,4);return{q:`A bag holds ${t} marbles, and ${a} ${a>1?'are':'is'} red. You take one, put it back, then take one again. What is the probability that both are red?`,a:low(a*a,t*t),h:F}}]]]];
// The first lesson of each chapter, for a student who is new to all of it
const FIRST=['Counting, Tens and Ones, and Comparing to 100','Introduction to Whole Numbers','An Introduction to Integers','Mathematical Expressions','Equivalent Fractions','Introduction to Decimals','Introduction to Ratios and Rates','Percent, Decimals, and Fractions','The Cartesian Coordinate System','Laws of Exponents','Expanding, and Factoring by Common Factor','Lines, Angles, Turns and Compass Directions','Measuring Length, Mass, Capacity and Temperature','Bearings','Collecting Data: Tally Tables and Pictograms'];
// Question i of chapter c for this seed. Choices are mixed, always the same way for the same seed.
function make(seed,c,i){const f=rng((seed^(c*7919+i*104729+1))|0);for(let k=0;k<4;k++)f();const r=(a,b)=>a+Math.floor(f()*(b-a+1));r.of=x=>x[r(0,x.length-1)];
 const[l,t,m]=BANK[c][1][i],q=m(r);q.a=String(q.a);q.l=l;q.t=t;if(q.o){q.o=[...new Set([q.a,...q.o])];for(let k=q.o.length-1;k>0;k--){const j=r(0,k);[q.o[k],q.o[j]]=[q.o[j],q.o[k]]}}return q}
// Reads 3/4, 1 3/4, 0.75, 1,250, −6, $40, 25%, x = 7. Returns null when it is not a number.
function read(s){s=String(s).trim().replace(/[−–—]/g,'-').replace(/^[a-z]\s*=\s*/i,'').replace(/^(-?)\s*\$\s*/,'$1').replace(/\s*(%|°|cm|km|degrees|dollars|percent)\.?$/i,'').replace(/,(?=\d{3}(\D|$))/g,'').replace(',','.').replace(/^-\s+/,'-').trim();
 let m;if(m=s.match(/^(-?)(\d+)\s+(\d+)\s*\/\s*(\d+)$/))return+m[4]?(m[1]?-1:1)*(+m[2]+m[3]/m[4]):null;
 if(m=s.match(/^(-?\d+)\s*\/\s*(-?\d+)$/))return+m[2]?m[1]/m[2]:null;return/^-?(\d+\.?\d*|\.\d+)$/.test(s)?+s:null}
const right=(q,x)=>x!=null&&(q.o?x===q.a:read(x)!=null&&Math.abs(read(x)-read(q.a))<1e-9);
// Two questions for each chapter. If one is right and one is wrong, a third decides. The test ends after two chapters in a row with gaps.
function run(p){const done=[],ch=[];let k=0,gaps=0;
 for(let c=p.from;c<BANK.length&&gaps<2;c++){let ok=0,bad=0;const miss=[];
  for(let i=0;ok<2&&bad<2;i++){const q=make(p.seed,c,i);if(k>=p.ans.length)return{next:q,c,k,done,ch};const x=p.ans[k++],g=right(q,x);g?ok++:(bad++,miss.push(q.l));done.push({q,x,ok:g,c})}
  const ready=ok===2;ch.push({c,ready,miss,none:!ok});gaps=ready?0:gaps+1}
 const g=ch.find(x=>!x.ready),byBook=(a,b)=>a.split('.')[1]-b.split('.')[1];
 return{done,ch,k,start:g?(g.none?g.c+'.1':[...g.miss].sort(byBook)[0]):null,gap:g?.c,look:ch.filter(x=>x.ready).flatMap(x=>x.miss)}}
const title=l=>/\.1$/.test(l)&&l.split('.')[1]==='1'?FIRST[l.split('.')[0]]:BANK.flatMap(b=>b[1]).find(q=>q[0]===l)[1];
return{VERSION,BANK,make,read,right,run,title}})();
if(typeof module!=='undefined')module.exports=PLACE;
