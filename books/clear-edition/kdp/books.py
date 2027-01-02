"""One record per KDP book. interior.py, cover.py and guide.py all read from here, so title and author always match."""
CTC, NSM = 'Counting to Calculus', 'Nigerian School of Mathematics'
B = {
 'primary1-6': dict(file='Primary-1-to-6', brand=NSM, tag='', title='Mathematics: Primary 1 to 6', big=r'Mathematics\\Primary 1 to 6', spine='Mathematics: Primary 1 to 6',
   sub='Touch It, See It, Write It', bleed=True, base='A8431A', dark='7E2F10', motif='array',
   strip='15 chapters\\quad 108 topics\\quad Common Entrance practice papers',
   head='Hard mathematics starts with things a child can touch.',
   back='A child who only learns rules forgets them. This book gives the rule last. First your child touches real things: bottle tops, beans, paper and string. Then they see a picture. Then they write the numbers.',
   pts=['All of primary school mathematics in one book, from counting to percentages, geometry and data','Short lessons for 30 to 40 minutes a day','A clear definition, one key idea, then examples worked step by step','More than {pr} practice problems with answers','Look Back sets and mixed reviews, so earlier lessons are not forgotten','Practice papers in the style of the Common Entrance'],
   who='For Primary 4 to 6 pupils, families teaching at home, and older learners who want a strong foundation. After this book, go on to \\emph{Mathematics: Primary 1 to JSS 3}.'),
 'primary1-jss3': dict(file='Primary-1-to-JSS-3', brand=NSM, tag='', title='Mathematics: Primary 1 to JSS 3', big=r'Mathematics\\Primary 1 to JSS 3', spine='Mathematics: Primary 1 to JSS 3',
   sub='Everything from Counting to the JSCE', bleed=True, base='14623B', dark='0C4429', motif='pythagoras',
   strip='15 chapters\\quad 145 topics\\quad JSCE practice papers',
   head='One missing lesson can make all of algebra feel hard.',
   back='Most students who struggle with mathematics are not weak. They missed something small, years ago. This book finds it and fixes it. It begins with counting and climbs, one lesson at a time, to everything a JSS 3 student needs.',
   pts=['A short test at the start that shows you where to begin','A clear definition, one key idea, then examples worked step by step','More than {pr} practice problems with answers','Look Back sets and mixed reviews, so earlier lessons are not forgotten','Stories of where the mathematics came from and where people use it today','Practice papers in the style of the Common Entrance and the JSCE'],
   who='For JSS 1 to 3 students, families, teachers, and adults starting again. After this book, go on to \\emph{Mathematics: SS 1 to SS 3}.'),
 'ss1-ss3': dict(file='SS-1-to-SS-3', brand=NSM, tag='', title='Mathematics: SS 1 to SS 3', big=r'Mathematics\\SS 1 to SS 3', spine='Mathematics: SS 1 to SS 3',
   sub='For the WASSCE, the SSCE and the UTME', bleed=True, base='1B2A6B', dark='111C4C', motif='envelope',
   strip='A full review\\quad 13 chapters\\quad 75 topics\\quad 4 practice papers',
   head='Three years of mathematics. One clear path through it.',
   back='Past questions show you what you do not know. They do not teach it. This book teaches it. It first reviews Primary 1 to JSS 3, so no gap is left behind. Then it takes you through senior secondary mathematics, from number bases to calculus.',
   pts=['A clear definition, one key idea, then examples worked step by step','Exam practice at the end of every chapter','More than {pr} practice problems with answers','Four full practice papers in the style of WAEC, NECO and JAMB','Answers that name the lesson to study again','Going Further sections for Further Mathematics'],
   who='For SS 1 to SS 3 students, private candidates, teachers and families.',
   note='WAEC, NECO and JAMB did not produce this book and do not endorse it.'),
 'ctc-volume-1': dict(file='Counting-to-Calculus-Volume-1', brand=CTC, tag='VOLUME 1', title='Counting to Calculus, Volume 1: Foundations of Arithmetic and Prealgebra', big=r'Foundations of\\Arithmetic and\\Prealgebra', spine='Volume 1: Foundations of Arithmetic and Prealgebra',
   sub='The First Step from Counting to Calculus', bleed=True, base='14335C', dark='0B2140', motif='sieve',
   strip='15 chapters\\quad 145 topics\\quad Algebra readiness test',
   head='Algebra is not where the trouble starts.',
   back='When a student gets stuck in algebra, the missing piece is nearly always older: a fraction, a negative sign, a times table. This book finds that piece and fixes it. It begins with counting and climbs, one lesson at a time, until algebra is the easy next step.',
   pts=['A short test at the start that shows you where to begin','A clear definition, one key idea, then examples worked step by step','More than {pr} practice problems with answers','Look Back sets and mixed reviews, so earlier lessons are not forgotten','Stories of where the mathematics came from and where people use it today','A readiness test before Algebra 1. Every answer names the lesson to study again'],
   who='For middle school students, homeschool families, teachers, and adults starting again. Next: \\emph{Volume 2: Algebra 1 and 2}.'),
 'vol2': dict(file='Counting-to-Calculus-Volume-2', brand=CTC, tag='VOLUME 2', title='Counting to Calculus, Volume 2: Algebra 1 and 2', big=r'Algebra\\1 and 2', spine='Volume 2: Algebra 1 and 2',
   sub='Two Years of Algebra, One Clear Path', bleed=False, base='0F5560', dark='083840', motif='parabolas',
   strip='13 chapters\\quad 111 lessons',
   head='Algebra is a pattern. Once you see it, you can use it.',
   back='Many algebra books explain too much and show too little. This one does the opposite. Each lesson gives you the exact definition, one key idea, and then example after example, worked in full, until the pattern is plain. Then you try it yourself.',
   pts=['Algebra 1 and Algebra 2 together, from one-step equations to logarithms, matrices, sequences and statistics','The first examples explain every step. The next ones show the same pattern again','More than {pr} practice problems with answers','Look Back sets and mixed reviews, so earlier lessons are not forgotten','Word problems in every chapter'],
   who='For high school students, homeschool families, teachers, and adults going back to college. Next: \\emph{Volume 3: Geometry, Trigonometry and Precalculus}.'),
 'vol3': dict(file='Counting-to-Calculus-Volume-3', brand=CTC, tag='VOLUME 3', title='Counting to Calculus, Volume 3: Geometry, Trigonometry and Precalculus', big=r'Geometry,\\Trigonometry and\\Precalculus', spine='Volume 3: Geometry, Trigonometry and Precalculus',
   sub='The Last Step before Calculus', bleed=False, base='4A2A5E', dark='301A3F', motif='circle',
   strip='19 chapters\\quad 125 lessons',
   head='Calculus is easier when you arrive ready.',
   back='Students often blame calculus for trouble that began in trigonometry or geometry. This book closes that gap. Each lesson gives you the exact definition, many of them from Euclid, one key idea, and then example after example, worked in full, until the pattern is plain.',
   pts=['Precalculus and geometry together: functions, the unit circle, vectors, conic sections, proof, similarity, circles and solids','The first examples explain every step. The next ones show the same pattern again','More than {pr} practice problems with answers','Look Back sets and mixed reviews, so earlier lessons are not forgotten','Word problems in every chapter'],
   who='For high school students, homeschool families, teachers, and adults going back to college. Next: calculus.'),
}
WBBACK = 'Watching someone solve a problem feels like learning. Solving it yourself is learning. This workbook gives you two pages for every lesson in the textbook, with room to write every step.'
WBPTS = ['{pr} new problems. None are copied from the textbook','A short reminder of the method at the top of every lesson','A half-finished example to complete before you start','Find the Mistake: learn to check work, including your own','Real problems from science, building, health, sport and trade','Look Back problems from earlier lessons, so you remember','All the answers at the back']
_w = 'Use it beside the textbook \\emph{%s}. The lesson numbers match. For students, families and teachers.'
WBWHO = {k: _w % v['title'] for k,v in B.items()}
WBSTRIP = {'primary1-6':'108 lessons','primary1-jss3':'145 lessons','ss1-ss3':'90 lessons','ctc-volume-1':'145 lessons','vol2':'111 lessons','vol3':'125 lessons'}
WBSTRIP = {k: v+r'\quad Room to write\quad Answers included' for k,v in WBSTRIP.items()}
ORDER = ['primary1-6','primary1-jss3','ss1-ss3','ctc-volume-1','vol2','vol3']
def problems(n):
    "practice problems and test questions that have an answer in the book, rounded down to a hundred"
    import re
    t = open(f'out/kdp-{n}.ans').read()
    return len(re.findall(r'\\ans\s*\{', t))

# the theme series (themes/series.py)
import sys as _s; _s.path.append('themes')
from series import kdp_books
B.update(kdp_books())
_p=problems
def problems(n): return B[n]['problems'] if 'problems' in B[n] else _p(n)
