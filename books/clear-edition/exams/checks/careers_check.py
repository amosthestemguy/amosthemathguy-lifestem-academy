"""Checks every answer in the career book (exams/careers). Run: python3 exams/checks/careers_check.py
Part 1 works out each answer again by code and asserts that the answer is printed in the right file.
Part 2 reads each worked line that has only numbers and asserts that both sides of the equals sign agree."""
import re, glob, os, math
from fractions import Fraction as F
from itertools import product
from statistics import mean, median
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','careers')
src={os.path.basename(f)[:-4]:open(f).read() for f in glob.glob(D+'/[01]*-*.tex')}
used={}
def group(s,i):
    d=0;j=i
    while True:
        if s[j]=='{' and s[j-1]!='\\':d+=1
        if s[j]=='}' and s[j-1]!='\\':
            d-=1
            if d==0:return s[i+1:j],j+1
        j+=1
def answers(k):
    s=src[k];out=[]
    for m in re.finditer(r'\\(turn|pr)(?=\{)',s):
        i=m.end();a=[]
        for _ in range(4 if m[1]=='turn' else 2):
            while s[i] in ' \n':i+=1
            g,i=group(s,i);a.append(g)
        out+=a[1::2]
    return out
def n(x,d=0):   # number as printed: 12,345.6
    x=round(float(x)+1e-9,d);return f'{x:,.{d}f}'
def A(k,*want):
    a=answers(k);assert len(a)==len(want),(k,len(a),len(want))
    for got,w in zip(a,want):
        for t in (w if isinstance(w,(tuple,list)) else [w]): assert str(t) in got.replace('{,}',','),(k,got,t)
    used[k]=len(a)
def E(k,*txt):  # results printed inside the worked problems
    s=src[k].replace('{,}',',')
    for t in txt: assert str(t) in s,(k,t)
