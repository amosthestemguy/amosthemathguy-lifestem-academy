# Every answer is recomputed below, then compared with the numbers printed in the .tex file.
import re,os,math
S=open(os.path.dirname(os.path.abspath(__file__))+'/../vol3/17-106.tex').read()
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
ADDED=(5, 8, 14)  # examples added later: E and X below count without them, ADD counts only them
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
X(1,'%d'%(360-76));X(2,'%d'%(360-85));X(3,'%d'%(360-210));X(4,'%d'%(70+55));X(5,'=%d'%(360-270));x=360/12;E(6,3,30,3*x);E(6,4,30,4*x);E(6,5,30,5*x);x=360/12;E(7,2*x,3*x,7*x)
x=300/6;E(8,2*x,3*x+10,x+50);assert 6*x+60==360;X(9,'%d'%(180-48));x=175/7;E(10,4,x,10,4*x+10);E(10,3,x,-5,3*x-5);x=176/8;E(11,x);E(11,5*x+10,3*x-6);assert 5*x+10+3*x-6==180;E(12,180-65)
Q(1,110,250);Q(2,37);Q(3,360-305);Q(4,180);Q(5,360-95-140);Q(6,360-250);Q(7,62+49);Q(8,60,120,180);x=360/9;Q(9,2*x,3*x,4*x);x=240/8;Q(10,x);assert 8*x+120==360
Q(11,180-73);x=175/5;Q(12,2*x+15,3*x-10);assert 5*x+5==180;x=150/10;Q(13,6*x,4*x+30);assert 10*x+30==180;Q(14,28,152,28,152);Q(15,360/8)
# Added examples (numbers above are from before they were added):
ADD(1,360-100);ADD(2,360/12);ADD(2,5*360/12);ADD(3,180/3);ADD(3,120,60);assert 120==2*60 and 120+60==180
