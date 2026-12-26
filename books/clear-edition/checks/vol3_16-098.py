# Every answer is recomputed below, then compared with the numbers printed in the .tex file.
import re,os,math
S=open(os.path.dirname(os.path.abspath(__file__))+'/../vol3/16-098.tex').read()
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
ADDED=(4, 9, 12)  # examples added later: E and X below count without them, ADD counts only them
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

E(1,T((2,5),(3,-2)));E(2,T((-3,4),(0,5)));E(3,T((4,-1),(-6,3)))
for p in((1,2),(4,2),(1,5)):E(4,p,T(p,(-3,-4)))
for p in((-1,2),(3,4),(2,-1)):E(5,p,T(p,(-4,3)))
E(6,sub((4,7),(1,2)));E(7,sub((-3,1),(2,-5)));v=sub((1,3),(4,-2));E(8,v);E(8,(-2,0),T((-2,0),v))
E(9,sub((0,4),(5,-2)));E(10,25,math.hypot(4,-3));E(11,T((2,3),(-1,4)))
Q(1,T((1,6),(4,-5)));Q(2,T((-2,-3),(-1,8)));Q(3,T((0,0),(6,-1)));Q(4,-4,3);Q(5,sub((7,9),(2,1)));Q(6,sub((-2,-6),(3,-4)))
Q(7,sub((1,-2),(-3,1)));assert sub((3,-2),(-1,1))==sub((1,1),(-3,4))==(4,-3)
Q(8,[T(p,(-5,3)) for p in((1,2),(4,2),(4,6))]);Q(9,5,-3);Q(10,T((6,6),sub((-2,4),(3,-1))));Q(11,sub((2,2),(-3,7)))
Q(12,math.hypot(6,8));W(13,r'2\sqrt5');assert 2*2+4*4==4*5;Q(14,T((5,-2),(-8,6)));Q(15,7)
# Added examples (numbers above are from before they were added):
p=(3,-2);ADD(1,T(p,(-4,5)));ADD(2,sub((4,2),(1,6)));ADD(3,math.hypot(5,12))
