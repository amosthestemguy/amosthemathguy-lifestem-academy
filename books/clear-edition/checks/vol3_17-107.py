# Every answer is recomputed below, then compared with the numbers printed in the .tex file.
import re,os,math
S=open(os.path.dirname(os.path.abspath(__file__))+'/../vol3/17-107.tex').read()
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
ADDED=(7, 11, 15)  # examples added later: E and X below count without them, ADD counts only them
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
leg=lambda c,a:math.sqrt(c*c-a*a)

X(1,'r=%d'%math.hypot(5,12));X(2,'r=%d'%math.hypot(8,15));E(2,2,17,34);X(4,'d=%d'%leg(10,8));X(5,'d=%d'%leg(10,6));E(6,leg(10,6),-leg(10,8),2);X(7,'2(12)=%d'%(2*leg(13,5)));E(8,2,5,2*leg(13,12))
x=15/3;E(10,5,x,-3,5*x-3);assert 5*x-3==2*x+12;x=12/2;E(11,4,x,2,4*x+2);assert 4*x+2==2*x+14;y=8/2;E(12,3,y,3*y);assert 3*y==y+8;X(3,'r=%d'%math.hypot(12,9));E(9,2,24,2*leg(25,7))
Q(1,math.hypot(3,4));Q(2,leg(25,24));Q(3,math.hypot(8,6));Q(4,math.hypot(24,10));Q(5,leg(17,8));Q(6,leg(5,4));Q(7,2*leg(15,9));Q(8,2*leg(25,24));assert 4*(36-4)==64*2;W(9,r'8\sqrt2');Q(10,18)
x=12/2;Q(11,6*x-5);assert 6*x-5==4*x+7;y=12/3;Q(12,y,5*y-2);assert 5*y-2==2*y+10;Q(13,7,14);Q(14,24,leg(13,5)-leg(13,12))
# Added examples (numbers above are from before they were added):
ADD(1,24/2);ADD(1,20**2-12**2,math.sqrt(20**2-12**2));ADD(2,29**2-21**2,20);ADD(2,2*20);ADD(3,40**2+9**2,math.hypot(40,9))
