#!/usr/bin/env python3
# python3 exams/checks/biology_numbers.py : solves the number questions of the biology books again and compares with the printed answer.
# Each line:  file ; a piece of the question ; expression . The first number of the printed right answer (or of the right choice) must match.
import re,os,sys,importlib.util
from math import sqrt,pi,comb
from fractions import Fraction as Fr
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/../..')
sp=importlib.util.spec_from_file_location('tool','exams/biology/tool.py');src=open('exams/biology/tool.py').read()
ns={};exec(src[src.index('def args'):src.index('def num(')],ns);args=ns['args']
def chi(o,e):s=sum(o);t=sum(e);return sum((a-s*b/t)**2/(s*b/t) for a,b in zip(o,e))
def simp(*n):return 1-sum((x/sum(n))**2 for x in n)
def psi(i,C,T):return -i*C*.0831*T
def sd(*x):m=sum(x)/len(x);return sqrt(sum((a-m)**2 for a in x)/(len(x)-1))
C=r'''
01-01;pH 5 have than one of pH 8;10**3
01-02;chain has 25 sugars;25-1
01-02;chain of 40 sugars;40-1
01-02;10 grams of fat;10*9
01-02;5 g of fat and 20 g;5*9+20*4
01-03;120 amino acids;119
01-03;chain of 5 amino acids;4
01-04;stromatolite grows 0.5;300/.5
02-01;8 mm long in a picture;8000/4000
02-02;every 30 minutes;2**6
02-03;surface area of a cube with sides of 4;6*16
02-03;volume of a cube with sides of 4;64
02-03;ratio of a cube with sides of 4;96/64
02-03;ratio of a cube with sides of 10;600/1000
02-03;radius 2 $;3/2
02-03;radius 5 $;4*pi*25
02-03;box 2 by 3 by 6;2*(6+12+18)/36
02-03;soaks 1 cm into each side;100*(64-8)/64
02-03;surface area of 180;180/120
02-03;cube with sides of 3 cm has;6/6
02-05;$\Psi_p=5$ and;-4
02-05;0.4 M sucrose at;psi(1,.4,300)
02-05;0.15 M;psi(2,.15,298)
02-05;0.5 M glucose;psi(1,.5,293)
02-05;5.00 g to 5.45;100*.45/5
03-01;starts at 30 kJ;45
03-01;needs $+20$;-10
03-01;needs $+45$;2
03-02;top of the hill is at 95;55
03-03;30 mL of gas in 5;6
03-03;12 to 40 mg;28/4
03-03;5.0 to 3.2;1.8/4
03-03;9 mL at 1 min;12/3
03-06;1.2 mL of;1.2/15
03-06;40 g mouse;72/40
03-06;make 60 ATP;30
03-06;control shows 0.15;.9-.15
03-06;1.2 mL in 20 min;1.2/20
04-01;50 messengers;50*20
04-03;45 are in mitosis;9
04-03;10 are in anaphase;10/400*20*60
05-01;$n=4$?;2**4
05-01;$2n=12$;2**6
05-01;8 pg of DNA;4
05-02;gives 400 seeds;100
05-02;this child is a carrier;2/3
05-02;both are $aa$;1/16
05-03;Find the chance of $aabb$.}{$\frac1{16};1/16
05-03;Find the chance of $AaBb$;1/4
05-03;aaBb$. Find the chance of $aabb$;1/8
05-03;AABb\times aaBb;3/4
05-03;320 young;20
05-03;at least one is $aa$;1-(3/4)**2
05-03;AaBbCcDd;1/256
05-03;chance of neither;3/8
05-03;Of 160 young;90
05-06;15 recombinants of 300;5
05-06;210, 200, 48 and 42;100*90/500
05-06;each recombinant type;7
05-06;each parental type;47
05-06;of 400 test-cross;80
05-06;460 and 440;10
05-07;60 and 40, expected 50 and 50. Find;chi([60,40],[1,1])
05-07;160 and 40;chi([160,40],[3,1])
05-07;28, 50, 22;chi([28,50,22],[1,2,1])
05-07;30, 20, 25, 25;chi([30,20,25,25],[1]*4)
05-07;45 and 55;chi([45,55],[1,1])
06-01;22\% G;28
06-01;18\% T;32
06-01;After 4 rounds of copying;16
06-02;120, 90 and 240;450
06-03;80 amino acids;81*3
06-03;303 bases;303/3-1
06-06;50 phages;2500
06-07;10 PCR;2**10
06-07;into 64;6
07-01;45 g of water;5
07-02;in its endosperm;24
07-04;9.5 hours;14.5
08-02;80 mL a beat;.08*60
08-02;6 L a minute;6000/75
08-03;0.9 m in;90
08-04;2.5 to 2.0;20
08-05;170 L and urine;100*(1-1.7/170)
08-05;125 mL;.125*60*24
09-01;6 cleavage;64
09-02;3.5 kg;100*.21/3.5
10-01;5 resistant and 15;25
10-01;27 are caught;45
10-02;30 copies;.3
10-02;join 100;(300*.6+100*.2)/400
10-03;$q^2=0.01$;2*.9*.1
10-03;1000 people 160 show a recessive trait. Find;.4
10-03;How many are carriers;480
10-03;in 75\%;.5
10-03;in 51\%;1-sqrt(.49)
10-03;45 $AA$;(90+30)/200
10-03;Of 200 animals;2
10-04;half-life is 5700;11400
10-04;5 half-lives;1/32
10-04;differ by 30;30/6
10-06;lost 200;40
11-01;Producers hold 8000;800
11-01;90{,}000;90
11-01;hold 7 kJ;7000
11-01;GPP is 5200;3100
11-01;NPP is 1800;3300
11-01;2500 kJ;12
11-01;Light bottle;10.2-5.8
11-02;320 to 400;25
11-03;$N=300$;60
11-03;$K=500$, $N=100$;.4*100*.8
11-03;$K=500$, $N=400$;.4*400*.2
11-03;50 frogs;50*60/12
11-03;every 30 minutes;2**8
11-04;20 to 13;35
11-05;area of 1 has 6;24
11-06;Counts are 8 and 2;simp(8,2)
11-06;10, 6 and 4;simp(10,6,4)
11-06;7, 1, 1 and 1;simp(7,1,1,1)
11-06;Five species;.8
11-06;50, 30 and 20;simp(50,30,20)
12-01;80 to 125;9
12-02;aunt and her niece;1/4
12-02;30 kJ in 6;5
12-02;attacked 50 times;8
12-02;school of 100;1
13-01;500 births and 200;1.5
13-01;Growth is 1\%;70
13-01;Growth is 3.5\%;20
13-01;0.02 ppm;250
13-01;30 million people;120
14-01;mean of 12, 15, 18;15
14-01;deviation of 12, 15, 18;sd(12,15,18)
14-01;$n=16$;2
14-01;SE is 1.5;27
14-01;SE of 1?;100
14-01;(8, 23);3
14-01;40 to 52;30
14-01;36 of 48;75
C1;pH 7 to pH 4;1000
C1;8 neutrons;14
C1;chain of 60 amino;59
C2;sides of 2 $;24/8
C4;12 chromosomes goes through mitosis;12
C4;$2n=12$ goes;6
C4;Bb\times bb;1/2
C4;shows both recessive;1/16
C4;8\% recombination;8
C4;healthy carrier;1/2
C5;15\% of the bases;35
C5;protein of 200;600
C8;$q^2=0.16$;2*.6*.4
C8;$\frac18$ of its;3
C9;20{,}000 kJ;200
C9;80 fish;80*40/8
C10;2\% a year;35
A1;2, 3, 3, 4, 8;4
A1;25 leaves;2
A1;150 amino;149
A1;18 cm on day 10;2
A2;cell Y one;6/(6/5)
A2;0.20 M;psi(1,.2,300)
A3;24 $\mu$mol;8
A3;1.8 mL of;.06
A4;interphase 180;2
A4;$2n=8$;16
A5;$2n=6$;8
A5;41 $AaBb$;20
A5;84 and 36;chi([84,36],[3,1])
A5;AaBbCc;1/64
A5;both of their two;9/16
A6;1500 base pairs;499
A6;plasmid of 6 kb;3.5
A6;5 copies;320
A7;400 mice;.7
A7;carriers ($Aa$);168
A7;50, $Aa$ 20;.6
A7;5730;11460
A8;24{,}000;15000
A8;$N=200$;.4*200*.8
A8;60 births;25/500
A8;Simpson's index for field 1;simp(1,1,1,1)
A8;chi-square is;chi([17,3],[1,1])
TC;pH 3 has how many;100
TC;78 chromosomes;78
TC;a $bb$ child;1/4
TC;aabb$ with the genes on;1/4
TC;$p=0.8$;.64
TC;9\% show;.3
TC;30{,}000 kJ;3000
TC;200 has 30 births;.1
TC;1.4\%;50
TC;40 are in mitosis;8
TC;22\% T;28
TC;90 are recombinant;9
TC;show the dominant trait are;2/3
TC;both dominant traits;9/16
TC;beats 70 times;4.9
TC;$q=0.1$;.18
TC;every 20 minutes;6400
TC;25 births;1.5
TA;radius of 3;1
TA;0.10 M;psi(2,.1,300)
TA;5 mg of product by 1;5
TA;20 pg;40
TA;S phase takes;6
TA;$2n=4$;4
TA;60 and 40. Chi;chi([60,40],[1,1])
TA;9000 bases;2400-2100
TA;40 show the recessive;2*.2*.8*1000
TA;from producers to primary;15
TA;$K=600$;300
TA;90 fish;450
TA;$s=12$;46
TA;8 cubes;8*24/96
TA;0.40 M sucrose;psi(1,.4,295)
TA;1.8 mL in 15;.12
TA;18\%. You test;100
TA;160 plants;0
TA;eats 200 J;30
TA;60 of species A;simp(60,40)
TA;31 go;chi([31,9],[1,1])
'''
def path(k):
    if k[0]=='C':return f'exams/books/clep-biology/{int(k[1:]):02d}-99.tex'
    if k[0]=='A':return f'exams/books/ap-biology/{int(k[1:]):02d}-99.tex'
    if k[0]=='T':return f"exams/books/{'clep' if k[1]=='C' else 'ap'}-biology/tests.tex"
    return f'exams/biology/{k}.tex'
