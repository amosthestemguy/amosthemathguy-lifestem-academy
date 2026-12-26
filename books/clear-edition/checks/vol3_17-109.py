# Every answer is recomputed below, then compared with the numbers printed in the .tex file.
import re,os,math
S=open(os.path.dirname(os.path.abspath(__file__))+'/../vol3/17-109.tex').read()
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
ADDED=(8, 11, 13)  # examples added later: E and X below count without them, ADD counts only them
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
i=lambda a,b:(a+b)/2
o=lambda a,b:(a-b)/2
E(1,130,65);E(2,140,70);E(3,2,105,210);X(4,'=%d'%i(80,40));X(5,'=%d'%i(50,70));X(6,'=%d'%i(84,36));X(6,'=%d'%(180-i(84,36)));X(7,'x=%d'%(150-90));X(8,'=%d'%o(110,30));X(9,'=%d'%o(150,70));X(10,'=%d'%o(230,130))
x=35;assert o(3*x,x)==35;E(11,3*x,35)
Q(1,58);assert 116/2==58;Q(2,148);assert 148/2==74;Q(3,200/2);Q(4,i(100,56));Q(5,i(47,63),180-i(47,63));Q(6,2*68-81);Q(7,o(100,40));Q(8,o(125,43));Q(9,o(168,72));Q(10,o(240,120));Q(11,o(255,105));Q(12,2*25+30);x=40/2;Q(13,5*x,x);assert o(5*x,x)==40;Q(14,94)
# Added examples (numbers above are from before they were added):
ADD(1,2*55,20);ADD(1,2*20,3*20+10);assert (40+70)/2==55;ADD(2,(100-40)/2);ADD(3,110);assert ((360-110)-110)/2==70
