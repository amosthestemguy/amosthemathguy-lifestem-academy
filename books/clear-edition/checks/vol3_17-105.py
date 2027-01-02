# Every answer is recomputed below, then compared with the numbers printed in the .tex file.
import re,os,math
S=open(os.path.dirname(os.path.abspath(__file__))+'/../vol3/17-105.tex').read()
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
ADDED=(6, 7, 15)  # examples added later: E and X below count without them, ADD counts only them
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

X(1,'PT=%d'%leg(13,5));X(2,'PT=%d'%leg(10,6));X(3,'OP=%d'%math.hypot(9,12));X(4,'r=%d'%leg(26,24));X(5,r'2\sqrt{21}');assert 100-16==4*21
assert 7**2+24**2==25**2;X(6,'Yes');assert 25+144!=14**2;X(7,'No');assert 15**2+20**2==25**2;X(8,'Yes')
x=14/2;E(9,3,x,4,3*x+4);assert 3*x+4==5*x-10;x=12/2;E(10,4,x,-3,4*x-3);assert 4*x-3==2*x+9;E(11,4,6,10);E(11,6,8,14);E(11,8,4,12);E(12,360-180-50)
Q(1,leg(17,8));Q(2,math.hypot(5,12));Q(3,math.hypot(12,16));Q(4,leg(29,20));Q(5,leg(41,40));assert 81-9==36*2;W(6,r'6\sqrt2')
assert 100+576==26**2;W(7,'yes');assert 64+100!=169;W(8,'no');Q(9,90);x=20/4;Q(10,x);assert 2*x+7==6*x-13;x=20/4;Q(11,x,7*x-4);assert 7*x-4==3*x+16;Q(12,180-64);Q(13,180-105);Q(14,3+5,3+7,5+7,2*15)
# Added examples (numbers above are from before they were added):
ADD(1,37**2-12**2,math.sqrt(37**2-12**2));ADD(2,16+4);ADD(2,20**2-16**2,12);assert 12*12==144;ADD(3,360-90-90-118)