def items(p):
    s=open(p).read()
    for m in re.finditer(r'\\(pr|q)(?=\{)',s):
        a,_=args(s,m.end(),3 if m[1]=='q' else 2);yield a[-2],a[-1],s[m.start():m.end()+900]
def first(t):
    t=t.replace('{,}','').replace('{','{').replace(' ','');t=re.sub(r'(?<=\d),(?=\d{3})','',t)
    m=re.search(r'-?\$?-?(?:\\frac\{?(\d+?)\}?\{?(\d+)\}?|(\d*\.?\d+))',t)
    if not m:return None,0
    sg=-1 if '-' in m[0] else 1
    if m[1]:
        g=re.search(r'\\frac(?:\{(\d+)\}|(\d))(?:\{(\d+)\}|(\d))',t);return sg*float(g[1] or g[2])/float(g[3] or g[4]),1e-9
    d=len(m[3].split('.')[1]) if '.' in m[3] else 0;return sg*float(m[3]),.5*10**-d+1e-9
bad=n=0
for l in C.strip().split('\n'):
    k,q,e=l.split(';');v=float(eval(e));hit=[]
    for Q,A,raw in items(path(k)):
        if q in Q or q in raw[:len(Q)+60] and q not in Q and '}{' in q:hit.append((Q,A))
    if not hit:bad+=1;print('NOT FOUND',l);continue
    ok=False
    for Q,A in hit:
        if '\\opts' in Q:c5='\\optsv' in Q;o,_=args(Q,Q.index('\\opts')+5+c5,5 if c5 else 4);A=o['ABCDE'.index(A[0])]
        if '=' in A:A=A.split('=')[-1]
        x,t=first(A);ok|=x is not None and abs(abs(x)-abs(v))<=t and (x<0)==(v<0)
    n+=1
    if not ok:bad+=1;print('LOOK',l,'->',v,'printed',[a[1][:60] for a in hit])
