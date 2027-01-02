# Every answer is recomputed below, then compared with the numbers printed in the .tex file.
import re,os,math
S=open(os.path.dirname(os.path.abspath(__file__))+'/../vol3/16-104.tex').read()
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

for p in((1,1),(3,1),(1,2)):E(1,p,D(p,2))
E(2,D((-2,5),2))
for p in((6,3),(-3,6),(-3,-3)):E(3,p,D(p,1/3))
E(4,D((3,-1),-2));E(5,D((3,2),3,(1,1)));E(6,D((6,8),.5,(2,-4)));E(7,D((9,10),.5,(1,2)));E(8,15,6,15/6);E(9,8,20,8/20)
E(10,3,4,12,3,7,21);E(10,2,12,21,2*(3*4+3*7));E(10,12,21,12*21);assert 66==3*2*(4+7) and 252==9*28;E(11,10*25)
Q(1,D((3,6),1/3));Q(2,D((4,-1),5));Q(3,D((4,4),-1));Q(4,D((-6,10),.5));Q(5,[D(p,2) for p in((-2,1),(2,1),(1,3))]);assert [D(p,3) for p in((1,1),(2,1),(2,2))]==[(3,3),(6,3),(6,6)];Q(6,3)
Q(7,D((5,3),2,(1,1)));Q(8,D((-2,7),3,(0,4)));Q(9,D((9,1),.5,(3,-5)));Q(10,D((8,10),1/3,(2,1)));Q(11,20/8);W(11,'enl');Q(12,9/12);W(12,'red');W(13,'not change')
Q(14,2*(10+16),10*16);Q(15,18*4,20*16);Q(16,70)
# Added examples (numbers above are from before they were added):
ADD(1,sub((5,2),(3,1)),(8,4),D((5,2),4,(3,1)));ADD(2,10/4);ADD(2,2.5,6,15);ADD(3,36);assert (2*9**.5)**2==9*4==36
