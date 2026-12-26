# Every answer is recomputed below, then compared with the numbers printed in the .tex file.
import re,os,math
S=open(os.path.dirname(os.path.abspath(__file__))+'/../vol3/17-110.tex').read()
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
ADDED=(5, 9, 14)  # examples added later: E and X below count without them, ADD counts only them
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
X(1,'x=%d'%(4*10/5));X(2,'x=%d'%(8*9/12));X(3,'x=%d'%(3*8/4));X(4,'x=%d'%math.sqrt(36));X(5,'y=%d'%(4*12/3-3));X(6,'x=%d'%(3*12/4-4));X(7,'%.1f'%(4*16/5));X(8,'t=%d'%math.sqrt(4*16));X(9,'x=%d'%(144/6-6));X(10,'w=%d'%(100/5));X(11,r'2\sqrt6');assert 3*8==4*6
Q(1,6*4/3);Q(2,5*6/10);Q(3,9*8/6);Q(4,math.sqrt(64));Q(5,4*10/5-5);Q(6,6*16/8-8);Q(7,3*20/6);Q(8,math.sqrt(3*12));Q(9,36/4-4);Q(10,225/9,225/9-9);Q(11,math.sqrt(5*20));assert 2*9==9*2;W(12,r'3\sqrt2')
# Added examples (numbers above are from before they were added):
ADD(1,6*6/3);ADD(1,3,12,15);ADD(2,5*(5+7));ADD(2,(60-36)/6);ADD(3,9**2/3);ADD(3,27-3)
