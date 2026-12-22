// One list of books for every page. Titles and Amazon IDs come from ../toolsformasteringmath/amazon.html.
// To add a book: add a line to BOOKS (and its cover to assets/amz/), then put its key in the right classes in CLASSES.
const AMZ_ALL='https://www.amazon.com/s?k=Amos+Tarfa';
const KINDLE='https://www.amazon.com/Kindle-Store-Amos-Tarfa/s?rh=n:133140011,p_27:Amos+Tarfa';
const BOOKS={
B0HMKLDMYY:['PreAlgebra Textbook','Textbook','Whole numbers, fractions, decimals, percents and integers, ready for algebra.'],
B0HKTGNSN5:['PreAlgebra Workbook','Workbook','Room to practice every PreAlgebra lesson, topic by topic.'],
B0HML4TTTS:['Algebra 1 & 2 Textbook','Textbook','Equations, graphing, functions, polynomials and quadratics, through to college algebra.'],
B0HMHM81B9:['Algebra 1 & 2 Workbook','Workbook','Room to practice every Algebra 1 and Algebra 2 lesson.'],
B0HML579CZ:['Precalculus & Geometry Textbook','Textbook','Geometry, trigonometry and precalculus: the bridge to calculus.'],
PCGWB:['Precalculus & Geometry Workbook','Workbook','Room to practice every Precalculus and Geometry lesson.',AMZ_ALL,'Find on Amazon'],
B0DPMHW85D:['Counting To Calculus Journal','Journal','One place for notes and reflections across the whole series.'],
B0HTD1RXJS:['Tools for Mastering Mathematics Workbook','Workbook, second edition','33 lessons and 1,211 problems with room for your working, plus the Mathematics Reference Book. With Nathan Jersett.'],
B07L7YQSXK:['Tools for Mastering Mathematics','Kindle, first edition','The problem in math education, and the tools that solve it. With Nathan Jersett.'],
B0HSL1FGJM:['Fundamentals of Arithmetic and Number Theory','Textbook','41 topics, 287 worked examples and 410 practice problems, with an answer key. With Nathan Jersett.'],
B0HSL2J3QQ:['Fractions, Complex Fractions, Percent, Decimals','Textbook','55 topics, 365 worked examples and 550 practice problems, with an answer key. With Nathan Jersett.'],
B0HSLB81YM:['Polynomials 1','Textbook','Operations, factoring, graphs, roots, division and the theorems about roots.'],
'1732194211':['Everything Elementary Math & PreAlgebra','Paperback, earlier edition','One book that covers elementary math through pre-algebra.'],
B0DP6LVWKG:['Everything Algebra 1 & Algebra 2 with Chemistry','Paperback, earlier edition','Algebra alongside chemistry.'],
B0DMS574MW:['Geometry & Trigonometry','Paperback, earlier edition','Geometry and trigonometry in one book.'],
B0DP6BCPF9:['An Introduction to the Mathematical Sciences','Paperback, earlier edition','Where mathematics meets the sciences.'],
B0DZXW5D7T:['Intermediate Algebra Workbook For Everyone','Workbook','Practice to go with the OpenStax textbook.'],
B0DZXQVYJX:['PreCalculus Workbook For Everyone','Workbook','Practice to go with the OpenStax textbook.'],
B0DRJLZXR9:['Calculus Workbook For Everyone','Workbook','Practice for a first calculus course.'],
B0DT9WGGPZ:['Calculus 2 Workbook For Everyone','Workbook','Practice for the second calculus course.'],
B0DTLFDXSF:['Calculus 3 Workbook For Everyone','Workbook','Practice for the third calculus course.'],
B0DTGJ87QD:['Differential Equations Workbook For Everyone','Workbook','The next step after calculus.'],
B0DTGJTWK8:['Linear Algebra Workbook For Everyone','Workbook','The mathematics underneath machine learning.'],
B0DTGJ3CDW:['Discrete Math Workbook For Everyone','Workbook','The mathematics of computer science.'],
B0DS8W6YB6:['Statistics Workbook For Everyone','Workbook','Practice for a statistics course.'],
B0DRP2532K:['Physics Workbook For Everyone','Workbook','Practice for a physics course.'],
B0DRNVSNN7:['Chemistry Workbook For Everyone','Workbook','Practice for a chemistry course.'],
B0DSK8D1T8:['Economics Workbook For Everyone','Workbook','Practice for an economics course.'],
'1935265296':['Christianity 201: The Pursuit of Excellence','Paperback, character and purpose',''],
K1:['Principles for Academic Excellence','Kindle, character and purpose','',KINDLE,'Find on Kindle'],
K2:['Pursuing Excellence in Character','Kindle, character and purpose','',KINDLE,'Find on Kindle'],
K3:['Why Do I Exist? Living a Life of Purpose','Kindle, character and purpose','',KINDLE,'Find on Kindle']};
// Classics Library: live payment links from ads/order/STRIPE_LINKS.md. [title, grade, cover, link]
// Shelf order (JavaScript lists all-number IDs first, so put them back after the main series)
const LATE=['1732194211'],LAST=['1935265296','K1','K2','K3'];
const ORDER=[...Object.keys(BOOKS).filter(k=>!LATE.includes(k)&&!LAST.includes(k)),...LATE,...LAST];
const CLASSICS=[['Ancient Math History','Grade 5 Reader',1,'8x200j9cU3f72kYgeL6EU0a'],['Middle Ages Math History','Grade 6 Reader',2,'6oU14n74M02V8Jm0fN6EU0b'],['Early Modern Math History','Grade 7 Reader',3,'dRm28rgFm02V5xa0fN6EU0c'],['Science and Technology History','Grade 8 Reader',4,'cNi3cv2OwbLD3p2e6D6EU0d'],['Ancient Math History','Grade 9 Source Book',1,'4gM00jdtag1T5xa3rZ6EU0e'],['Middle Ages Math History','Grade 10 Source Book',2,'dRmaEXexe9Dv6Be7If6EU0f'],['Early Modern Math History','Grade 11 Source Book',3,'bJefZhdtaaHz4t61jR6EU0g'],['Science and Technology History','Grade 12 Source Book',4,'9B6aEX88Q8zr7FibYv6EU0h']];
const NSM='https://claude.ai/artifact/2VRYAydc7kQVrH24nBPrN7';
const WAIT='https://toolsformasteringmath.vercel.app/waitlist.html';
// id, name, what the year is about, Amazon keys, Classics volumes, Nigerian class [cover, name]
const EL=['1732194211'],EL2=['1732194211','B0HSL1FGJM'];
const CLASSES=[
['pre-k','Pre-K','Counting real things, sorting, shapes and patterns.',[],[],['n1','Nursery 1']],
['kindergarten','Kindergarten','Numbers to 10 and beyond, shapes, and comparing sizes.',[],[],['n2','Nursery 2']],
['grade-1','Grade 1','Adding and subtracting with understanding, and what each digit stands for.',EL,[],['p1','Primary 1']],
['grade-2','Grade 2','Bigger numbers, place value, and the first steps into multiplying.',EL,[],['p2','Primary 2']],
['grade-3','Grade 3','Multiplication, division and the first fractions.',EL,[],['p3','Primary 3']],
['grade-4','Grade 4','Larger numbers, factors and multiples, fractions and decimals.',EL2,[],['p4','Primary 4']],
['grade-5','Grade 5','Fractions and decimals, all four operations.',['B0HSL1FGJM','B0HSL2J3QQ','1732194211'],[1],['p5','Primary 5']],
['grade-6','Grade 6','Percents, ratios, negative numbers, and getting ready for algebra.',['B0HSL2J3QQ','B0HSL1FGJM','1732194211'],[2],['p6','Primary 6']],
['pre-algebra','Pre-Algebra','Close every gap in fractions, percents and integers before algebra begins.',['B0HMKLDMYY','B0HKTGNSN5','B0HTD1RXJS','B0HSL2J3QQ'],[3]],
['algebra-1','Algebra 1','Equations, graphs, functions and quadratics.',['B0HML4TTTS','B0HMHM81B9','B0HTD1RXJS','B0DP6LVWKG'],[4]],
['algebra-2','Algebra 2','Polynomials, logarithms and functions in depth.',['B0HML4TTTS','B0HMHM81B9','B0HSLB81YM','B0DZXW5D7T'],[6]],
['geometry','Geometry','Shapes, angles, area, volume and proof.',['B0HML579CZ','PCGWB','B0DMS574MW'],[5]],
['pre-calculus','Pre-Calculus','Trigonometry and functions: the last bridge before calculus.',['B0HML579CZ','PCGWB','B0DZXQVYJX'],[7]],
['calculus','Calculus','How things change, and how small pieces add up. Then what comes after.',['B0DRJLZXR9','B0DT9WGGPZ','B0DTLFDXSF','B0DTGJ87QD','B0DTGJTWK8'],[8]],
['statistics','Statistics','Reading data honestly and reasoning about chance.',['B0DS8W6YB6','B0DTGJ3CDW','B0DTGJTWK8'],[8]],
['science','Science','Physics, chemistry and the mathematics that runs through them.',['B0DRP2532K','B0DRNVSNN7','B0DP6BCPF9','B0DP6LVWKG'],[4,8]]];
{
const e=s=>s.replace(/&/g,'&amp;').replace(/</g,'&lt;'),$=s=>document.querySelector(s);
const url=k=>BOOKS[k][3]||'https://www.amazon.com/dp/'+k;
const cover=k=>BOOKS[k][3]?`<span class="tile">${e(BOOKS[k][0])}</span>`:`<img src="assets/amz/${k}.jpg" alt="Cover of ${e(BOOKS[k][0])}" loading="lazy">`;
const card=(cv,kind,t,d,u,b)=>`<article class="bk"><a class="cv" href="${u}" target="_blank" rel="noopener" tabindex="-1">${cv}</a><div><small>${kind}</small><h4>${e(t)}</h4>${d?`<p>${e(d)}</p>`:''}<a class="btn" href="${u}" target="_blank" rel="noopener">${b}</a></div></article>`;
const bk=k=>card(cover(k),BOOKS[k][1],BOOKS[k][0],BOOKS[k][2],url(k),BOOKS[k][4]||'Order on Amazon');
const shelf=$('#shelf');
if(shelf){shelf.innerHTML=ORDER.map(k=>`<a href="${url(k)}" target="_blank" rel="noopener">${cover(k)}${e(BOOKS[k][0])}<small>${BOOKS[k][1]}</small></a>`).join('');
 const mv=d=>shelf.scrollBy({left:d*shelf.clientWidth*.8,behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth'});
 $('#prev').onclick=()=>mv(-1);$('#next').onclick=()=>mv(1);
 shelf.addEventListener('keydown',v=>{if(v.key==='ArrowRight'){mv(1);v.preventDefault()}if(v.key==='ArrowLeft'){mv(-1);v.preventDefault()}});}
const pick=$('#pick');
if(pick){
 pick.innerHTML=CLASSES.map(c=>`<a href="#${c[0]}">${c[1]}</a>`).join('');
 const show=(first)=>{const id=location.hash.slice(1),hit=CLASSES.find(c=>c[0]===id),c=hit||CLASSES[8];
  if(!first&&!hit)return;
  pick.querySelectorAll('a').forEach(a=>a.hash==='#'+c[0]?a.setAttribute('aria-current','true'):a.removeAttribute('aria-current'));
  let h=`<h2>${c[1]}</h2><p class="lead">${c[2]}</p>`;
  if(c[3].length)h+=`<h3 class="g">Order on Amazon</h3><div class="grid">${c[3].map(bk).join('')}</div>`;
  else h+=`<div class="note"><h3>Ask us about ${c[1]}</h3><p>We don't have a ${c[1]} book on Amazon yet. Write to <a href="mailto:Support@CountingToCalculus.org?subject=${encodeURIComponent(c[1]+' math')}">Support@CountingToCalculus.org</a>, tell us your child's age and where you live, and we will help you choose what to use.</p><p><b>Start tonight:</b> count ten real things together, touching each one. Move them around and ask, "How many now?" When your child knows it is still ten without counting again, a big idea has landed.</p></div>`;
  if(c[4].length)h+=`<h3 class="g">Add the history: the Classics Library</h3><div class="grid">${c[4].map(v=>{const x=CLASSICS[v-1];return card(`<img src="assets/cl_v${x[2]}.jpg" alt="Cover of ${x[0]}" loading="lazy">`,`Volume ${v}, ${x[1]}`,x[0],'Read their lives, read their words, work their mathematics. $79.99, shipping billed separately. Ships from January 2, 2027.','https://buy.stripe.com/'+x[3],'Pre-order')}).join('')}</div>`;
  if(c[5]){const w=c[5][0]==='p6';h+=`<h3 class="g">Living in Nigeria?</h3><div class="grid">${card(`<img src="assets/ng/${c[5][0]}.jpg" alt="Cover of ${c[5][1]} Mathematics" loading="lazy">`,'Nigerian School of Mathematics',c[5][1]+' Mathematics','Textbook and workbook, aligned to the NERDC National Curriculum. Delivered in Nigeria only.',w?WAIT:NSM,w?'Join the waitlist':'Order in Nigeria')}</div>`}
  $('#cls').innerHTML=h; if(!first||hit)$('#cls').scrollIntoView();};
 addEventListener('hashchange',()=>show(false));show(true);
}
}
