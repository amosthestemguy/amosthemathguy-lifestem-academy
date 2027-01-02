// THE CATALOGUE. This is the file to edit.
// To add a resource: put a line in RES, then add its key to a course.
// To add a course: add a line to COURSES. Fields, split by |
//   id | title | stage | grades | subject | interests | what it is about | resource keys
// Stages: par (parents, preschool to Grade 4), test (SAT and ACT), ms (Grades 5-8), hs (9-12), ap, clep, col (college). Grades 13-16 mean college years 1-4.
// Resource keys: "os:slug" = OpenStax textbook (see openstax.js) · "w:1,2" = our worksheets for those lessons · others are in RES.

const SUBJECTS={math:'Mathematics',sci:'Science',comp:'Computing and engineering',eng:'English and writing',hist:'History and society',bus:'Business and money',lang:'Languages',art:'Art and music',think:'Thinking, faith and research'};
const INTERESTS={space:'Space and the universe',body:'Medicine and the body',ai:'AI and computers',build:'Building and engineering',money:'Money and business',law:'Law and government',nature:'Nature and climate',mind:'How people think',past:'People of the past',stories:'Stories and writing',art:'Art and music',cultures:'Languages and cultures',puzzles:'Puzzles and proof'};
const STAGES={par:'Parents of young children',ms:'Grades 5–8',hs:'Grades 9–12',test:'SAT and ACT',ap:'AP',clep:'CLEP',col:'College'};

