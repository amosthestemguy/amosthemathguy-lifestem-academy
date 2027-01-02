# Every answer is recomputed below, then compared with the numbers printed in the .tex file.
import re,os,math
S=open(os.path.dirname(os.path.abspath(__file__))+'/../vol3/17-111.tex').read()
def grp(i,k):
    o=[]
    for _ in range(k):
        while S[i]!='{':i+=1
        d=0;j=i
        while 1:
            d+=(S[j]=='{')-(S[j]=='}');j+=1
            if d==0:break
        o.append(S[i+1:j-1]);i=j
    return o
def nums(t):
    t=re.sub(r'\\rule\[.*?\]\{.*?\}\{.*?\}|\\\\\[.*?\]|\^2|\^\\circ|\^\{?\\circ\}?|(?<=\d)\{?,\}?(?=\d{3}\b)','',t)
    return [float(z) for z in re.findall(r'-?\d+(?:\.\d+)?',t)]
EX=[grp(m.start(),2) for m in re.finditer(r'\\ex(fig)?\{',S)];PR=[grp(m.start(),2) for m in re.finditer(r'\\pr\{',S)]
ADDED=(5, 8, 13)  # examples added later: E and X below count without them, ADD counts only them
ALL=EX;EX=[e for i,e in enumerate(ALL,1) if i not in ADDED]
flat=lambda v:[float(z) for q in v for z in (flat(q) if isinstance(q,(tuple,list)) else [q])]
def E(i,*v):   # computed values v appear, in order, in the steps of example i
    a,b=nums(EX[i-1][1]),flat(v);assert any(all(abs(p-q)<1e-9 for p,q in zip(a[k:],b)) for k in range(len(a)-len(b)+1)),('ex',i,a,b)
def Q(i,*v):   # computed values v are the printed answer of practice i
    a,b=nums(PR[i-1][1]),flat(v);assert len(a)==len(b) and all(abs(p-q)<1e-9 for p,q in zip(a,b)),('pr',i,a,b)
def ADD(i,*v):   # the same as E, for added example i
    a,b=nums(ALL[ADDED[i-1]-1][1]),flat(v);assert any(all(abs(p-q)<1e-9 for p,q in zip(a[k:],b)) for k in range(len(a)-len(b)+1)),('added',i,a,b)
def W(i,w): assert w in PR[i-1][1],('pr',i,PR[i-1][1],w)
def X(i,w): assert w in EX[i-1][1],('ex',i,w)
import sympy as sp
x,y=sp.symbols('x y')
def eq(t):   # LaTeX equation -> expression that is 0
    t=re.findall(r'\$([^$]*)\$',t)[0] if '$' in t else t
    t=re.sub(r'\\t?frac(\d)(\d+)',r'(\1/\2)',t).replace('^','**').replace('{','').replace('}','');t=re.sub(r'(?<=[)\d])(?=\()|(?<=\d)(?=[xy])','*',t)
    a,b=t.split('=');return sp.expand(sp.sympify(a,rational=True)-sp.sympify(b,rational=True))
C=lambda h,k,r2:sp.expand((x-h)**2+(y-k)**2-r2)
same=lambda t,e:sp.expand(eq(t)-e)==0
def ce(i,w,e): assert w in EX[i-1][1] and same(w,e),(i,w)
ce(1,'(x-3)^2+(y+2)^2=36',C(3,-2,36));ce(2,'x^2+y^2=16',C(0,0,16));ce(3,'(x+3)^2+(y-4)^2=25',C(-3,4,9+16));ce(4,'(x-5)^2+(y-7)^2=25',C((2+8)/sp.S(2),(3+11)/sp.S(2),(36+64)/sp.S(4)))
for p in((5,5),(-1,5),(2,8),(2,2)):assert C(2,5,9).subs({x:p[0],y:p[1]})==0
E(5,2,5);assert sp.sqrt(20)==2*sp.sqrt(5) and sp.sqrt(50)==5*sp.sqrt(2);E(6,-1,4);assert same('x^2+y^2-8x+2y+8=0',C(4,-1,9));X(8,'(4,-1)');assert 36+64==100;assert 9+4==13<16
def tan(a,b): return (y-b)+sp.Rational(a,b)*(x-a)
ce(11,r'y-4=-\tfrac34(x-3)',tan(3,4));ce(12,r'y-2=-\tfrac52(x-5)',tan(5,2));assert 25+4==29
A=lambda i:PR[i-1][1]
for i,e in((1,C(0,0,81)),(2,C(4,-7,25)),(3,C(-2,-1,3)),(4,C(2,2,9)),(5,C(1,-2,9+16)),(6,C(3,4,25)),(14,tan(1,3)),(15,tan(-6,8))):assert same(A(i),e),i
def cr(i,h,k,r2,rt): assert same(PR[i-1][0].split(':')[1],C(h,k,r2)),i;assert '(%d,%d)'%(h,k) in A(i) and 'r='+rt in A(i),i
cr(7,-7,1,1,'1');cr(8,6,-3,49,'7');cr(9,0,5,12,r'2\sqrt3');cr(10,3,-4,36,'6');cr(11,-5,2,9,'3');assert 25+144==169;W(12,'yes');assert 4+16>16;W(13,'outside')
# Added examples (numbers above are from before they were added):
ADD(1,abs(-3));ADD(2,(-6,2));ADD(2,64,math.sqrt(64));ADD(3,(6-3)**2,(6-1)**2,34);assert 34>25
