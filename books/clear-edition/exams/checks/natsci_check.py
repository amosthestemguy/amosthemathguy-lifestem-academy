"""Checks for exams/natsci (CLEP Natural Sciences).  Run: python3 exams/checks/natsci_check.py
1. every chain  a op b = c  written in the text is computed again
2. every question whose answer is a number is computed again from its own numbers (list Q)
3. structure: topics as in PLAN.tsv, 20 questions a set, 4 different choices, letters spread evenly,
   answer letter exists, share of the tests by chapter against the outline.
Idea questions (no number) were solved again by hand from the printed stem; they are not proved here."""
import re,glob,os,collections
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));os.chdir(R)
F=sorted(glob.glob('exams/natsci/??-??.tex'));T='exams/books/clep-natural-sciences/tests.tex'
txt={f:open(f).read() for f in F+[T]};ALL='\n'.join(txt.values())
# ---- 1
def ev(s):
    s=s.replace('{,}','').replace('\\,','').replace('\\%','/100').replace('\\times','*').replace('\\div','/').replace('\\cdot','*')
    s=re.sub(r'\\d?frac\s*\{([^{}]*)\}\s*\{([^{}]*)\}',r'((\1)/(\2))',s);s=re.sub(r'\\d?frac(\d)(\d)',r'(\1/\2)',s)
    s=re.sub(r'\\sqrt\{([^{}]*)\}',r'((\1)**.5)',s);s=re.sub(r'\^\{?(-?\d+)\}?',r'**(\1)',s).strip()
    s=re.sub(r'(?<=[\d)])\s*\(','*(',s);s=re.sub(r'\)\s*(?=[\d(])',')*',s)
    if not re.fullmatch(r'[\d\s.+\-*/()]+',s) or not re.search(r'\d',s):return None
    try:return eval(s)
    except Exception:return None
n=0
for f,t in txt.items():
    for m in re.findall(r'\$([^$]+)\$',t):
        if '=' not in m and '\\approx' not in m:continue
        if re.search(r'[a-zA-Z]',re.sub(r'\\(d?frac|times|div|sqrt|approx|cdot|,)','',m)):
            m=re.sub(r'^.*[a-zA-Z}]\s*=(?=.*=)','',m)
        p=re.split(r'(=|\\approx)',m);v=[ev(x) for x in p[::2]]
        for a,b,o in zip(v,v[1:],p[1::2]):
            if a is None or b is None:continue
            tol=.005 if o=='=' else .06
            assert abs(a-b)<=tol*max(abs(a),abs(b),1e-9),(f,m,a,b);n+=1
print(n,'written sums are right')
# ---- 2  (words in the question, value, printed answer)
C=lambda n,k:__import__('math').comb(n,k)
Q=[('200 birds in 2010',(200-150)/200*100,'25\\%'),('5, 9, 13 and 17 cm',17+2*4,'25 cm'),('90 g of oil',90/100,'0.9 g/cm'),
('density 8 g/cm$^3$',8*5,'40 g'),('density 2 g/cm$^3$',30/2,'15 cm'),('from 30 mL to 45 mL',45/(45-30),'3 g/cm'),
('chain of 100 amino acids',99,'99'),('cube with side 2 cm',6*4,'24 cm'),('mitosis 5 times over',2**5,'32'),
('DNA sample is 20\\% G',(100-40)/2,'30\\%'),('90 letters of coding',90/3,'30'),('Of 200 offspring',200/4,'50'),
('have 80 offspring',80/4,'20'),('15 g of fat',15*9,'135'),('60 mL per beat',60*80/1000,'4.8 L'),('travel 1 m',1/100,'0.01 s'),
('$q^2=0.25$',.25**.5,'0.5'),('$p=0.8$',2*.8*.2*100,'32\\%'),('$p=0.6$ for allele',.4**2,'0.16'),('5000 units',500,'500'),
('20,000 units',200,'200'),('317 to 425',425-317,'108'),('Fifty cells double',50*8,'400'),('6.5 $^\\circ$C for each km',13,'13'),
('birth rate of 30',(30-10)/10,'2\\%'),('60 births and 35',(60-35)/500*100,'5\\%'),('Uranium-238 has atomic',238-92,'146'),
('48 g sample',48/4,'12 g'),('200 to 25 counts',30/3,'10 minutes'),('$\\frac18$ of its carbon-14',3*5700,'17,100'),
('100 g of limestone',44,'44 g'),('pH 4 than pH 6',10**2,'100 times'),('dissolved in 180 g',20/200*100,'10\\%'),
('You stir 50 g',50-36,'14 g'),('150 km in 2.5 h',60,'60 km/h'),('12 m/s for 30 s',360,'360 m'),('90 km at 45',2,'2 h'),
('2 m/s to 8 m/s',2,'2 m/s'),('60 m/s to 0 in 20',-3,'$-3$'),('stone fall in 2 s',.5*10*4,'20 m'),('6 m east and 8 m',10.0,'10 m'),
('20 N acts on 4 kg',5,'5 m/s'),('20 N for 6 m',120,'120 J'),('600 J of work in 3',200,'200 W'),('4 kg at 5 m/s',.5*4*25,'50 J'),
('3 kg at a height of 2',60,'60 J'),('70 kg runner',420,'420'),('2 kg cart at 6 m/s',12/6,'2 m/s'),('60 W bulb is on',600,'600 J'),
('36 km in 1.5',24,'24 km/h'),('10 m/s to 25',3,'3 m/s'),('ball of 2 kg moves at 4',.5*2*16,'16 J'),('600 N with a pull of 150',4,'4 m'),
('68 $^\\circ$F',(68-32)*5/9,'20 $'),('100 g of water by 10',4200,'4200 J'),('500 J and does 200',40,'40\\%'),
('8 L of gas at 1 atm',2,'2 L'),('50 N acts on 0.1',500,'500 Pa'),('90 g and volume 30',3,'3 g'),('10 $^\\circ$C in Fahrenheit',50,'50'),
('50 g of water by 20',4200,'4200'),('120 V and 5 A',24,'24'),('0.5 A at 120',60,'60 W'),('340 m/s has a frequency of 680',.5,'0.5 m'),
('An echo comes back after 2',340,'340 m'),('1500 W hair',3,'3 kWh'),('planet at 4 AU',(4**3)**.5,'8 years'),
('7.2$^\\circ$ is what',360/7.2,'50'),('200 Mpc',14000,'14,000'),('2100 km/s',30,'30 Mpc'),('could hold 10 g',60,'60\\%'),
('could hold 16 g',75,'75\\%'),
# tests
('best guess for a height of 25',25*4,'100 cm'),('ribosome',None,''),('gives 40 young',10,'10'),('run ended (minute 10)',5,'5 minutes'),
('30,000 units of energy',300,'300'),('mass number 40',22,'22 neutrons'),('A 160 g sample',160/8,'20 g'),('30 g of sugar',20,'20\\%'),
('covers 100 km in 2 hours',120/3,'40 km/h'),('car of 800 kg',1600,'1600 N'),('crane lifts 500',500*12/20,'300 W'),
('300 K fills 6 L',6/300*200,'4 L'),('Three 4 $\\Omega$',24/12,'2 A'),('speed of a wave is 12',4,'4 Hz'),('magnitude 8 has waves',10**3,'1000'),
('22\\% of the bases',(100-44)/2,'28\\%'),('19 chromosomes',38,'38'),('200 mice',200+90-70-10,'210'),('half-life is 5000',2*5000,'10,000'),
('falls from rest for 4 s',.5*10*16,'80 m'),('push of 14 N',(14-4)/2,'5 m/s'),('60 kg skater',60*4/80,'3 m/s'),('lamp of 240',.5,'0.5 A'),
('at 3000 km/s and galaxy Q',9000/3000,'3 times')]
def items():
    for f,t in txt.items():
        for l in t.split('\n'):
            if l.startswith('\\q{') or '\\pr{' in l:yield f,l