// type: book (free textbook) · ours (a book by Amos Tarfa) · course (full free course) · video · read (original works) · practice · lab (simulations, tools, collections)
const G='Project Gutenberg',M='MIT OpenCourseWare',Y='Open Yale Courses',ocw=s=>'https://ocw.mit.edu/courses/'+s+'/',gut=n=>'https://www.gutenberg.org/ebooks/'+n;
const RES={
// Amos Tarfa's books (Amazon)
a1:['ours','PreAlgebra Textbook','Amos Tarfa','B0HMKLDMYY'],a2:['ours','PreAlgebra Workbook','Amos Tarfa','B0HKTGNSN5'],
a3:['ours','Algebra 1 & 2 Textbook','Amos Tarfa','B0HML4TTTS'],a4:['ours','Algebra 1 & 2 Workbook','Amos Tarfa','B0HMHM81B9'],
a5:['ours','Precalculus & Geometry Textbook','Amos Tarfa','B0HML579CZ'],
a6:['ours','Tools for Mastering Mathematics Workbook','Amos Tarfa and Nathan Jersett','B0HTD1RXJS'],
a7:['ours','Fundamentals of Arithmetic and Number Theory','Amos Tarfa and Nathan Jersett','B0HSL1FGJM'],
a8:['ours','Fractions, Complex Fractions, Percent, Decimals','Amos Tarfa and Nathan Jersett','B0HSL2J3QQ'],
a9:['ours','Polynomials 1','Amos Tarfa','B0HSLB81YM'],a10:['ours','Everything Elementary Math & PreAlgebra','Amos Tarfa','1732194211'],
a11:['ours','Geometry & Trigonometry','Amos Tarfa','B0DMS574MW'],a12:['ours','An Introduction to the Mathematical Sciences','Amos Tarfa','B0DP6BCPF9'],
a13:['ours','Intermediate Algebra Workbook For Everyone','Amos Tarfa','B0DZXW5D7T'],a14:['ours','PreCalculus Workbook For Everyone','Amos Tarfa','B0DZXQVYJX'],
a15:['ours','Calculus Workbook For Everyone','Amos Tarfa','B0DRJLZXR9'],a16:['ours','Calculus 2 Workbook For Everyone','Amos Tarfa','B0DT9WGGPZ'],
a17:['ours','Calculus 3 Workbook For Everyone','Amos Tarfa','B0DTLFDXSF'],a18:['ours','Differential Equations Workbook For Everyone','Amos Tarfa','B0DTGJ87QD'],
a19:['ours','Linear Algebra Workbook For Everyone','Amos Tarfa','B0DTGJTWK8'],a20:['ours','Discrete Math Workbook For Everyone','Amos Tarfa','B0DTGJ3CDW'],
a21:['ours','Statistics Workbook For Everyone','Amos Tarfa','B0DS8W6YB6'],a22:['ours','Physics Workbook For Everyone','Amos Tarfa','B0DRP2532K'],
a23:['ours','Chemistry Workbook For Everyone','Amos Tarfa','B0DRNVSNN7'],a24:['ours','Economics Workbook For Everyone','Amos Tarfa','B0DSK8D1T8'],
a25:['ours','Everything Algebra 1 & Algebra 2 with Chemistry','Amos Tarfa','B0DP6LVWKG'],
// our free pages and videos
guide:['practice','Families and Teachers Guide','Tools for Mastering Mathematics','https://toolsformasteringmath.vercel.app/guide.html'],
mhist:['read','Math History: twelve lives, twelve activities','Tools for Mastering Mathematics and Science','https://toolsformasteringmathandscience.vercel.app/math-history.html'],
shist:['read','Science History: ten scientists and home experiments','Tools for Mastering Mathematics and Science','https://toolsformasteringmathandscience.vercel.app/science-history.html'],
yt1:['video','Place Value, Expanded Notation, Comparing and Rounding','Counting to Calculus on YouTube','https://www.youtube.com/watch?v=98Y9NazeWZA'],
yt3:['video','Multiplication and Division Made Clear','Counting to Calculus on YouTube','https://www.youtube.com/watch?v=EI5uyD37hNU'],
yt4:['video','Prime Factorization, GCF and LCM','Counting to Calculus on YouTube','https://www.youtube.com/watch?v=aApCQesRYrc'],
yt5:['video','Order of Operations and One-Step Equations','Counting to Calculus on YouTube','https://www.youtube.com/watch?v=zLB3pUyXkQU'],
// whole-school sites
ck:['book','Core Knowledge free curriculum downloads','Core Knowledge Foundation','https://www.coreknowledge.org/download-free-curriculum/'],
osm:['course','OpenSciEd middle school science','OpenSciEd','https://openscied.org/curriculum/middle-school/'],
osh:['course','OpenSciEd high school science','OpenSciEd','https://openscied.org/curriculum/high-school/'],
imm:['course','Illustrative Mathematics, Grades 6 to 8','Kendall Hunt','https://im.kendallhunt.com/MS/index.html'],
imh:['course','Illustrative Mathematics, Algebra 1 to Algebra 2','Kendall Hunt','https://im.kendallhunt.com/HS/index.html'],
nrich:['practice','NRICH rich problems for every age','University of Cambridge','https://nrich.maths.org/'],
isaac:['practice','Isaac Science problems','University of Cambridge','https://isaacscience.org/'],
imo:['practice','International Mathematical Olympiad problems','IMO','https://www.imo-official.org/problems/'],
bmo:['practice','British Mathematical Olympiad papers','UKMT','https://bmos.ukmt.org.uk/home/bmo.shtml'],
phet:['lab','PhET simulations','University of Colorado Boulder','https://phet.colorado.edu/'],
nasa:['lab','NASA learning resources','NASA','https://www.nasa.gov/learning-resources/'],
bio:['lab','BioInteractive films and data','HHMI','https://www.biointeractive.org/'],
nobel:['lab','Nobel Prize lessons and lectures','NobelPrize.org','https://www.nobelprize.org/educational/'],
mactutor:['read','MacTutor History of Mathematics','University of St Andrews','https://mathshistory.st-andrews.ac.uk/'],
cl:['course','CommonLit reading program','CommonLit','https://www.commonlit.org/'],
owl:['practice','Purdue Online Writing Lab','Purdue University','https://owl.purdue.edu/'],
avalon:['read','Avalon Project: documents in law and history','Yale Law School','https://avalon.law.yale.edu/'],
sep:['read','Stanford Encyclopedia of Philosophy','Stanford University','https://plato.stanford.edu/'],
cfpb:['course','Youth financial education','Consumer Financial Protection Bureau','https://www.consumerfinance.gov/consumer-tools/educator-tools/youth-financial-education/'],
scratch:['lab','Scratch','Scratch Foundation','https://scratch.mit.edu/'],
otl:['lab','Open Textbook Library','University of Minnesota','https://open.umn.edu/opentextbooks'],
quanta:['read','Quanta Magazine','Simons Foundation','https://www.quantamagazine.org/'],
arxiv:['read','arXiv: new research papers, free','Cornell University','https://arxiv.org/'],
geolib:['lab','Geosciences LibreTexts','LibreTexts','https://geo.libretexts.org/'],
englib:['lab','Engineering LibreTexts','LibreTexts','https://eng.libretexts.org/'],
soclib:['lab','Social Sciences LibreTexts','LibreTexts','https://socialsci.libretexts.org/'],
langlib:['lab','Language textbooks','Humanities LibreTexts','https://human.libretexts.org/Bookshelves/Languages'],
// arts
draw:['course','Drawabox: learn to draw from the first line','Drawabox','https://drawabox.com/'],
getty:['lab','Getty education','Getty Museum','https://www.getty.edu/education/'],
gettyb:['lab','Getty virtual library: free art books','Getty Publications','https://www.getty.edu/publications/virtuallibrary/'],
omt:['book','Open Music Theory','Open Music Theory','https://openmusictheory.github.io/'],
mutopia:['lab','Free sheet music','The Mutopia Project','https://www.mutopiaproject.org/'],
music:['course','Introduction to Western Music',M,ocw('21m-011-introduction-to-western-music-spring-2006')],
harm:['course','Harmony and Counterpoint I',M,ocw('21m-301-harmony-and-counterpoint-i-spring-2005')],
modart:['course','Modern Art and Mass Culture',M,ocw('4-602-modern-art-and-mass-culture-spring-2012')],
// languages
fi:['course','Français interactif','University of Texas at Austin','https://www.laits.utexas.edu/fi/'],
tex:['practice',"Tex's French Grammar",'University of Texas at Austin','https://www.laits.utexas.edu/tex/'],
dib:['course','Deutsch im Blick','University of Texas at Austin','https://coerll.utexas.edu/dib/'],
spe:['practice','Spanish Proficiency Exercises','University of Texas at Austin','https://www.laits.utexas.edu/spe/'],
coerll:['lab','Free language materials','COERLL, University of Texas at Austin','https://coerll.utexas.edu/'],
maru:['course','Marugoto Plus','Japan Foundation','https://marugotoweb.jp/en/'],
iro:['book','Irodori: Japanese for Life in Japan','Japan Foundation','https://www.irodori.jpf.go.jp/en/'],
dcc:['read','Latin and Greek texts with notes','Dickinson College Commentaries','https://dcc.dickinson.edu/'],
perseus:['read','Perseus Digital Library','Tufts University','https://www.perseus.tufts.edu/hopper/'],
caesar:['read','De Bello Gallico I–IV, Julius Caesar',G,gut(218)],
quijote:['course',"Cervantes' Don Quixote",Y,'https://oyc.yale.edu/spanish-and-portuguese/span-300'],
// original works
euclid:['read','The First Six Books of the Elements, Euclid',G,gut(21076)],
principia:['read','Principia, Isaac Newton (in Latin)',G,gut(28233)],principiae:['read','Principia, Isaac Newton (in English)',G,gut(76404)],opticks:['read','Opticks, Isaac Newton',G,gut(33504)],
candle:['read','The Chemical History of a Candle, Michael Faraday',G,gut(14474)],
darwin:['read','On the Origin of Species, Charles Darwin',G,gut(1228)],einstein:['read','Relativity, Albert Einstein',G,gut(30155)],
garden:['read','The Secret Garden, Frances Hodgson Burnett',G,gut(113)],sawyer:['read','The Adventures of Tom Sawyer, Mark Twain',G,gut(74)],
frank:['read','Frankenstein, Mary Shelley',G,gut(84)],pride:['read','Pride and Prejudice, Jane Austen',G,gut(1342)],
shake:['read','The Complete Works, William Shakespeare',G,gut(100)],hamlet:['read','Hamlet, William Shakespeare',G,gut(1524)],
odyssey:['read','The Odyssey, Homer',G,gut(1727)],moby:['read','Moby Dick, Herman Melville',G,gut(2701)],
swift:['read','A Modest Proposal, Jonathan Swift',G,gut(1080)],kafka:['read','Metamorphosis, Franz Kafka',G,gut(5200)],
douglass:['read','Narrative of the Life of Frederick Douglass',G,gut(23)],equiano:['read','The Interesting Narrative of Olaudah Equiano',G,gut(15399)],
dubois:['read','The Souls of Black Folk, W. E. B. Du Bois',G,gut(408)],
plato:['read','The Republic, Plato',G,gut(1497)],aristotle:['read','Nicomachean Ethics, Aristotle',G,gut(8438)],aurelius:['read','Meditations, Marcus Aurelius',G,gut(2680)],
smith:['read','The Wealth of Nations, Adam Smith',G,gut(3300)],fed:['read','The Federalist Papers',G,gut(1404)],
// university courses
c1:['course','Single Variable Calculus',M,ocw('18-01sc-single-variable-calculus-fall-2010')],c2:['course','Multivariable Calculus',M,ocw('18-02sc-multivariable-calculus-fall-2010')],
de:['course','Differential Equations',M,ocw('18-03sc-differential-equations-fall-2011')],la:['course','Linear Algebra',M,ocw('18-06sc-linear-algebra-fall-2011')],
ra:['course','Real Analysis',M,ocw('18-100a-real-analysis-fall-2020')],ab:['course','Algebra I (groups and linear maps)',M,ocw('18-701-algebra-i-fall-2010')],
topo:['course','Introduction to Topology',M,ocw('18-901-introduction-to-topology-fall-2004')],cx:['course','Complex Variables with Applications',M,ocw('18-04-complex-variables-with-applications-spring-2018')],
nt:['course','Theory of Numbers',M,ocw('18-781-theory-of-numbers-spring-2012')],prob:['course','Introduction to Probability',M,ocw('res-6-012-introduction-to-probability-spring-2018')],
mcs:['course','Mathematics for Computer Science',M,ocw('6-042j-mathematics-for-computer-science-fall-2010')],
py:['course','Introduction to Computer Science and Programming in Python',M,ocw('6-0001-introduction-to-computer-science-and-programming-in-python-fall-2016')],
algo:['course','Introduction to Algorithms',M,ocw('6-006-introduction-to-algorithms-spring-2020')],ai:['course','Artificial Intelligence',M,ocw('6-034-artificial-intelligence-fall-2010')],
ml:['course','Introduction to Machine Learning',M,ocw('6-036-introduction-to-machine-learning-fall-2020')],soft:['course','Software Construction',M,ocw('6-005-software-construction-spring-2016')],
circ:['course','Circuits and Electronics',M,ocw('6-002-circuits-and-electronics-spring-2007')],dyn:['course','Engineering Dynamics',M,ocw('2-003sc-engineering-dynamics-fall-2011')],
mat:['course','Introduction to Solid State Chemistry',M,ocw('3-091sc-introduction-to-solid-state-chemistry-fall-2010')],
cs50:['course','CS50: Introduction to Computer Science','Harvard University','https://cs50.harvard.edu/x/'],cs50p:['course','CS50: Programming with Python','Harvard University','https://cs50.harvard.edu/python/'],
cs50ai:['course','CS50: Artificial Intelligence with Python','Harvard University','https://cs50.harvard.edu/ai/'],cs50c:['course','CS50: Cybersecurity','Harvard University','https://cs50.harvard.edu/cybersecurity/'],
mech:['course','Classical Mechanics',M,ocw('8-01sc-classical-mechanics-fall-2016')],em:['course','Electricity and Magnetism',M,ocw('8-02-physics-ii-electricity-and-magnetism-spring-2007')],
waves:['course','Vibrations and Waves',M,ocw('8-03sc-physics-iii-vibrations-and-waves-fall-2016')],qm:['course','Quantum Physics I',M,ocw('8-04-quantum-physics-i-spring-2016')],
rel:['course','Relativity',M,ocw('8-033-relativity-fall-2006')],stat:['course','Statistical Physics I',M,ocw('8-044-statistical-physics-i-spring-2013')],
astro:['course','Frontiers and Controversies in Astrophysics',Y,'https://oyc.yale.edu/astronomy/astr-160'],
chem:['course','Principles of Chemical Science',M,ocw('5-111sc-principles-of-chemical-science-fall-2014')],och:['course','Organic Chemistry I',M,ocw('5-12-organic-chemistry-i-spring-2003')],
pch:['course','Thermodynamics and Kinetics',M,ocw('5-60-thermodynamics-kinetics-spring-2008')],bch:['course','Biological Chemistry I',M,ocw('5-07sc-biological-chemistry-i-fall-2013')],
bch2:['course','General Biochemistry',M,ocw('7-05-general-biochemistry-spring-2020')],mbio:['course','Fundamentals of Biology',M,ocw('7-01sc-fundamentals-of-biology-fall-2011')],
gen:['course','Genetics',M,ocw('7-03-genetics-fall-2004')],geo:['course','Introduction to Geology',M,ocw('12-001-introduction-to-geology-fall-2013')],
clim:['course','Global Warming Science',M,ocw('12-340-global-warming-science-spring-2012')],
psy:['course','Introduction to Psychology',M,ocw('9-00sc-introduction-to-psychology-fall-2011')],
micro:['course','Principles of Microeconomics',M,ocw('14-01sc-principles-of-microeconomics-fall-2011')],macro:['course','Principles of Macroeconomics',M,ocw('14-02-principles-of-macroeconomics-spring-2023')],
ecmt:['course','Econometrics',M,ocw('14-32-econometrics-spring-2007')],game:['course','Game Theory',Y,'https://oyc.yale.edu/economics/econ-159'],
core:['book','The Economy 2.0','CORE Econ','https://books.core-econ.org/the-economy/index.html'],
acct:['course','Financial and Managerial Accounting',M,ocw('15-501-introduction-to-financial-and-managerial-accounting-spring-2004')],fin:['course','Finance Theory I',M,ocw('15-401-finance-theory-i-fall-2008')],
pol:['course','Introduction to Political Philosophy',Y,'https://oyc.yale.edu/political-science/plsc-114'],amer:['course','Introduction to American Politics',M,ocw('17-20-introduction-to-american-politics-spring-2013')],
revo:['course','The American Revolution',Y,'https://oyc.yale.edu/history/hist-116'],civil:['course','The Civil War and Reconstruction Era',Y,'https://oyc.yale.edu/history/hist-119'],
euro:['course','European Civilization, 1648–1945',Y,'https://oyc.yale.edu/history/hist-202'],early:['course','The Early Middle Ages, 284–1000',Y,'https://oyc.yale.edu/history/hist-210'],
greek:['course','Introduction to Ancient Greek History',Y,'https://oyc.yale.edu/classics/clcv-205'],
lit:['course','Introduction to Theory of Literature',Y,'https://oyc.yale.edu/english/engl-300'],phil:['course','Problems of Philosophy',M,ocw('24-00-problems-of-philosophy-fall-2019')],
// more original works
bible:['read','The Bible (King James Version)',G,gut(10)],iliad:['read','The Iliad, Homer',G,gut(2199)],iliadm:['read','The Iliad, Homer',G,gut(2199)],plutarchm:['read',"Parallel Lives, Plutarch",G,gut(674)],
aesop:['read','The Aesop for Children, with pictures',G,gut(19994)],aesopm:['read',"Aesop's Fables",G,gut(11339)],garden25:['read',"A Child's Garden of Verses, Robert Louis Stevenson",G,gut(25609)],
augustine:['read','Confessions, Augustine',G,gut(3296)],beowulf:['read','Beowulf',G,gut(16328)],chaucer:['read','The Canterbury Tales, Geoffrey Chaucer',G,gut(2383)],pensees:['read','Pensées, Blaise Pascal',G,gut(18269)],
scarlet:['read','The Scarlet Letter, Nathaniel Hawthorne',G,gut(25344)],walden:['read','Walden, Henry David Thoreau',G,gut(205)],huck:['read','Adventures of Huckleberry Finn, Mark Twain',G,gut(76)],washington:['read','Up from Slavery, Booker T. Washington',G,gut(2376)],
orthodoxy:['read','Orthodoxy, G. K. Chesterton',G,gut(130)],everlasting:['read','The Everlasting Man, G. K. Chesterton',G,gut(65688)],
tns:['read','Dialogues Concerning Two New Sciences, Galileo Galilei','Internet Archive','https://archive.org/details/dialoguesconcern00galiuoft'],
eulerarch:['read',"The Euler Archive: Euler's collected writings",'University of the Pacific','https://scholarlycommons.pacific.edu/euler/'],
librivox:['read','LibriVox: free audiobooks of classic books','LibriVox','https://librivox.org/'],
// history sources
fanc:['read','Ancient History Sourcebook','Fordham University','https://sourcebooks.fordham.edu/ancient/asbook.asp'],fmed:['read','Medieval Sourcebook','Fordham University','https://sourcebooks.fordham.edu/sbook.asp'],
fisl:['read','Islamic History Sourcebook','Fordham University','https://sourcebooks.fordham.edu/islam/islamsbook.asp'],fmod:['read','Modern History Sourcebook','Fordham University','https://sourcebooks.fordham.edu/mod/modsbook.asp'],
hstate:['read','Milestones in U.S. foreign relations','Office of the Historian','https://history.state.gov/milestones'],ckhist:['book','History and geography books for children','Core Knowledge Foundation','https://www.coreknowledge.org/history-geography/'],
// great thinkers of our time
lennox:['video','John Lennox: talks, debates and books','JohnLennox.org','https://johnlennox.org/videos/'],lennoxb:['video','The Best of John Lennox: a free film series','JohnLennox.org','https://johnlennox.org/the-best-of-john-lennox/'],
lennox1:['video','Why this Oxford mathematician is confident God exists','JohnLennox.org','https://johnlennox.org/video/why-this-oxford-mathematician-is-confident-god-exists/'],lennox2:['video','God, science and black holes, with Heino Falcke','JohnLennox.org','https://johnlennox.org/video/god-science-and-black-holes-professors-john-lennox-and-heino-falcke/'],
lennox3:['video','God: fact or fiction?','JohnLennox.org','https://johnlennox.org/video/god-fact-or-fiction/'],lennoxw:['video','Pascal Lectures by John Lennox','University of Waterloo','https://uwaterloo.ca/pascal-lectures/previous-pascal-lectures/john-lennox-2015'],
rf:['read','Reasonable Faith, William Lane Craig','Reasonable Faith','https://www.reasonablefaith.org/'],cslewis:['read','C. S. Lewis Institute: articles and study guides','C. S. Lewis Institute','https://www.cslewisinstitute.org/'],
sowell1:['video','Thomas Sowell: my life','Hoover Institution','https://www.hoover.org/research/thomas-sowell-my-life'],sowell2:['read','The Thomas Sowell legacy page','Hoover Institution','https://www.hoover.org/thomas-sowell-legacy'],
sowell3:['video','Thomas Sowell brings the world into focus through an economics lens','Hoover Institution','https://www.hoover.org/research/thomas-sowell-brings-world-focus-through-economics-lens'],sowell4:['video','Facts against rhetoric: capitalism, culture and tariffs','Hoover Institution','https://www.hoover.org/research/thomas-sowell-facts-against-rhetoric-capitalism-culture-and-yes-tariffs'],
// for parents of young children
ies18:['read','Teaching math to young children: a research guide','Institute of Education Sciences','https://ies.ed.gov/ncee/wwc/PracticeGuide/18'],ies21:['read','Foundational skills for reading, Kindergarten to Grade 3','Institute of Education Sciences','https://ies.ed.gov/ncee/wwc/PracticeGuide/21'],
ies16:['read','Improving problem solving, Grades 4 to 8','Institute of Education Sciences','https://ies.ed.gov/ncee/wwc/PracticeGuide/16'],rrp:['course','Reading 101: a guide for parents','Reading Rockets','https://www.readingrockets.org/reading-101-guide-parents'],
rrd:['read','Helping all readers','Reading Rockets','https://www.readingrockets.org/helping-all-readers'],bedtime:['practice','Bedtime Math: a playful problem a day','Bedtime Math','https://bedtimemath.org/'],starfall:['practice','Starfall: letters, sounds and first books','Starfall','https://www.starfall.com/'],
ufl:['practice','Phonics lesson toolbox','University of Florida','https://ufli.education.ufl.edu/foundations/toolbox/'],story:['read','StoryWeaver: free storybooks in many languages','Pratham Books','https://storyweaver.org.in/'],child:['read','Unite for Literacy: free picture books with narration','Unite for Literacy','https://www.uniteforliteracy.com/'],
lv:['read','LibriVox: free audiobooks','LibriVox','https://librivox.org/'],ccm:['read','Math standards, Kindergarten to Grade 4','Common Core State Standards','https://www.corestandards.org/Math/'],ose:['course','OpenSciEd elementary science','OpenSciEd','https://openscied.org/curriculum/elementary-school/'],pbs:['read','PBS Kids for Parents','PBS','https://www.pbs.org/parents'],
// SAT and ACT
satp:['practice','Official SAT practice','College Board','https://satsuite.collegeboard.org/practice'],bluebook:['practice','Bluebook: full SAT practice tests on screen','College Board','https://bluebook.collegeboard.org/'],khan:['course','Official digital SAT prep','Khan Academy','https://www.khanacademy.org/digital-sat'],
actfree:['practice','Free official ACT practice tests','ACT','https://www.act.org/content/act/en/products-and-services/the-act/test-preparation/free-act-test-prep.html'],actprep:['book','Preparing for the ACT (free official guide)','ACT','https://www.act.org/content/dam/act/unsecured/documents/Preparing-for-the-ACT.pdf']
};
const COURSES=`
parent-education|Parent Education: Preschool to Grade 4|par|0-4|think|mind,stories|For parents: how to give your child a solid foundation, so they arrive at Grade 5 ready.|rrp ies21 ies18 ies16 ck bedtime starfall ufl child story aesop garden25 ose ccm lv guide yt1 yt3 pbs
math-5|Grade 5 Math|ms|5|math|puzzles,money|Whole numbers, fractions, decimals, time and money, with reasons behind every rule.|w:1,2,3,4,35 a7 a8 a10 yt1 yt3 yt4 nrich guide
math-6|Grade 6 Math|ms|6|math|puzzles,money|Percent, ratio, negative numbers and the first look at data.|w:1,2,5,7,26 a8 a7 yt4 yt5 imm nrich
math-7|Grade 7 Math|ms|7|math|puzzles,money|Integers, exponents, expressions, shapes and chance.|w:5,7,9,10,25,31 a1 a2 os:prealgebra-2e imm nrich
prealgebra|Grade 8 Math and Pre-Algebra|ms|7-8|math|puzzles|Close every gap before algebra: equations, inequalities, graphs and the Pythagorean theorem.|w:2,9,10,11,28,31 a1 a2 a6 yt5 os:prealgebra-2e imm nrich
science-5|Grade 5 Science|ms|5|sci|nature,space,body|Matter, living things, Earth and the sky, learned by watching and testing.|ck phet shist nasa
science-6|Grade 6 Science|ms|6|sci|nature,space|Light, heat, weather and cells, starting from things you can see.|osm phet shist
science-7|Grade 7 Science|ms|7|sci|body,nature|Chemical reactions, the body and ecosystems.|osm phet candle
science-8|Grade 8 Science|ms|8|sci|space,nature|Forces, sound, genetics and the solar system.|osm phet nasa
english-5|Grade 5 Reading and Writing|ms|5|eng|stories|Read whole books, then write about them clearly.|ck cl garden
english-6|Grade 6 English|ms|6|eng|stories|Stories, poems and well-built paragraphs.|cl sawyer
english-7|Grade 7 English|ms|7|eng|stories|Close reading, argument and the first real essays.|cl owl sawyer
english-8|Grade 8 English|ms|8|eng|stories|Longer essays, speeches and classic novels.|cl owl douglass
history-5|Grade 5 History: The Ancient World|ms|5|hist|past,cultures|Mesopotamia, Egypt, Israel, Africa, Greece and Rome: the first turn of the four-year cycle.|ckhist ck fanc iliadm mhist
history-6|Grade 6 History: The Middle Ages|ms|6|hist|past,cultures|Monks, caliphs, knights, Mali, the Mongols and the first universities.|ckhist ck fmed beowulf mhist
history-7|Grade 7 History: The Early Modern World|ms|7|hist|past,law|Renaissance, Reformation, voyages, Newton and the age of revolutions.|ckhist ck fmod equiano shist
history-8|Grade 8 History: The Modern World|ms|8|hist|past,law|Factories, empires, two world wars, independence, civil rights and our own time.|ckhist ck fmod avalon douglass
history-cycle|The Four-Year History Cycle|ms|5-12|hist|past,cultures|Our plan for history: ancient, medieval, early modern and modern in Grades 5 to 8, then again and deeper in Grades 9 to 12.|ckhist os:world-history-volume-1 os:world-history-volume-2 fanc fmed fisl fmod avalon hstate mactutor
coding-ms|First Coding|ms|5-8|comp|ai,build|Make games and animations, then move into Python.|scratch cs50p
art-ms|Drawing and Looking|ms|5-8|art|art|Train your hand and your eye. Scientists have always drawn.|draw getty
music-ms|Reading Music|ms|5-8|art|art|Rhythm, pitch and notation, with free sheet music to play.|omt mutopia
spanish-ms|First Spanish|ms|5-8|lang|cultures|Speak and listen from the first week.|spe langlib coerll
mathhist|Math History and Study Skills|ms|5-12|math|past,puzzles|The people who made mathematics, the problems they faced, and how to study.|w:40 mhist mactutor euclid
algebra-1|Algebra 1|hs|8-9|math|puzzles,money|Equations, lines, systems, exponents and quadratics.|w:9,10,11,12,13 a3 a4 os:algebra-1 os:elementary-algebra-2e imh
geometry|Geometry|hs|9-10|math|puzzles,build|Shapes, proof, circles and measurement, back to Euclid himself.|w:28,29,30,31,32,33,34,37,38 a5 a11 euclid imh
algebra-2|Algebra 2|hs|10-11|math|puzzles|Polynomials, logarithms, complex numbers and sequences.|w:13,14,15,16,18,19 a3 a4 a9 a13 os:intermediate-algebra-2e imh
precalculus|Precalculus and Trigonometry|hs|11-12|math|puzzles,build|Functions, trigonometry, vectors and matrices: the last bridge.|w:12,16,17,19,20,28,36 a5 a14 os:precalculus-2e os:algebra-and-trigonometry-2e
statistics|Statistics|hs|10-12|math|money,mind,ai|Read data honestly and reason about chance.|w:24,25,26,27,51,52 a21 os:statistics
calculus|Calculus|hs|11-12|math|puzzles,space,build|How things change, and how small pieces add up.|w:41,42,43,44 a15 os:calculus-volume-1 c1
contest|Problem Solving and Olympiad Math|hs|8-12|math|puzzles|Hard problems with no recipe. The training ground of many Fields medalists.|w:21,23,24,34 nrich bmo imo nt
finance-hs|Personal Finance|hs|9-12|bus|money|Saving, interest, debt, tax and how to not get fooled.|w:7 cfpb
biology|Biology|hs|9-10|sci|body,nature|Cells, genes, evolution and ecosystems.|os:concepts-biology osh bio darwin
chemistry|Chemistry|hs|10-11|sci|body,build|Atoms, bonds, reactions and energy.|a23 a25 osh phet candle
physics|Physics|hs|11-12|sci|space,build|Motion, forces, electricity, light and waves.|w:53,54,55 a22 a12 os:physics osh isaac phet
earth-space|Earth and Space Science|hs|9-12|sci|space,nature|Rocks, oceans, climate, stars and galaxies.|os:astronomy-2e nasa geolib
english-9|English 9|hs|9|eng|stories|Epic, drama and the paragraph that proves its point.|cl odyssey owl
english-10|English 10: World Literature|hs|10|eng|stories,cultures|Voices from many countries, compared.|cl equiano kafka owl
english-11|English 11: American Literature|hs|11|eng|stories,past|American voices from Douglass to Du Bois.|cl douglass dubois moby os:writing-guide
english-12|English 12: British Literature|hs|12|eng|stories|Shakespeare, Austen, Shelley and the research paper.|hamlet pride frank os:writing-guide
history-9|Grade 9 History: The Ancient World|hs|9|hist|past,cultures|The second turn of the cycle: Thucydides, Plato, Scripture and Rome in their own words.|os:world-history-volume-1 greek fanc bible perseus
history-10|Grade 10 History: The Middle Ages|hs|10|hist|past,cultures|Augustine to Chaucer, Baghdad to Timbuktu, through the sources.|os:world-history-volume-1 early fmed fisl augustine chaucer
history-11|Grade 11 History: The Early Modern World|hs|11|hist|past,law|Reformation, science, slavery, constitutions and revolutions, argued from evidence.|os:world-history-volume-2 os:us-history euro fmod fed equiano
history-12|Grade 12 History: The Modern World|hs|12|hist|past,law|Industry, empire, world wars, independence and the world you are inheriting.|os:world-history-volume-2 os:us-history civil avalon hstate douglass
world-history|World History|hs|9-10|hist|past,cultures|From first cities to the present, on every continent.|os:world-history-volume-1 os:world-history-volume-2 avalon
us-history|U.S. History|hs|10-11|hist|past,law|From first peoples to today, using original documents.|os:us-history avalon douglass
government|Government and Civics|hs|11-12|hist|law|How power is shared, checked and changed.|os:american-government-4e fed avalon
economics|Economics|hs|11-12|bus|money|Choices, markets and nations.|a24 os:principles-economics-3e core smith
geography|World Geography|hs|9-10|hist|cultures,nature|Where people live, why there, and what it does to the land.|geolib soclib
cs-hs|Computer Science with Python|hs|9-12|comp|ai,build|Think in steps, write programs, find your own mistakes.|os:introduction-python-programming cs50p py
ai-hs|How AI Works|hs|10-12|comp|ai|The mathematics inside machine learning, worked by hand first.|w:56,57,58,59 cs50ai os:introduction-computer-science
philosophy-hs|Philosophy and Logic|hs|9-12|think|mind,puzzles|How to argue well, and questions worth a lifetime.|w:34 os:introduction-philosophy plato aurelius
spanish|Spanish 1–4|hs|9-12|lang|cultures|From greetings to reading short stories.|spe langlib coerll
french|French 1–4|hs|9-12|lang|cultures|Video-led lessons and a grammar you'll enjoy.|fi tex
german|German 1–4|hs|9-12|lang|cultures|Everyday German through interviews and film.|dib
japanese|Japanese 1–4|hs|9-12|lang|cultures|Conversation, kana and kanji.|maru iro
chinese|Chinese 1–4|hs|9-12|lang|cultures|Tones, characters and conversation.|langlib coerll
latin|Latin 1–4|hs|9-12|lang|cultures,past|The language Newton and Euler wrote in.|dcc caesar perseus principia
art-hs|Art and Design|hs|9-12|art|art|Drawing, design and learning from the masters.|draw getty gettyb
music-hs|Music Theory and Listening|hs|9-12|art|art|How music is built, and how to hear it.|omt mutopia music
research-hs|Research and Inquiry|hs|10-12|think|mind,puzzles|Ask a question nobody has handed you, then answer it properly.|owl os:preparing-for-college-success quanta nobel
`+
`sat|SAT Prep|test|10-12|think|mind,puzzles|Reading, writing and math on the digital SAT, topic by topic.|bluebook satp khan owl cl w:5,10,11,12,13,15,16,25,26,28,29,32,33 a3 a5 os:college-algebra-2e
act|ACT Prep|test|10-12|think|mind,puzzles|English, math and reading, with science and writing if you choose them.|actprep actfree owl cl w:2,5,9,10,11,12,13,15,17,24,25,28,29,32,33 a3 a5 os:college-algebra-2e os:precalculus-2e
ap-2-d-art-and-design|AP 2-D Art and Design|ap|10-12|art|art|Build a portfolio of design, photography or collage around one inquiry.|x draw getty
ap-3-d-art-and-design|AP 3-D Art and Design|ap|10-12|art|art,build|A portfolio of sculpture, ceramics or models around one inquiry.|x getty gettyb
ap-drawing|AP Drawing|ap|10-12|art|art|A portfolio of drawing and painting around one inquiry.|x draw getty
ap-art-history|AP Art History|ap|10-12|art|art,past,cultures|Art and architecture across the world and across time.|x gettyb getty modart
ap-music-theory|AP Music Theory|ap|10-12|art|art|Hear it, write it, explain it.|x omt harm mutopia
ap-english-language-and-composition|AP English Language and Composition|ap|11-12|eng|stories,law|How writers persuade, and how to do it yourself.|x os:writing-guide owl swift douglass
ap-english-literature-and-composition|AP English Literature and Composition|ap|11-12|eng|stories|Fiction, poetry and drama read closely.|x hamlet pride frank os:writing-guide
ap-african-american-studies|AP African American Studies|ap|10-12|hist|past,cultures|From African kingdoms to the present day.|x equiano douglass dubois
ap-comparative-government-and-politics|AP Comparative Government and Politics|ap|10-12|hist|law,cultures|Compare how countries, Nigeria among them, are governed.|x os:introduction-political-science
ap-european-history|AP European History|ap|10-12|hist|past|From the Renaissance to now.|x euro os:world-history-volume-2 avalon
ap-human-geography|AP Human Geography|ap|9-12|hist|cultures,nature|People, places, cities and farming.|x geolib soclib os:introduction-sociology-3e os:introduction-anthropology
ap-macroeconomics|AP Macroeconomics|ap|10-12|bus|money|Growth, jobs, prices and policy.|x os:principles-macroeconomics-3e a24 macro
ap-microeconomics|AP Microeconomics|ap|10-12|bus|money|How people and firms choose.|x os:principles-microeconomics-3e a24 micro
ap-psychology|AP Psychology|ap|10-12|hist|mind,body|The science of mind and behavior.|x os:psychology-2e psy
ap-united-states-government-and-politics|AP U.S. Government and Politics|ap|10-12|hist|law|The Constitution, courts, elections and rights.|x os:american-government-4e fed amer
ap-united-states-history|AP U.S. History|ap|10-12|hist|past,law|Argue from evidence across five centuries.|x os:us-history revo civil avalon
ap-world-history-modern|AP World History: Modern|ap|9-12|hist|past,cultures|The world since about 1200.|x os:world-history-volume-1 os:world-history-volume-2
ap-calculus-ab|AP Calculus AB|ap|11-12|math|puzzles,build|Limits, derivatives and integrals.|x w:41,42,43,44,48 a15 os:calculus-volume-1 c1
ap-calculus-bc|AP Calculus BC|ap|11-12|math|puzzles,build|All of AB, plus series, parametric and polar curves.|x w:41,42,43,44,45,46,47,48 a15 a16 os:calculus-volume-1 os:calculus-volume-2 c1
ap-computer-science-a|AP Computer Science A|ap|10-12|comp|ai,build|Program in Java, one well-tested method at a time.|x cs50 soft
ap-computer-science-principles|AP Computer Science Principles|ap|9-12|comp|ai|The big ideas of computing, and an app of your own.|x os:introduction-computer-science cs50 scratch
ap-precalculus|AP Precalculus|ap|10-12|math|puzzles|Functions of every kind, modeled and analyzed.|x w:12,13,14,16,19,28,36 a5 a14 os:precalculus-2e
ap-statistics|AP Statistics|ap|10-12|math|money,mind,ai|Collect, explore, model and infer.|x w:24,25,27,51,52 a21 os:statistics os:introductory-statistics-2e
ap-biology|AP Biology|ap|10-12|sci|body,nature|Evolution, energy, information and systems.|x os:biology-ap-courses-2e bio mbio
ap-chemistry|AP Chemistry|ap|10-12|sci|body,build|Structure, reactions, rates and equilibrium.|x os:chemistry-2e a23 chem phet
ap-environmental-science|AP Environmental Science|ap|9-12|sci|nature|Ecosystems, energy, pollution and climate.|x geolib clim bio
ap-physics-1-algebra-based|AP Physics 1|ap|10-12|sci|space,build|Forces, energy, momentum, rotation and fluids.|x w:53,54,55 os:college-physics-ap-courses-2e a22 phet isaac
ap-physics-2-algebra-based|AP Physics 2|ap|11-12|sci|space,build|Heat, electricity, light and modern physics.|x os:college-physics-ap-courses-2e a22 phet
ap-physics-c-electricity-and-magnetism|AP Physics C: Electricity and Magnetism|ap|12|sci|space,build|Maxwell's subject, with calculus.|x os:university-physics-volume-2 em
ap-physics-c-mechanics|AP Physics C: Mechanics|ap|11-12|sci|space,build|Newton's subject, with calculus.|x w:53,54,55,49 os:university-physics-volume-1 mech
ap-chinese-language-and-culture|AP Chinese Language and Culture|ap|11-12|lang|cultures|Listen, speak, read and write in Mandarin.|x langlib coerll
ap-french-language-and-culture|AP French Language and Culture|ap|11-12|lang|cultures|Real texts, real conversations.|x fi tex
ap-german-language-and-culture|AP German Language and Culture|ap|11-12|lang|cultures|German for study and life.|x dib
ap-italian-language-and-culture|AP Italian Language and Culture|ap|11-12|lang|cultures|Italian through its culture.|x langlib
ap-japanese-language-and-culture|AP Japanese Language and Culture|ap|11-12|lang|cultures|Read, write and speak with confidence.|x maru iro
ap-latin|AP Latin|ap|11-12|lang|cultures,past|Read Roman authors in their own words.|x dcc perseus caesar
ap-spanish-language-and-culture|AP Spanish Language and Culture|ap|11-12|lang|cultures|Use Spanish for real purposes.|x spe langlib
ap-spanish-literature-and-culture|AP Spanish Literature and Culture|ap|11-12|lang|cultures,stories|From medieval tales to modern voices.|x quijote spe
ap-seminar|AP Seminar|ap|10-12|think|mind,law|Take a problem apart from many sides, then argue your case.|x owl sep
ap-research|AP Research|ap|11-12|think|mind,puzzles|A year-long question of your own.|x owl arxiv quanta
ap-business-personal-finance|AP Business with Personal Finance|ap|10-12|bus|money|Run a business on paper, and your own money for real.|x os:introduction-business-2e os:entrepreneurship cfpb w:7
ap-cybersecurity|AP Cybersecurity|ap|10-12|comp|ai,law|Protect data, devices and people.|x cs50c
american-government|CLEP American Government|clep|10-13|hist|law|One semester of U.S. government.|x os:american-government-4e amer
history-of-the-us-1|CLEP History of the United States I|clep|10-13|hist|past|Early colonization to 1877.|x os:us-history revo civil
history-of-the-us-2|CLEP History of the United States II|clep|10-13|hist|past|1865 to the present.|x os:us-history
human-growth-development|CLEP Human Growth and Development|clep|10-13|hist|mind,body|How people change from birth to old age.|x os:lifespan-development
introduction-educational-psychology|CLEP Introduction to Educational Psychology|clep|11-13|hist|mind|How people learn, and how to teach them.|x os:psychology-2e
introductory-psychology|CLEP Introductory Psychology|clep|10-13|hist|mind,body|A first college course in psychology.|x os:psychology-2e psy
introductory-sociology|CLEP Introductory Sociology|clep|10-13|hist|mind,cultures|Groups, institutions and change.|x os:introduction-sociology-3e
principles-macroeconomics|CLEP Principles of Macroeconomics|clep|10-13|bus|money|National economies.|x os:principles-macroeconomics-3e macro a24
principles-microeconomics|CLEP Principles of Microeconomics|clep|10-13|bus|money|Markets, firms and households.|x os:principles-microeconomics-3e micro a24
social-sciences-history|CLEP Social Sciences and History|clep|11-13|hist|past,law|A broad survey across the social sciences.|x os:world-history-volume-2 os:us-history os:principles-economics-3e
western-civilization-1|CLEP Western Civilization I|clep|10-13|hist|past|Ancient Near East to 1648.|x greek early os:world-history-volume-1
western-civilization-2|CLEP Western Civilization II|clep|10-13|hist|past|1648 to the present.|x euro os:world-history-volume-2
american-literature|CLEP American Literature|clep|11-13|eng|stories|American writing from the colonies on.|x moby douglass dubois
analyzing-interpreting-literature|CLEP Analyzing and Interpreting Literature|clep|11-13|eng|stories|Read a passage well, whoever wrote it.|x hamlet pride moby os:writing-guide
college-composition|CLEP College Composition|clep|11-13|eng|stories|First-year college writing.|x os:writing-guide owl
college-composition-modular|CLEP College Composition Modular|clep|11-13|eng|stories|College writing skills, with the essay set by your college.|x os:writing-guide owl
english-literature|CLEP English Literature|clep|11-13|eng|stories|British writing from its beginnings.|x shake pride frank
humanities|CLEP Humanities|clep|11-13|art|art,stories|Literature, art and music in one survey.|x music gettyb odyssey os:introduction-philosophy
clep-biology|CLEP Biology|clep|10-13|sci|body,nature|A year of general biology.|x os:biology-2e mbio
clep-calculus|CLEP Calculus|clep|11-13|math|puzzles,build|A semester of calculus.|x w:41,42,43,44 a15 os:calculus-volume-1 c1
clep-chemistry|CLEP Chemistry|clep|11-13|sci|body,build|A year of general chemistry.|x os:chemistry-2e a23 chem
college-algebra|CLEP College Algebra|clep|10-13|math|puzzles|A semester of college algebra.|x w:10,11,12,13,15,16,18 a3 a13 os:college-algebra-2e
college-mathematics|CLEP College Mathematics|clep|10-13|math|money,puzzles|Math for students who won't major in it.|x w:7,21,24,25,34 os:contemporary-mathematics
natural-sciences|CLEP Natural Sciences|clep|10-13|sci|nature,space,body|A survey of biology and physical science.|x os:concepts-biology os:physics os:astronomy-2e
clep-precalculus|CLEP Precalculus|clep|11-13|math|puzzles|Functions and trigonometry before calculus.|x w:12,16,28 a14 os:precalculus-2e
financial-accounting|CLEP Financial Accounting|clep|11-13|bus|money|Read and prepare the books.|x os:principles-financial-accounting acct
information-systems|CLEP Information Systems|clep|11-13|comp|ai,money|How organizations use technology.|x os:foundations-information-systems
introductory-business-law|CLEP Introductory Business Law|clep|11-13|bus|law,money|Contracts and the law of business.|x os:business-law-i-essentials-2e
principles-management|CLEP Principles of Management|clep|11-13|bus|money,mind|Plan, organize and lead.|x os:principles-management
principles-marketing|CLEP Principles of Marketing|clep|11-13|bus|money,mind|Know the customer, then serve them.|x os:principles-marketing
french-language|CLEP French Language|clep|10-13|lang|cultures|Listening and reading.|x fi tex
german-language|CLEP German Language|clep|10-13|lang|cultures|Listening and reading.|x dib
spanish-language|CLEP Spanish Language|clep|10-13|lang|cultures|Listening and reading.|x spe langlib
spanish-with-writing|CLEP Spanish with Writing|clep|10-13|lang|cultures|Listening, reading and writing.|x spe langlib
`+
`calc-1|Calculus I|col|13|math|puzzles,build|Limits, derivatives and the first integrals.|w:41,42,43,44 a15 os:calculus-volume-1 c1
calc-2|Calculus II|col|13|math|puzzles,build|Integration techniques and infinite series.|w:45,46,47 a16 os:calculus-volume-2 c1
calc-3|Multivariable Calculus|col|13-14|math|puzzles,space,build|Calculus in space.|w:50 a17 os:calculus-volume-3 c2
linear-algebra|Linear Algebra|col|13-14|math|ai,puzzles|Vectors and matrices, the language of data and quantum physics.|w:17,36,50,56 a19 la
diff-eq|Differential Equations|col|14|math|build,space|The equations of change.|w:48,49 a18 de
discrete|Discrete Mathematics|col|13-14|math|ai,puzzles|Logic, counting and proof for computing.|w:6,21,22,24,34 a20 mcs
probability|Probability|col|14|math|ai,money|Reasoning when you can't be sure.|w:24,51,58 prob
stats-col|Statistics|col|13|math|money,mind,ai|From samples to sound conclusions.|w:25,51,52 a21 os:introductory-statistics-2e
real-analysis|Real Analysis|col|15|math|puzzles|Why calculus works, proved.|ra
abstract-algebra|Abstract Algebra|col|15|math|puzzles|Groups, rings and symmetry.|w:21 ab
number-theory|Number Theory|col|14-15|math|puzzles|Primes and the oldest unsolved questions.|w:1,23 nt
complex-analysis|Complex Analysis|col|15|math|puzzles,space|Calculus with imaginary numbers, on the way to the Riemann hypothesis.|w:19 cx
topology|Topology|col|16|math|puzzles|Shape without measurement.|topo
physics-1|University Physics I: Mechanics|col|13|sci|space,build|Motion, energy, momentum and gravity.|w:53,54,55 os:university-physics-volume-1 mech a22
physics-2|University Physics II: Electricity and Magnetism|col|13-14|sci|space,build|Fields, circuits and light.|os:university-physics-volume-2 em
physics-3|University Physics III: Waves and Modern Physics|col|14|sci|space|Optics, waves and the quantum world.|os:university-physics-volume-3 waves opticks
quantum|Quantum Physics|col|15|sci|space,puzzles|Nature at its smallest.|qm
relativity|Relativity|col|14-15|sci|space|Space and time, in Einstein's own words and in full mathematics.|rel einstein
stat-phys|Statistical Physics|col|15|sci|space,puzzles|How heat and order come from countless atoms.|stat
astronomy|Astronomy and Astrophysics|col|13-14|sci|space|Planets, stars, galaxies and black holes.|os:astronomy-2e astro nasa
gen-chem|General Chemistry|col|13|sci|body,build|The first year of college chemistry.|os:chemistry-2e os:chemistry-atoms-first-2e chem a23
organic|Organic Chemistry|col|14|sci|body|The chemistry of carbon and of medicines.|os:organic-chemistry och
physical-chem|Physical Chemistry|col|15|sci|build,puzzles|Energy, rates and equilibrium with calculus.|pch
biochem|Biochemistry|col|15|sci|body|The chemistry of living cells.|bch bch2
gen-bio|General Biology|col|13|sci|body,nature|Molecules to ecosystems.|os:biology-2e mbio bio
genetics|Genetics|col|14-15|sci|body|How traits travel and genes work.|gen
microbiology|Microbiology|col|14|sci|body|Bacteria, viruses and immunity.|os:microbiology
anatomy|Anatomy and Physiology|col|13-14|sci|body|Every system of the human body.|os:anatomy-and-physiology-2e
neuro|Neuroscience|col|14-15|sci|body,mind|How a brain makes a mind.|os:introduction-behavioral-neuroscience
geology|Geology|col|13|sci|nature|Read the story in the rocks.|geo geolib
climate|Climate Science|col|14-15|sci|nature|What drives climate, with the physics.|clim geolib
nursing|Nursing Foundations|col|13-16|sci|body|Care, skills, medicines and mental health.|os:fundamentals-nursing os:clinical-nursing-skills os:pharmacology os:medical-surgical-nursing os:nutrition os:population-health os:psychiatric-mental-health os:maternal-newborn-nursing
cs-1|Computer Science I|col|13|comp|ai,build|The famous first course.|cs50 py os:introduction-computer-science
algorithms|Algorithms|col|14|comp|ai,puzzles|Solve it, then solve it faster.|algo
software|Software Engineering|col|14-15|comp|ai,build|Code that is safe, clear and ready for change.|soft
ai-col|Artificial Intelligence|col|15|comp|ai|Search, reasoning and learning machines.|ai cs50ai
machine-learning|Machine Learning|col|15|comp|ai|Teach a machine from data, and measure its mistakes.|w:56,57,58,59 ml
data-science|Data Science|col|14|comp|ai,money|From messy data to a decision.|os:principles-data-science
circuits|Circuits and Electronics|col|14|comp|build|From resistors to amplifiers.|circ
dynamics|Engineering Dynamics|col|14|comp|build,space|How machines move.|dyn
materials|Materials Science|col|13-14|comp|build|Why steel bends and glass breaks.|mat
engineering|Engineering Survey|col|13-16|comp|build|Open textbooks across the engineering fields.|englib os:additive-manufacturing-essentials
micro-col|Microeconomics|col|13|bus|money|Choice under scarcity.|os:principles-microeconomics-3e micro core
macro-col|Macroeconomics|col|13|bus|money|Growth, inflation and policy.|os:principles-macroeconomics-3e macro core
econometrics|Econometrics|col|15|bus|money,ai|Test economic ideas against data.|ecmt
game-theory|Game Theory|col|14|bus|money,puzzles,mind|Strategy, from penalty kicks to treaties.|game
accounting|Accounting|col|13-14|bus|money|Financial and managerial accounting.|os:principles-financial-accounting os:principles-managerial-accounting acct
finance|Finance|col|14-15|bus|money|What money is worth over time and under risk.|os:principles-finance-2e fin
entrepreneurship|Entrepreneurship|col|13-16|bus|money,build|Turn an idea into something people need.|os:entrepreneurship os:introduction-business-2e os:introduction-intellectual-property
management|Management and Leadership|col|14-15|bus|money,mind|Lead people well.|os:principles-management os:organizational-behavior os:business-ethics
writing|College Writing|col|13|eng|stories|Write to think, then rewrite to be understood.|os:writing-guide owl
great-books|The Great Books of Western Civilization|hs|9-16|eng|stories,past,mind|Homer to Einstein: the books that made the West, free to read, in order.|librivox iliad odyssey bible plato augustine hamlet pensees moby greek early
math-classics|Classics of Mathematics|hs|9-16|math|past,puzzles|Euclid, al-Khwarizmi, Euler, Newton and Gauss in their own words, and the lives behind the ideas.|mactutor mhist eulerarch euclid principiae
science-classics|Classics of Science|hs|9-16|sci|past,space,body|Galileo, Harvey, Newton, Faraday, Mendel, Curie and Einstein in their own words.|shist nobel principiae opticks candle darwin einstein
lennox|John Lennox: Science, Reason and Faith|hs|10-16|think|mind,space|An Oxford mathematician on why science and faith in God belong together.|lennoxb lennox lennox1 lennox2 lennox3 lennoxw rf cslewis orthodoxy pensees
sowell|Thomas Sowell: Evidence and Economics|hs|10-16|bus|money,mind,law|Prices, knowledge, culture and schools, tested against the facts.|sowell1 sowell2 sowell3 sowell4 os:principles-economics-3e smith
shakespeare|Shakespeare|col|14|eng|stories|The plays themselves.|shake hamlet
classics|Greece and Rome|col|13-14|hist|past,cultures|History and literature of the ancient world.|greek odyssey perseus dcc
world-hist-col|World Civilizations|col|13|hist|past,cultures|A year of world history.|os:world-history-volume-1 os:world-history-volume-2
polisci|Political Science|col|13|hist|law|Power, institutions and nations.|os:introduction-political-science amer
polphil|Political Philosophy|col|14|think|law,mind|Plato to the modern age: who should rule, and why?|pol plato fed
philosophy|Philosophy|col|13|think|mind,puzzles|The problems that never go away.|phil os:introduction-philosophy sep aristotle
psychology|Psychology|col|13|hist|mind,body|Mind and behavior, tested.|os:psychology-2e psy
sociology|Sociology|col|13|hist|mind,cultures|How societies hold together.|os:introduction-sociology-3e
anthropology|Anthropology|col|13|hist|cultures,past|Humanity in all its variety.|os:introduction-anthropology
music-col|Music Theory and History|col|13-14|art|art|Harmony, counterpoint and the repertoire.|harm music omt
art-hist-col|Modern Art History|col|14|art|art,past|Art since the camera.|modart gettyb
success|How to Do College Well|col|12-13|think|mind|Time, notes, money and asking for help.|os:college-success os:preparing-for-college-success
research-col|Undergraduate Research|col|15-16|think|puzzles,mind|Find an open question and a mentor, then add one true thing.|arxiv quanta nobel otl
`;
// Roads: a sequence of course ids for a kind of future
const ROADS=[
['Mathematician','math-5 math-6 mathhist prealgebra algebra-1 geometry math-classics contest algebra-2 precalculus ap-calculus-bc calc-3 linear-algebra real-analysis abstract-algebra number-theory complex-analysis topology research-col'],
['Physicist or astronomer','math-6 science-6 science-8 algebra-1 geometry physics precalculus ap-calculus-bc ap-physics-c-mechanics ap-physics-c-electricity-and-magnetism calc-3 linear-algebra diff-eq physics-3 relativity quantum stat-phys astronomy research-col'],
['Doctor or medical researcher','science-5 science-7 biology chemistry statistics ap-biology ap-chemistry ap-psychology gen-chem organic genetics microbiology anatomy biochem neuro research-col'],
['Chemist','science-7 algebra-1 chemistry physics ap-chemistry ap-calculus-bc gen-chem organic calc-3 physical-chem biochem materials research-col'],
['Computer scientist or AI builder','coding-ms algebra-1 cs-hs ap-computer-science-a ai-hs ap-calculus-bc ap-statistics cs-1 discrete linear-algebra probability algorithms machine-learning ai-col software research-col'],
['Engineer','coding-ms art-ms algebra-1 geometry physics chemistry ap-calculus-bc ap-physics-c-mechanics calc-3 diff-eq materials circuits dynamics engineering entrepreneurship'],
['Economist','math-7 finance-hs algebra-1 economics world-history ap-microeconomics ap-macroeconomics ap-calculus-bc ap-statistics micro-col macro-col linear-algebra probability game-theory econometrics research-col'],
['Writer','english-5 english-6 english-7 english-8 latin english-10 ap-english-language-and-composition ap-english-literature-and-composition philosophy-hs writing shakespeare great-books classics philosophy'],
['Lawyer, diplomat or peacemaker','history-5 history-6 history-7 history-8 english-8 history-9 government philosophy-hs french ap-comparative-government-and-politics ap-united-states-government-and-politics ap-seminar polisci polphil sociology economics']
];
// Extra words people might search for, by course id
const EXTRA={'parent-education':'kindergarten preschool phonics toddler grade 1 2 3 4 family mother father reading times tables',sat:'college admission test prep exam digital',act:'college admission test prep exam','great-books':'adler harvard classics homer iliad odyssey plato aristotle dante shakespeare tolstoy pdf','math-classics':'euler elements of algebra euclid elements of geometry newton principia gauss archimedes history','science-classics':'newton principia galileo darwin faraday curie history',lennox:'christian god bible apologetics creation',sowell:'capitalism economics culture race basic economics','history-cycle':'ancient medieval middle ages early modern modern','history-5':'egypt rome greece africa bible','history-7':'columbus luther slavery','history-8':'world wars nigeria africa','history-9':'egypt rome greece africa bible','history-10':'crusades islam mali','history-11':'slavery luther columbus','history-12':'world wars nigeria africa',anatomy:'heart lungs brain bones muscles blood kidney medicine doctor','ap-biology':'heart cells dna evolution medicine',biology:'heart cells dna animals plants evolution',"science-7":'heart lungs body cells animals plants',"science-5":'animals plants stars moon',"science-6":'weather animals plants microscope',"science-8":'planets moon stars sound magnets dna gravity',
"coding-ms":'robots games programming code app',"ai-hs":'robots chatgpt neural networks deep learning programming',"ai-col":'robots chatgpt',"machine-learning":'robots chatgpt neural networks deep learning',circuits:'robots electronics',dynamics:'robots machines cars rockets',"cs-hs":'programming code app',"cs-1":'programming code app',engineering:'robots bridges cars planes 3d printing',
physics:'gravity rockets magnets light sound',"physics-1":'gravity rockets','ap-physics-1-algebra-based':'gravity rockets',astronomy:'space planets black holes telescope big bang',"earth-space":'black holes planets volcanoes earthquakes telescope big bang',relativity:'black holes gravity time travel',quantum:'atoms particles',geology:'volcanoes earthquakes dinosaurs fossils',climate:'weather environment',
microbiology:'germs vaccines disease medicine',genetics:'dna cancer crispr medicine',biochem:'cancer medicine drugs',organic:'medicine drugs',nursing:'medicine hospital',neuro:'brain medicine memory',psychology:'brain memory',
"english-6":'poetry poems',"english-7":'poetry poems',"english-9":'poetry poems greek myths',shakespeare:'poetry poems plays drama',"complex-analysis":'riemann hypothesis zeta',"number-theory":'riemann hypothesis primes fermat cryptography codes',"mathhist":'euler gauss newton archimedes ramanujan',
"finance-hs":'investing stocks budget credit taxes',finance:'investing stocks',accounting:'bookkeeping tax',polisci:'nigeria africa',"world-history":'africa nigeria egypt rome',"ap-world-history-modern":'africa nigeria world wars',"us-history":'world wars civil war','ap-african-american-studies':'africa','ap-european-history':'world wars',"history-6":'crusades islam mali vikings','western-civilization-2':'world wars',
spanish:'espanol',french:'francais',german:'deutsch',chinese:'mandarin',classics:'greek myths rome'};
