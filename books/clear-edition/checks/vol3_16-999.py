# Every answer is recomputed below, then compared with the numbers printed in the .tex file.
import re,os,math
S=open(os.path.dirname(os.path.abspath(__file__))+'/../vol3/16-999.tex').read()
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
flat=lambda v:[float(z) for q in v for z in (flat(q) if isinstance(q,(tuple,list)) else [q])]
def E(i,*v):   # computed values v appear, in order, in the steps of example i
    a,b=nums(EX[i-1][1]),flat(v);assert any(all(abs(p-q)<1e-9 for p,q in zip(a[k:],b)) for k in range(len(a)-len(b)+1)),('ex',i,a,b)
def Q(i,*v):   # computed values v are the printed answer of practice i
    a,b=nums(PR[i-1][1]),flat(v);assert len(a)==len(b) and all(abs(p-q)<1e-9 for p,q in zip(a,b)),('pr',i,a,b)
def W(i,w): assert w in PR[i-1][1],('pr',i,PR[i-1][1],w)
def X(i,w): assert w in EX[i-1][1],('ex',i,w)
T=lambda p,v:(p[0]+v[0],p[1]+v[1])
sub=lambda q,p:(q[0]-p[0],q[1]-p[1])
rx=lambda p:(p[0],-p[1]); ry=lambda p:(-p[0],p[1]); sw=lambda p:(p[1],p[0]); ns=lambda p:(-p[1],-p[0])
def rot(p,a,c=(0,0)):
    s=round(math.sin(math.radians(a)));k=round(math.cos(math.radians(a)));x,y=sub(p,c);return (c[0]+x*k-y*s,c[1]+x*s+y*k)
V=lambda x,h:(lambda p:(2*h-p[0],p[1]) if x=='x' else (p[0],2*h-p[1]))
D=lambda p,k,c=(0,0):(c[0]+k*(p[0]-c[0]),c[1]+k*(p[1]-c[1]))

E(1,T((2,1),(6,8)));E(1,100,math.hypot(6,8));E(2,360,12,30);E(2,(15,0),rot((15,0),90));E(3,21,7,3);E(3,3,5,15);E(3,15,21,315)
Q(1,T((-3,4),(12,-5)),math.hypot(12,5));v=T((1,2),(-2,1));Q(2,T((4,2),v),v);Q(3,ry((6,2)));Q(4,V('x',4)((1,5)));Q(5,rot((8,3),-90));Q(6,360/5);Q(7,rx(T((2,1),(3,0))))
Q(8,2*4);Q(9,800/50,600/50);Q(10,2.5**2,160*2.5**2)