# written questions: every number in the scoring lists
def near(a,b,t=1e-9):assert abs(a-b)<=t,(a,b)
near(120-2*8,104);near(120+16,136);near(150-20,130);near(150+20,170)                       # AP practice 1
z=.2+.2*8/12;near(z,.333,.001);near(psi(1,.33,295),-8.1,.05)                                    # 2: line between (0.2, 8) and (0.4, -4)
near(.4/10,.04);near(.8/10,.08);near(.05/10,.005);near(9/1.5,6)                               # 3
near(10-2,8);near(10+2,12);near(3-1.2,1.8);near(3+1.2,4.2)                                   # 4
near(chi([165,35,33,167],[1]*4),174.3,.05);near(65**2*2+67**2*2,17428);near(68/400,.17);near(2/3*1/4,1/6)   # 5
near(160/.2,800)                                                                            # 6
for q,n_ in((.3,90),(.4,160),(.6,360)):near(sqrt(n_/1000),q)
near(2*.4*.6*1000,480);assert [a*b for a,b in((10,48),(20,40),(40,26),(80,8))]==[480,800,1040,640]   # 7, 8
near(10-1.6,8.4);near(10+1.6,11.6);near(5-.8,4.2);near(5+.8,5.8);near(4.8-1,3.8);near((150-60)/4,22.5);near(.4-.05,.35);near(2*.4*.6,.48)   # test 1
near(9-1.6,7.4);near(9+1.6,10.6);near(1.5-.6,.9);near(1.5+.6,2.1);near(5/10,.5);near(3/36,.08,.005);near(chi([24,6],[1,1]),10.8);near(810/5400,.15)
assert 9000-3600==5400 and 810-540==270 and 54-36==18                                        # test 2
# Hardy-Weinberg table 36, 48, 16 fits; 95-percent bars of the picture 10-14, 12-18, 23-29; 11.25, 8.9 and 7.5 percent transfers
near(100*.6**2,36);near(100*2*.6*.4,48);near(900/80,11.25);near(80/9,8.9,.05);near(6/.8,7.5)
print(n,'answers solved again,',bad,'to look at');sys.exit(bool(bad))
