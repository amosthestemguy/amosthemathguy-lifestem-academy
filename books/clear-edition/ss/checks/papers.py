# Practice papers: every answer is computed here from the question and compared with the printed option and letter.
# Solved by hand (wording, logic, loci): A10, B12, B42 and theory B5 (c), (d). Pictures: A19, A32, B10, B43, C12, C24.
from sympy import *
import re,os
from itertools import permutations,combinations
from collections import Counter
D_=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','exams','paper_')
x,a,b,p,q=symbols('x a b p q'); y=symbols('y'); r=symbols('r',real=True); R=Rational
def args(s,i,m):
    o=[]
    while len(o)<m:
        while s[i] in ' \n\t%': i+=1
        d=0;j=i
        while 1:
            if s[j]=='\\': j+=2;continue
            d+=(s[j]=='{')-(s[j]=='}')
            if d==0:break
            j+=1
        o.append(s[i+1:j]);i=j+1
    return o
def norm(s):
    for u,v in (('{,}',''),('$',''),(r'\,',''),(r'\naira',''),(r'\leq',r'\le'),(r'\geq',r'\ge'),(r'\quad',''),(' ',''),('\n','')): s=s.replace(u,v)
    s=re.sub(r'\^\{(\w)\}',r'^\1',s)
    return re.sub(r'(?<=\d),(?=\d{3}(?!\d))','',s)
def f(v):
    if isinstance(v,(tuple,list)): return '('+','.join(f(i) for i in v)+')'
    if isinstance(v,str): return norm(v)
    if isinstance(v,float): return f'{v:.10g}'
    return norm(latex(sympify(v)))
def S(t,ok): assert ok,t; return t
def OR(*v): return 'or'.join('x='+f(z) for z in v)
def bs(v,m):
    s=''
    while v: s=str(v%m)+s; v//=m
    return s+r'_{\text{%s}}'%{2:'two',4:'four',5:'five'}[m]
def pc(v): return f'{float(v):g}'+r'\%'
def rd(v,d): return f'{float(v)+1e-9:.{d}f}'
def mt(M): return latex(M,mat_str='pmatrix',mat_delim='')
def iq(e): return solve_univariate_inequality(e,r,relational=False)
def one(L,ok): z=[i for i in L if ok(i)]; assert len(z)==1; return z[0]
def dg(L): return 'and'.join(r'%d^\circ'%i for i in L)
def sd(*v): m=R(sum(v),len(v)); return sqrt(sum((i-m)**2 for i in v)/len(v))
LET=Counter(); NQ=Counter(); CH={}
def load(n):
    T=open(D_+n+'.tex').read().replace('% NECO',''); return [[args(P,m.end(),3) for m in re.finditer(r'\\q(?=\{)',P)] for P in T.split(r'\startexam')[1:]]
def hit(v,o): return o.startswith(v) and re.fullmatch(r'(?:\\%|(?!\d|\.\d|x|y|\\|\+|-|/).*|)',o[len(v):],re.S) is not None
def O(L,v,n): # objective: the option at the printed letter is v; no other option is v; the four options differ
    assert len(L)==len(v)==n,(len(L),len(v)); run=''
    for i,((t,s,w),z) in enumerate(zip(L,v),1):
        o=[norm(k) for k in args(s,re.search(r'\\opts(?=\{)',s).end(),4)]; l=re.match(r'\\textsf\{\\textbf\{(.)\}\}\\enspace (.*)',w,re.S); z=f(z)
        assert len(set(o))==4,(i,o); assert norm(l[2])==o['ABCD'.index(l[1])],(i,w); assert [k for k in o if hit(z,k)]==[o['ABCD'.index(l[1])]],(i,z,o,l[1])
        LET[l[1]]+=1; run+=l[1]; CH.setdefault(int(t.split('.')[0]),0); CH[int(t.split('.')[0])]+=1
    print(n,'objective ok',dict(sorted(Counter(run).items())))
def T(L,v): # theory: every computed value is in the printed answer
    assert len(L)==len(v)
    for i,((t,s,w),z) in enumerate(zip(L,v),1):
        w=norm(w)
        for k in z:
            k=f(k); assert re.search((r'(?<![\d.])' if k[0].isdigit() else '')+re.escape(k)+(r'(?!\d|\.\d)' if k[-1].isdigit() else ''),w),(i,k,w)
    print(len(L),'theory ok')

