# Every answer is recomputed below, then compared with the numbers printed in the .tex file.
import re,os,math
S=open(os.path.dirname(os.path.abspath(__file__))+'/../vol3/16-101.tex').read()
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
ADDED=(5, 6, 15)  # examples added later: E and X below count without them, ADD counts only them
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

E(1,rot((4,1),90));E(2,(4,1),rot((4,1),180));E(3,(4,1),rot((4,1),270));E(4,(3,0),rot((3,0),90));
for a in(90,180,270):E(5,rot((4,-3),a))
E(6,(2,5),rot((2,5),-90))
for p in((1,2),(4,2),(4,5)):E(7,p,rot(p,90))
for p in((1,1),(3,1),(3,4)):E(8,p,rot(p,180))
E(9,rot((-3,1),90));assert rot((2,-3),90)==(3,2);E(10,3,2);assert rot((-1,6),180)==(1,-6);E(12,rot((5,2),90,(1,1)))
Q(1,rot((1,4),90));Q(2,rot((-2,5),90));Q(3,rot((3,0),180));Q(4,rot((-6,2),180));Q(5,rot((1,4),270));Q(6,rot((-3,-7),270));Q(7,rot((0,5),-90));Q(8,0,0)
Q(9,[rot(p,90) for p in((1,1),(5,1),(2,4))]);Q(10,[rot(p,180) for p in((2,-1),(4,3),(0,5))]);Q(11,[rot(p,270) for p in((-1,2),(-4,2),(-4,6))])
Q(12,-5,8,180);assert rot((5,-8),180)==(-5,8);assert rot((6,1),270)==(1,-6);Q(13,270,90);assert rot((-2,3),90)==(-3,-2);Q(14,90)
Q(15,rot((4,6),90,(2,3)));Q(16,rot((7,1),180,(3,2)))
# Added examples (numbers above are from before they were added):
ADD(1,rot((2,7),90));assert rot((2,7),-90)==(7,-2);ADD(2,rot((8,6),90));ADD(3,rot((4,3),180,(1,1)))