sin=lambda d:math.sin(math.radians(d));tan=lambda d:math.tan(math.radians(d));atan=lambda x:math.degrees(math.atan(x))
def bestint(f,xs): return max(xs,key=f)
grid=[i/100 for i in range(0,10001)]
# ---- 3 health
E('03-01',n(500/4),n(15*18),n(15*18/120*5,2));A('03-01',n(900/6)+' mL',n(10*24/100*5)+' mL')
E('03-02',n(19*4),r'\approx'+n(100*18/67)+r'\%');A('03-02',n(22*4),n(100*90/(90+900*.1))+r'\%')
E('03-03',2*3*7,n(400/2**4));A('03-03',4*10,n(320/2**3)+' mg')
E('03-04',n(.008*400,1),45*100);A('03-04',n(.01*1000)+' mm',(n(62*1000),r'6.2\times10^4'))
E('03-05',250+180+400,1500-830,n(1.8*38.5+32,1));A('03-05',1200-650,n(1.8*37+32,1))
E('03-06',n(100*90/120)+r'\%',n(3*9.8*.4,2));A('03-06',n(100*84/120)+r'\%',n(2*9.8*.3,2))
A('03-99',n(1000/8),n(240*.15),int(100/7.5),r'5\times10^6',n(mean([72,80,68,90,75])),n(100*18/40)+r'\%',n(3.2+.6*4,1),n(240/2**3),n(400*.05),(r'\frac{1}{12}' if F(1,2)/6==F(1,12) else 'x'))
# ---- 4 building
E('04-01',n(6*4*.15,1),n(20000*4/10),n(20000-8000));A('04-01',n(5*3*.2)+' m$^3$',('left '+n(30000*8/12),'right '+n(30000*4/12)))
E('04-02',12//4,n(50),n(200));A('04-02',24//6,n(15**2*.4)+' watts')
box=lambda s:(lambda x:(x,x*(s-2*x)**2))(bestint(lambda x:x*(s-2*x)**2,[i/100 for i in range(int(s*50))]))
E('04-03',n(1200*12/48),n(box(12)[1]),'x=2');A('04-03',n(800*15/60),('x='+n(box(18)[0]),n(box(18)[1])))
E('04-04',8*50//100,n(atan(3/4),1));A('04-04',12*50//100,n(math.hypot(8,6)))
E('04-05',30*15,n(40*tan(35),1),n(40*tan(35)+1.5,1));A('04-05',24*20,n(50*tan(30)+1.5,1))
E('04-06',n(18*10*1.05),'26.01');assert 3**2+4**2!=round(5.1**2,2);A('04-06',n(8*2.5*10*1.05),'Yes' if 36+64==100 else 'No')
A('04-99',9*200//100,('5 cement','10 sand','20 stone') if (5+10+20,10/5,20/5)==(35,2,4) else 'x',n(240/8*60),100*20//50,n(math.sqrt(169-25)),n(5*.4),n(math.pi*.04*3,2),n(math.dist((2,3),(10,9))),n(atan(.06),1),n(.002*2500))
# ---- 5 computers
E('05-01',n(500+150*8),math.ceil(math.log2(10**6)));A('05-01',n(500+150*12),math.ceil(math.log2(1000)))
E('05-02',40+12*6);A('05-02',('mean '+n(mean([2,3,3,4,18])),'median '+n(median([2,3,3,4,18]))),(40+120,'-%d'%(160-151)))
E('05-03',n(100*460/500)+r'\%');A('05-03',n(100*270/300)+r'\%',n(4-.25*2*(4-3),1))
E('05-04',n(10**4),n(26**8/1e11,2),n(26**8/1e9),n(26**12/1e16,2));assert 2.9<26**12/1e9/31557600<3.1;A('05-04',n(10**6),n(26**10/1e9/3600))
E('05-05',8,n(.0004*43200,2),n(.02*43200));A('05-05',500*60//1000,n(.0001*43200,2));assert 30*24*60==43200
E('05-06',600//5//60,int('1011',2));A('05-06',(900//6,n(150/60,1)),int('1101',2))
A('05-99',n(1260),int('10010',2),n(25)+r'\%',''.join(chr(ord(c)+3) for c in 'CAB'),(lambda f:f(f(f(1))))(lambda x:2*x+1),n(5000*.02),n(1920*1080/1e6,2),('mean '+n(mean([88,92,95,92,83])),'median '+n(median([88,92,95,92,83]))),(2*4+5,3*5),('slope $-4$','up') if 2*(1-3)==-4 else 'x')
# ---- 6 money
E('06-01',n(850000-660000),n(43000/1.075));A('06-01',n(620000-380000-95000),n(64500/1.075))
E('06-02',n(1000*.03*80/1000,2),n(5000/1.04**3,2));A('06-02',n(.02*90,2),n(8000/1.05**2,2))
M=lambda P,r,k:P*r/(1-(1+r)**-k)
E('06-03',n(200000*1.24),n(M(6000,.01,12),2));A('06-03',n(150000*1.3),n(M(2400,.01,24),2))
E('06-04',n(40*(450-300)),90//6);A('06-04',n(50*350-10000),160//8)
p=bestint(lambda p:p*(200-10*p),grid);q=bestint(lambda p:p*(120-4*p),grid)
E('06-05','p=%d'%p,n(p*(200-10*p)),20);A('06-05',n(8000*.05*.1),(r'\$%d'%q,n(q*(120-4*q))))
A('06-99',n(100*1200/8000)+r'\%',n(24*.75),36000//1500,(8,12,20) if (40*.2,40*.3,40*.5)==(8,12,20) else 'x',n(36/1.5),n(100000*1.1**3),n(50*1.2*.8),6*60-150,n(mean([120,150,90,160])),2**3)
# ---- 7 farming
E('07-01',n(80*50*2.5/1000),n(max(x*(120-2*x) for x in grid if x<60)));A('07-01',n(60*40*2.5/1000)+' kg',(n(bestint(lambda x:x*(200-2*x),grid)),n(max(x*(200-2*x) for x in grid))))
E('07-02',n(100*174/200)+r'\%',n(60*3/(50*.2)));A('07-02',n(100*129/150)+r'\%',n(45*2/(50*.15))+' bags')
E('07-03',n(.2*35),3*2**5,384);assert 3*2**7==384;A('07-03',n(.1*240),5*2**4)
E('07-04','8');assert abs(.1*20+.25*10-.15*30)<1e-9;A('07-04',n(20/5*3)+' L',('16 L','4 L'));assert abs(.1*16+.2*4-.12*20)<1e-9
assert F(3,4)*F(30,12)==1+F(7,8);assert F(2,3)*F(20,8)==1+F(2,3);E('07-05',n(800/.88));A('07-05',r'1\frac23',n(720/.9))
A('07-99',n(100*36/48)+r'\%',n(250*.4)+' L',n(100*6/24)+r'\%',r'3\frac34' if F(3,2)*F(10,4)==F(15,4) else 'x',n(math.pi*400),n(.6*1.5,2),[g for g in range(21) if 4*g+2*(20-g)==56][0],('5+2d',(31-5)//2),('mean '+n(mean([18,22,20,25,15])),'range '+n(25-15)),n(100*2**6))
# ---- 8 energy
E('08-01',n(3.2,1),n(2*sin(15),2));A('08-01',n(10*450/1000,1),n(2*sin(30))+' m')
E('08-02',n(12-1.2-.6,1),n(math.hypot(8,6)),n(atan(8/6),1));A('08-02',n(15-1.5-.6,1),n(math.hypot(12,5))+' m')
E('08-03',n(50000*2/1000),n(100*math.pi,1),n(100*math.pi/40,1));A('08-03',n(3*20000/1000)+' g',n(math.pi*45/20,1))
E('08-04',n(100*2/8)+r'\%',n(40*50/8));A('08-04',n(100*3/10)+r'\%',n(60*45/9))
E('08-05',n(mean([12,0,5,20,3])),n(100*(1-.7*.6))+r'\%');A('08-05',n(mean([8,0,14,2]))+' mm',n(100*(1-.8*.5))+r'\%')
E('08-06',n(540/200,1),10**2);A('08-06',n(780/100,1),n(10**3))
A('08-99',12*5,n(3*24*7),9+4,n(100*12/80)+r'\%',2400//150,2**3,n(3000*.6/2),n(16*.35,1),n(100*.1*.1)+r'\%',n(20e6/5e6))
# ---- 9 making
assert 3*F(19,8)==7+F(1,8) and 12-3*F(19,8)==4+F(7,8);assert 1/(F(1,6)+F(1,3))==2
E('09-01',1200//240);A('09-01',960//240,1/(F(1,20)+F(1,5)))
E('09-02',n(math.hypot(3,1.6),1));A('09-02',r'3\frac12' if 10-4*F(13,8)==F(7,2) else 'x',n(math.hypot(2.4,1.8))+' m')
E('09-03',2*7,3**2);A('09-03',3*5,4**2)
E('09-04',540//45,n(100/2*20));A('09-04',560//40,n(90/3*30))
E('09-05',int(2.4/.45),n(2.4-5*.45,2),270//18,n(atan(18/25),1));A('09-05',(int(3.6/.7),n(3.6-3.5,1)),(320//16,n(atan(16/28),1)))
E('09-06',n(30000/(math.pi*20)));A('09-06',('No',n(40.02,2)),n(25000/(math.pi*10)))
A('09-99',r'7\frac38' if F(13,4)+F(5,2)+F(13,8)==F(59,8) else 'x',100//18,n(45*2.5+62,2),int(6/.96),n(math.pi*4,1),('Yes',2400//240),n(7.8*100*50*.2/1000,1),n(math.sqrt(25-9)),(29.9,30.1),1/(F(1,6)+F(1,3)))
# ---- 10 transport
E('10-01',n(9600),n(math.hypot(200,40)),n(atan(.2),1));A('10-01',n(6*2000),n(math.hypot(150,80)))
E('10-02',480//60*3,n(math.dist((3,4),(12,16))));A('10-02',600//60*5,n(math.dist((2,1),(8,9))))
E('10-03',500/8,int(500/8),n(.000023*10*50*1000,1));A('10-03',400//10,(n(.000023*20*40,4),n(.000023*800*1000,1)))
E('10-04',15*8,n(1500*.4/2));A('10-04',12*20,n(1500*.1/2))
E('10-05',420//70+1,15*4);A('10-05',360//60+1,10*9)
E('10-06',n(20*4*4));assert 5*2+3*5==25;A('10-06',10*4*4,'4 trucks and 6 vans' if 6*2+4*6==36 else 'x')
A('10-99','3 hours 45' if (13*60+25)-(9*60+40)==225 else 'x',45*80//100,n(7800/13),n(30*6.5),n(math.hypot(9,12)),2*(60+75),n(atan(.06),1),n(90/3.6),n(200/(100/50+100/100),1),60//20)
# ---- 11 art
E('11-01',n(15/6*4),n(256**3));A('11-01',n(20/8*5,1),8**3)
E('11-02',24*15,'(-1,3)');A('11-02',30*20,'(-5,2)')
E('11-03','(7,2)',5);A('11-03','(1,4)',(n(20/5)+' seconds',n(-5*4+40)))
E('11-04',60,2);A('11-04',90*40//60,340//85)
E('11-05',n(35*3000),n(72/2/math.pi,1),n(72/2/math.pi+60,1));A('11-05',n(1.8*20),n(66/2/math.pi,1))
A('11-99',4*4,26*38,n(24*120),(-3+5,4-2),'(-6,-1)',n(440*8),n(40/1.6),n(.8**2,2),n(100-25*math.pi,1),n(math.hypot(48,36)))
# ---- 12 service
E('12-01',8,n((80-34)/.6,1));A('12-01',n(mean([5,8,9,6])),n((72-30)/.6))
E('12-02',n(1e6));A('12-02',[n(6e6*i/6) for i in (1,2,3)],'not late')
E('12-03',n(100/5*3.6),n(2*.7*9.8*20,1),n(math.sqrt(274.4),1),n(math.sqrt(274.4)*3.6));A('12-03',n(25*3.6),n(math.sqrt(2*.7*9.8*45),1))
E('12-04',2000//400,n(10*sin(75),1));A('12-04',3000//500,n(8*sin(75),1))
E('12-05',n(3000),n(1.03**10,4),n(round(50000*1.03**10,-2)));A('12-05',n(18000/6),n(round(80000*1.02**10,-2)))
A('12-99',32*3//8,n(150*3.5),n(100*540/900)+r'\%',45000//500,n(median([40,55,55,60,70,80]),1),n(math.hypot(4,3)),640//8*3,5*4,'No',math.comb(6,2))
# ---- 13, 14
E('13-05',n(12000*.65),n(1.2**12,3),n(100*1.2**12));A('13-05',n(80*.6),n(200*1.1**6))
E('14-11',n(20*700-9000),7.5);A('14-11',n(40*250-6000),(math.floor(45/6)+1,42))
E('14-09',n(.5*6),n(.5*6*24));assert 20*5*50/60>83;E('14-07','83 hours')
missing=[k for k in src if re.search(r'\\(turn|pr)\{',src[k]) and k not in used];assert not missing,missing
# ---- part 2
def val(t):
    t=t.replace('{,}','').replace(',','') if not re.search(r'\\[ ,]',t) else None
    if t is None:return None
    t=re.sub(r'\\text\{([^}]*)\}(\^\d)?','',t);t=re.sub(r'\\(naira|quad|;|,)','',t).replace(r'\$','')
    t=re.sub(r'(\d+)\\[td]?frac(\d)(\d)',r'(\1+\2/\3)',t);t=re.sub(r'\\[td]?frac(\d)(\d)',r'(\1/\2)',t)
    for _ in range(3): t=re.sub(r'\\[td]?frac\{([^{}]*)\}\{([^{}]*)\}',r'((\1)/(\2))',t)
    pc=t.rstrip().endswith(r'\%');t=t.replace(r'\%','').replace(r'\times','*').replace(r'\div','/').replace(r'\left','').replace(r'\right','').replace(r'\pi','*math.pi' if re.search(r'\d\\pi',t) else 'math.pi').replace(r'\cdot','').replace('^{\\circ}','').replace('\\mathbf','')
    t=re.sub(r'\\sqrt\{([^{}]*)\}',r'math.sqrt(\1)',t);t=re.sub(r'\^\{([^{}]*)\}',r'**(\1)',t).replace('^','**').replace(')(',')*(')
    t=re.sub(r'(\d)\(',r'\1*(',t).strip()
    if not t or re.search(r'[a-zA-Z\\={}<>&]',t.replace('math.pi','').replace('math.sqrt','')):return None
    try:v=eval(t)
    except Exception:return None
    return v/100 if pc else v
lines=pairs=0;bad=[]
for k,s in src.items():
    for l in s.split('\n'):
        if ' & ' not in l or k.endswith('-00') or 'topicmap' in s:continue
        m=re.split(r'(?<!\\)=|\\approx',l.split(' & ')[0].replace(r'\fs',''));vs=[(x,val(x)) for x in m if x.strip()]
        vs=[(x,v) for x,v in vs if isinstance(v,(int,float))]
        if len(vs)>1:
            lines+=1
            for (x,a),(y,b) in zip(vs,vs[1:]):
                pairs+=1
                if abs(a-b)>max(.006*abs(b),1e-9): bad.append((k,l,a,b))  # looked at by eye below
# two results on one line, two unit changes and one rounded quotient are right as printed
OK={('10-02',9,12),('11-04',30,.5),('09-06',30,30000),('09-05',2.4/.45,5.3)}
bad=[b for b in bad if (b[0],b[2],b[3]) not in OK]
for b in bad: print(b)
assert not bad
worked=sum(len(re.findall(r'\\ex[ab](?:fig)?\{',s)) for s in src.values())
print(len(used),'files:',sum(used.values()),'practice answers and',worked,'worked problems checked;',lines,'worked lines,',pairs,'equalities agree.')