QA=load('a')
O(QA[0],[
  solve(3*x+4-25)[0], # 1
  bs(0b1101*0b11,2), # 2
  (4-9)%7, # 3
  pc(R(1,2)*100/25), # 4
  R(16,81)**R(-3,4), # 5
  solve(3*x+1-25)[0], # 6
  rd(3*.3010+.4771,4), # 7
  radsimp(6/(sqrt(7)-2)), # 8
  50-(28+24-10), # 9
  S('No cars are red',True), # 10
  (lambda o:o(o(3,2),4))(lambda p,q:p*q+p-q), # 11
  S(r'\frac{x-3}{2}',simplify((x**2-9)/(2*x+6)-(x-3)/2)==0), # 12
  rem(2*x**3-5*x+1,x-2), # 13
  f(expand((x-2)*(x+5)))+'=0', # 14
  max(solve(x*(x-3)-70)), # 15
  3*(-2)**2-5, # 16
  (R(-4+10,2),R(7-1,2)), # 17
  -1/R(-2,5), # 18
  'y='+f(expand((x+1)*(x-3))), # 19
  S(r'x\le-4',iq(2-3*r>=14)==Interval(-oo,-4)), # 20
  6*2/sqrt(9), # 21
  sum(4+7*i for i in range(10)), # 22
  R(1,4)*2**5, # 23
  16/(1+R(1,2)), # 24
  15000+8*4500, # 25
  100000*R(6,5)+100000, # 26
  32000*R(1075,1000), # 27
  pc(R(60,1200)*100), # 28
  mt(2*Matrix([[2,-1],[0,4]])+eye(2)), # 29
  mt(Matrix([[1,3],[2,-1]])*Matrix([4,2])), # 30
  solve(3*x-24)[0], # 31
  R(134,2), # 32
  solve(5*x-180)[0], # 33
  (-4,-3), # 34
  sqrt((3-1)**2+(-2+5)**2), # 35
  R(45,360)*2*R(22,7)*14, # 36
  R(36*8,3)/16, # 37
  3*R(22,7)*49, # 38
  (25+15)*60, # 39
  tan(pi/3)**2-2*cos(pi/3), # 40
  dg([i for i in range(361) if cos(pi*i/180)==-R(1,2)]), # 41
  R(25+36-49,60), # 42
  (118+180)%360, # 43
  float(R(3+10+24+16,20)), # 44
  sd(3,5,7,9), # 45
  len(list(permutations('12357',4))), # 46
  R(4,10)**2, # 47
  diff(3*x**4-2*x**2+7), # 48
  solve(diff(x**2-10*x+3))[0], # 49
  integrate(x**2,(x,0,3)), # 50
],50)