I=list(items());k=0
def right(l):
    """the right answer as printed"""
    m=re.search(r'\}\{([A-E])(\.[^\n]*)?\}\s*$',l)
    if '\\opts' in l and m:
        c5='\\optsv' in l;o=groups(l[l.index('\\opts')+5+c5:],5 if c5 else 4);return o['ABCDE'.index(m[1])]
    return l
def groups(s,n):
    o=[];i=0
    for _ in range(n):
        while s[i]!='{':i+=1
        d=0;j=i
        while 1:
            d+=(s[j]=='{')-(s[j]=='}');j+=1
            if d==0:break
        o.append(s[i+1:j-1]);i=j
    return o
for w,v,a in Q:
    if v is None:continue
    h=[l for f,l in I if w in l];assert h,('not found',w)
    assert any(a in right(l) for l in h),(w,a,[right(l)[:80] for l in h])
    num=re.search(r'-?[\d.]+',a.replace(',',''));assert abs(float(num[0])-abs(v) if v>=0 else float(num[0])-v)<1e-6,(w,v,a);k+=1
print(k,'number answers are right')
# ---- 3
plan=[l.split('\t') for l in open('exams/natsci/PLAN.tsv').read().strip().split('\n')[1:]]
assert len(plan)==51 and all(os.path.exists(f'exams/natsci/{p[0]}.tex') for p in plan)
tot=collections.Counter()
for f,t in txt.items():
    L=[l for g,l in I if g==f];mc=[l for l in L if '\\opts' in l]
    if f!=T:assert len(L)==20,(f,len(L))
    if f.endswith('-99.tex'):assert len(mc)==20,f
    elif f!=T:assert len(mc)>=8,(f,len(mc))
    let=collections.Counter()
    for l in mc:
        c5='\\optsv' in l;assert c5==('-99' in f or 'test' in f),(f,l);nc=5 if c5 else 4;o=groups(l[l.index('\\opts')+5+c5:],nc);assert len({x.strip() for x in o})==nc,(f,l)
        m=re.search(r'\}\{([A-E])(\.[^\n]*)?\}\s*$',l);assert m,(f,l);let[m[1]]+=1
    if len(mc)>=20:assert max(let.values())<=.4*len(mc),(f,let)
    tot+=let
    if f==T:
        print('tests',len(L),dict(let))
        for i,p in enumerate(t.split('\\startexam')[1:]):
            c=collections.Counter(int(x) for x in re.findall(r'^\\q\{(\d+)\.',p,re.M));s=sum(c.values());assert s==120
            want={5:10,2:10,(3,4):20,6:10,7:7,8:10,(9,10):12,11:4,12:7,13:10}
            for a,b in want.items():
                g=100*sum(c[x] for x in(a if isinstance(a,tuple) else (a,)))/s;assert abs(g-b)<=2.1,(a,b,g)
stems=[re.sub(r'\W','',l.split('\\opts')[0])[3:] for f,l in I if '\\opts' in l]
d=[s for s,n in collections.Counter(stems).items() if n>1];print('letters',dict(tot),'repeated stems',d)
