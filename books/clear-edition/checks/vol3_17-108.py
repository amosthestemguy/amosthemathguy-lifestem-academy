# Every answer is recomputed below, then compared with the numbers printed in the .tex file.
import re,os,math
S=open(os.path.dirname(os.path.abspath(__file__))+'/../vol3/17-108.tex').read()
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
ADDED=(4, 10, 14)  # examples added later: E and X below count without them, ADD counts only them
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
X(1,'%d'%(110/2));E(2,2,48,96);X(3,'%d'%(70/2));E(4,80,40);x=20/2;E(5,3,x,5,3*x+5);assert 2*(3*x+5)==8*x-10;X(6,'%d'%(90-28));X(7,'%d'%(90-34));x=85/5;E(8,2*x+5);E(8,2*x+5,3*x)
X(9,'=%d'%(180-95));X(9,'=%d'%(180-78));x=175/5;E(10,2*x+10,3*x-5);assert 5*x+5==180;X(10,'=%d'%(180-65));E(11,180-90,180-120)
Q(1,130/2);Q(2,84);Q(3,156/2);Q(4,46);Q(5,51);Q(6,140/2);x=15;assert 2*(2*x+6)==5*x-3;Q(7,x,2*x+6);Q(8,90-40);Q(9,90-71,90);Q(10,math.hypot(6,8));Q(11,180-70,180-105);Q(12,180-97,180-88)
x=168/6;Q(13,x,4*x+8,2*x+4);assert 6*x+12==180;Q(14,85,100,185);assert 185!=180
# Added examples (numbers above are from before they were added):
ADD(1,144/2);ADD(2,22/2);ADD(3,75+105);assert 360-75-92-105+92==180
