# Every answer is recomputed below, then compared with the numbers printed in the .tex file.
import re,os,math
S=open(os.path.dirname(os.path.abspath(__file__))+'/../vol3/16-102.tex').read()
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
ADDED=(7, 11, 14)  # examples added later: E and X below count without them, ADD counts only them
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

E(1,rx(T((2,-3),(3,4))));E(2,(1,2),rx((1,2)),T(rx((1,2)),(2,0)));E(3,(3,1),rot((3,1),90),ry(rot((3,1),90)))
E(4,(4,1),ry((4,1)),T(ry((4,1)),(1,-3)));E(5,(4,1),T((4,1),(1,-3)),ry(T((4,1),(1,-3))))
for p in((-3,2),(-1,2),(-1,3)):E(6,p,T(p,(4,0)),rx(T(p,(4,0))))
g=lambda p:V('x',5)(V('x',1)(p));E(7,(2,3),g((2,3)));E(7,sub(g((2,3)),(2,3)));E(8,(5,2),rx((5,2)),ry(rx((5,2))));assert ry(rx((5,2)))==rot((5,2),180)
E(9,6,12);E(10,35,70);E(11,90,90,180)
Q(1,rx(T((1,5),(2,-3))));Q(2,T(ry((-4,2)),(0,6)));Q(3,T(rot((5,1),90),(1,1)));Q(4,rot(sw((3,8)),180));Q(5,rx(T((-2,4),(5,0))));Q(6,ry(T((3,-1),(0,-4))))
Q(7,ry(T((6,-2),(-1,5))));Q(8,T(ry((6,-2)),(-1,5)));Q(9,g((3,2)),sub(g((3,2)),(3,2)));h=V('y',5)(V('y',2)((4,1)));Q(10,h,sub(h,(4,1)))
Q(11,rx(ry((-3,7))),180);Q(12,2*9);Q(13,2*60);Q(14,30/2);Q(15,50/2)
# Added examples (numbers above are from before they were added):
ADD(1,T((2,4),(3,0)),rx(T((2,4),(3,0))));ADD(2,2*3)
ADD(3,(1,4),rot((1,4),90),rot(rot((1,4),90),180));assert rot((1,4),270)==(4,-1)