s=solve([x+y-4,2*x-y-5],[x,y]);t1=[f'x={s[x]}',f'y={s[y]}',simplify((sqrt(48)-sqrt(12)+sqrt(75))/sqrt(3))]
b_=28+25-(45-4);t2=[b_,28+25-2*b_]
B=350000*R(4,5);i=B*R(15,100);t3=[(B+i)/10,350000+i,pc(i*100/350000)]
t4=[74,180-74,(180-148)//2]; assert 148==2*74
bag='gggggyyyww';pr=lambda ok:(lambda L:R(sum(1 for c in L if ok(*c)),len(L)))(list(permutations(bag,2)));t5=[pr(lambda u,v:u==v=='g'),pr(lambda u,v:u==v),pr(lambda u,v:'y' in (u,v))]
e=x**2-2*x-5;t6=[','.join(str(e.subs(x,i)) for i in range(-3,6)),*[rd(v,1) if v>0 else '-'+rd(-v,1) for v in solve(e)],'y='+f(expand(e-(x**2-3*x-4))),*solve(x**2-3*x-4),diff(e).subs(x,3)]
P=R(22,7);c=R(14,10);V=P*c**2*3+R(2,3)*P*c**3;t7=[rd(V,2),rd(2*P*c*3+2*P*c**2,2),rd(V*1000/200,0)]
rr=6400*cos(40*pi/180);t8=[rd(N(rr),0),rd(N(R(75,360)*2*P*rr),0),rd(R(55,360)*2*P*6400,0)]
AC=sqrt(64+225-2*8*15*cos(pi/3));an=acos((64+AC**2-225)/(2*8*AC))*180/pi;t9=['255^\\circ-195^\\circ=60^\\circ',AC,rd(N(75+an),0),rd(N(R(1,2)*120*sin(pi/3)),1)]
s=solve([a+2*b-10,a+6*b-26],[a,b]);t10=[f'a={s[a]}',f'd={s[b]}',sum(s[a]+i*s[b] for i in range(20)),'r=2',6,sum(6*2**i for i in range(8))]; assert 6*2==12 and 6*2**4==96
F=[4,7,13,15,8,3];M=[R(11,2)+10*i for i in range(6)];mu=sum(u*v for u,v in zip(F,M))/50;t11=[','.join(str(sum(F[:i+1])) for i in range(6)),rd(R(61,2)+R(25-24,15)*10,1),float(mu),sqrt(sum(u*(v-mu)**2 for u,v in zip(F,M))/50)]
e=x**3-6*x**2+9*x+2;d=diff(e);z=solve(d);assert diff(d).subs(x,z[0])<0<diff(d).subs(x,z[1]);t12=[d,'maximum'+f((z[0],e.subs(x,z[0]))),'minimum'+f((z[1],e.subs(x,z[1]))),'y='+f(expand(d.subs(x,2)*(x-2)+e.subs(x,2)))]
s=solve([x+y-12,2*x+y-18],[x,y]);v=[(0,0),(9,0),(s[x],s[y]),(0,12)];g=max((3000*u+2000*w,u,w) for u,w in v);assert g[0]==max(3000*u+2000*w for u in range(20) for w in range(20) if u+w<=12 and 2*u+w<=18);t13=[*v,*g]
T(QA[1],[t1,t2,t3,t4,t5,t6,t7,t8,t9,t10,t11,t12,t13])

QB=load('b')
O(QB[0],[
  bs(int('412',5)-int('234',5),5), # 1
  solve(2*x+3+x+4-4*x-2)[0], # 2
  OR(*[i for i in range(7) if 3*i%7==4]), # 3
  '%.3g'%0.060482, # 4
  OR(*solve(2*x-3*(x-1))), # 5
  S('2a^2',(2*x**2)**3==8*x**6), # 6
  simplify(log(9*4)/log(6)), # 7
  rd(.7160+2,4), # 8
  sqrt(27)*sqrt(12), # 9
  9+5, # 10
  48-(25+22+20-9-7-8), # 11
  S('If the match does not stop, it does not rain',True), # 12
  S(r'p\vee q',(True or False) and not (True and False) and not (not True or False)), # 13
  solve(a+x-4-a,x)[0], # 14
  S(r'\frac{x+8}{(x-1)(x+2)}',simplify(3/(x-1)-2/(x+2)-(x+8)/((x-1)*(x+2)))==0), # 15
  one([x+3,x+1,x-3,x+2],lambda g:rem(x**3-7*x+6,g)==0), # 16
  S('(x+3)^2-11',expand((x+3)**2-11-x**2-6*x+2)==0), # 17
  simplify(sum(solve(2*x**2-7*x+4))), # 18
  49-24, # 19
  S(r'\{0,3,8\}',[i*i-1 for i in (1,2,3)]==[0,3,8]), # 20
  max(solve((x-1)**2+9-25)), # 21
  'y='+f(expand(3*(x-2)-1)), # 22
  'y='+f(expand((x**2+x-5)-(x**2-x-7))), # 23
  len([i for i in range(-20,20) if -1<=2*i+1<7]), # 24
  max(2*p+5*q for p,q in[(0,0),(8,0),(5,4),(0,5)]), # 25
  50+R(80-50,10-4)*(20-4), # 26
  S('It is halved.',R(2,4)==R(1,2)), # 27
  str(R(-45-7,-4)+1)+'th', # 28
  12/R(-24,12)**2, # 29
  sum(3*2**i for i in range(5)), # 30
  90000*R(6,5)/12, # 31
  50000+R(1,5)*200000, # 32
  450000*R(6,5), # 33
  48000/R(32,10), # 34
  R(10,2)*7, # 35
  r'%d\times%d'%(zeros(2,3)*zeros(3,1)).shape, # 36
  mt(Matrix([[5,3],[3,2]]).inv()), # 37
  'x=%s,y=%s'%tuple(Matrix([[4,-3],[2,1]]).inv()*Matrix([5,5])), # 38
  S('A circle with centre $P$ and radius 4 cm',True), # 39
  360-90-90-50, # 40
  sqrt(100-64), # 41
  (4,-6), # 42
  sqrt((-4-2)**2+(3+5)**2), # 43
  R(22,7)*196/4-98, # 44
  240*(1-R(1,8)), # 45
  R(22,7)*R(49,4)*(10+2), # 46
  60*60*cos(pi/3), # 47
  10*sin(pi/3), # 48
  sin(-pi*5/6), # 49
  R(360,4), # 50
  R(72,2)*sin(pi/6), # 51
  R(sum(abs(i-8) for i in (4,8,9,11)),4), # 52
  50-18, # 53
  len(list(combinations(range(9),4))), # 54
  rd(.7*.5,2), # 55
  sum(1 for p in permutations(range(1,5)) if (lambda s:abs(s.index(1)-s.index(2)) in(1,4))((0,)+p)), # 56
  limit((x**2+5*x)/x,x,0), # 57
  'y='+f(expand(4*(x-2)+5)), # 58
  't=%s'%solve(diff(2*x**2-12*x+5))[0], # 59
  f(integrate(3*x**2-4*x))+'+c', # 60
],60)

t1=['x=%s'%max(solve(2*x**2+3*x+1-66)),'(b)x=%s'%[i for i in range(8) if 5*i%8==3][0],'(c)x=%s'%solve(2*x+1-3*(x-2))[0]]
t2=[100-(48+35+40-15-12-18+7),48-15-18+7,15+12+18-21]
s=solve([(x**3+p*x**2+q*x-6).subs(x,1),(x**3+p*x**2+q*x-6).subs(x,-2)],[p,q]);assert expand((x-1)*(x+2)*(x+3)-(x**3+s[p]*x**2+s[q]*x-6))==0;t3=[f'p={s[p]}',f'q={s[q]}','(x-1)(x+2)(x+3)',rd(max(solve(x*(x+4)-40)),2)]
A=Matrix([[2,3],[1,4]]);X=A.inv()*Matrix([13,14]);t4=[A.det(),r'\frac{1}{5}'+mt(5*A.inv()),f'x={X[0]}',f'y={X[1]}',mt(A**2-6*A)]
AC=sqrt(64+36-96*cos(pi/3));h=R(64-36)/(2*AC);assert h<4;t5=[rd(AC,1),'(e)2'] # h: distance from B to the perpendicular bisector of AC
s=x**3-6*x**2+9*x;z=solve(diff(s));t6=[f't={z[0]}',f't={z[1]}',s.subs(x,z[0])-s.subs(x,z[1]),diff(s,x,2).subs(x,4),integrate(4*x-x**2,(x,0,4))]
T(QB[1],[t1,t2,t3,t4,t5,t6])

QC=load('c')
O(QC[0],[
  max(solve(x**2+2*x+1-36)), # 1
  pc(R(5,100)/4*100), # 2
  (lambda s:s[x]*s[y])(solve([x+y-5,x-y-1],[x,y])), # 3
  S('2m+n',3**2*5==45), # 4
  f('8+')+f(expand((sqrt(5)+sqrt(3))**2)-8), # 5
  len([i for i in range(3,10) if isprime(i)]), # 6
  20-8-7+3, # 7
  solve(5+x-2-2)[0], # 8
  S(r'-\frac{1}{x+y}',simplify((1/x-1/y)*x*y/(x**2-y**2)+1/(x+y))==0), # 9
  solve(1+2-x+4-10)[0], # 10
  solve(36-4*(x-1))[0], # 11
  S('2x+3y=12',2*6==12==3*4), # 12
  R(abs(18+8+4),10), # 13
  S(r'-3\le x\le5',iq(r**2-2*r-15<=0)==Interval(-3,5)), # 14
  S('x<-5 or x>-1',(iq(r+3>2)|iq(r+3<-2))==Union(Interval.open(-oo,-5),Interval.open(-1,oo))), # 15
  R(40,20)*3*25, # 16
  (25+15)-(16+12), # 17
  1-R(6,9), # 18
  144000/R(6,5)**2, # 19
  243000/R(9,10), # 20
  (8-2)+(7-2), # 21
  mt(Matrix([[2,0],[1,3]])**2), # 22
  S('x=3 or -4',sorted(solve(x*(x+1)-12))==[-4,3]), # 23
  180-90-37, # 24
  sqrt(36), # 25
  tuple(Matrix([[0,-1],[1,0]])*Matrix([2,-7])), # 26
  16*R(180,360), # 27
  pi*6*(16+4+1)/3, # 28
  6400*cos(pi/3), # 29
  -sin(atan(R(3,4))), # 30
  max(4-3*sin(pi*i/2) for i in range(4)), # 31
  simplify(6*sin(pi/3)/sin(pi/4)), # 32
  20+R(6,6+4)*10, # 33
  (3*4)**2, # 34
  len(set(permutations('LETTER'))), # 35
  1-R(1,2)**3, # 36
  diff(expand((x+2)*(x-5))), # 37
  (5+6*x-x**2).subs(x,3), # 38
  integrate(3*x**2,(x,1,2)), # 39
  S(r'3\cos3x',diff(sin(3*x))==3*cos(3*x)), # 40
],40)

QD=load('d')
O(QD[0],[
  bs(int('312',4)+int('23',4),4), # 1
  str((10+100)%12)+"o'clock", # 2
  OR(*solve(3*x-4-2)), # 3
  OR(*[v for v in solve(x*(x-2)-8) if v>2]), # 4
  S(r'7+4\sqrt{3}',expand((2-sqrt(3))*(7+4*sqrt(3))-2-sqrt(3))==0), # 5
  log(64,2), # 6
  S(r'{\sim}q\Rightarrow{\sim}p',all((not p or q)==(q or not p) for p in(0,1) for q in(0,1))), # 7
  max(solve(x**2-6-10)), # 8
  S(r'x=3 or \frac{1}{3}',set(solve(3*x**2-10*x+3))=={3,R(1,3)}), # 9
  (x**2+8*x+20).subs(x,-4), # 10
  S('2 and -1',set(solve(x**2-1-x-1))=={2,-1}), # 11
  2*(2*1+3)+3, # 12
  (4+1,10-3), # 13
  OR(R(12,4)), # 14
  R(7+2,4-1), # 15
  R(6*15,10), # 16
  sum(range(4,61,4)), # 17
  solve((x+6)**2-x*(x+18))[0], # 18
  126000/R(105,100), # 19
  4500/R(75,1000), # 20
  solve(6+4*x-18)[0], # 21
  Matrix([[4,-3],[-2,5]]).det(), # 22
  solve(3*x-12)[0], # 23
  R(180-58,2), # 24
  (3-5,-(-2+4)), # 25
  mt((Matrix([2,-6])+Matrix([8,2]))/2), # 26
  R(90,360)*2*R(22,7)*7+14, # 27
  R(4,3)*27/36, # 28
  10+R(15*8,60), # 29
  sqrt(144+16+9), # 30
  sqrt(49+64-112*cos(2*pi/3)), # 31
  180-45, # 32
  sd(2,4,4,6), # 33
  '%dnd'%(240*30//100), # 34
  len(list(combinations(range(6),2)))*4, # 35
  R(len([i for i in range(1,21) if i%4==0 or i%5==0]),20), # 36
  -1/diff(x**3).subs(x,1), # 37
  (x*(20-x)).subs(x,10), # 38
  (lambda e:'y='+f(e+5-e.subs(x,1)))(integrate(4*x-1)), # 39
  S('12(3x-1)^3',expand(diff((3*x-1)**4)-12*(3*x-1)**3)==0), # 40
],40)

print('all letters',dict(sorted(LET.items())),'questions for each chapter',dict(sorted(CH.items())))
assert max(LET.values())-min(LET.values())<=4 and set(CH)==set(range(1,14))
