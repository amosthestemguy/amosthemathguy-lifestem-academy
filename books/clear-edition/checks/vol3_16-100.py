# Every answer is recomputed below, then compared with the numbers printed in the .tex file.
import re,os,math
S=open(os.path.dirname(os.path.abspath(__file__))+'/../vol3/16-100.tex').read()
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
ADDED=(5, 10, 11)  # examples added later: E and X below count without them, ADD counts only them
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
T=lambda p,v:(p[0]+v[0],p[1]+v[1])
sub=lambda q,p:(q[0]-p[0],q[1]-p[1])
rx=lambda p:(p[0],-p[1]); ry=lambda p:(-p[0],p[1]); sw=lambda p:(p[1],p[0]); ns=lambda p:(-p[1],-p[0])
def rot(p,a,c=(0,0)):
    s=round(math.sin(math.radians(a)));k=round(math.cos(math.radians(a)));x,y=sub(p,c);return (c[0]+x*k-y*s,c[1]+x*s+y*k)
V=lambda x,h:(lambda p:(2*h-p[0],p[1]) if x=='x' else (p[0],2*h-p[1]))
D=lambda p,k,c=(0,0):(c[0]+k*(p[0]-c[0]),c[1]+k*(p[1]-c[1]))

E(1,rx((5,2)));E(2,ry((5,2)));E(3,(3,7),sw((3,7)));E(4,(2,6),ns((2,6)));E(5,rx((3,-5)),ry((3,-5)),sw((3,-5)))
for p in((1,3),(4,3),(4,7)):E(6,p,ry(p))
E(7,V('x',2)((4,1)));E(8,V('y',1)((6,-2)))
for p in((1,1),(4,2),(2,5)):E(9,p,V('x',-1)(p))
E(10,(5-1)/2);assert V('y',2)((2,5))==(2,-1);E(11,(-3+7)/2);assert V('x',2)((-3,4))==(7,4);assert sw((2,9))==(9,2)
Q(1,rx((6,1)));Q(2,rx((-4,-7)));Q(3,ry((-4,-7)));Q(4,sw((8,-3)));Q(5,ns((3,7)));Q(6,ns((-5,1)))
Q(7,[rx(p) for p in((-3,1),(3,2),(1,4))]);Q(8,[sw(p) for p in((2,0),(5,1),(3,4))]);Q(9,V('x',1)((5,3)));Q(10,V('y',-1)((2,-4)));Q(11,V('x',-2)((-6,5)))
Q(12,(8+2)/2);Q(13,(-7-1)/2);assert ns((4,-6))==(6,-4);W(14,'y=-x');W(15,'again');Q(16,52)
# Added examples (numbers above are from before they were added):
ADD(1,ns((2,5)));ADD(2,V('y',5)((-2,3)));ADD(3,V('x',4)((1,2)))
