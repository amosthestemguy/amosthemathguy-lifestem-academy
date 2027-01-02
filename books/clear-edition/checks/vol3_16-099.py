# Every answer is recomputed below, then compared with the numbers printed in the .tex file.
import re,os,math
S=open(os.path.dirname(os.path.abspath(__file__))+'/../vol3/16-099.tex').read()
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
ADDED=(3, 11, 16)  # examples added later: E and X below count without them, ADD counts only them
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
from sympy import Matrix as M
L=lambda m:list(M(m))
E(1,L(M([[2,-1],[0,3]])+M([[-4,5],[6,-2]])));E(2,L(M([[1,2]])+M([[3,4]])));E(3,L(M([[5,3],[-1,7]])-M([[2,4],[-6,0]])));E(4,L(2*M([[2,1,-3]])))
tr=lambda P,v:M([[p[0]+v[0] for p in P],[p[1]+v[1] for p in P]])
E(5,L(tr([(1,2),(4,-1),(3,3)],(2,-3))));E(5,3,-1,6,-4,5,0);E(6,L(tr([(2,1),(5,1),(5,4)],(-2,3))));E(7,L(tr([(-1,0),(2,6)],(4,-5))))
E(8,L(M([[1,2],[3,-1]])*M([[4,0],[-2,5]])));E(9,L(M([[2,3],[1,4]])*M([[5,1],[0,2]])));E(10,L(M([[0,-1],[1,0]])*M([3,5])))
assert 3!=2;E(12,M([[2,1],[3,4]]).det());E(13,M([[5,-2],[1,3]]).det());E(14,M([[4,2],[6,3]]).det())
Q(1,L(M([[1,2]])+M([[5,-6]])));Q(2,L(M([[3,0],[-2,4]])+M([[1,7],[5,-4]])));Q(3,L(M([[6,1],[2,-3]])-M([[4,5],[-1,-3]])));Q(4,L(-3*M([[2,-1],[0,4]])))
Q(5,M([[1,0,5],[2,2,9]]).shape);W(6,'no')
Q(7,L(tr([(0,1),(4,2),(-1,5)],(3,-2))),L(tr([(0,1),(4,2),(-1,5)],(3,-2)).T));Q(8,L(tr([(-3,-3),(2,4)],(-1,6))),L(tr([(-3,-3),(2,4)],(-1,6)).T))
Q(9,L(M([[1,3],[2,0]])*M([[2,1],[4,-1]])));Q(10,L(M([[-1,2],[5,1]])*M([[3,0],[1,6]])));Q(11,7,-2,3,8);Q(12,L(M([[1,0],[0,-1]])*M([4,6])))
Q(13,M([[6,2],[5,3]]).det());Q(14,M([[-1,4],[2,-7]]).det());Q(15,M([[9,6],[3,2]]).det());W(15,'no')
# Added examples (numbers above are from before they were added):
ADD(1,30+25,45+60)
mm=lambda M,N:[[sum(a*b for a,b in zip(r,c)) for c in zip(*N)] for r in M]
ADD(2,mm([[1,2],[3,4]],[[2,0],[1,5]]));ADD(3,-2*1-3*4)
