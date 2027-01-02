# Every answer is recomputed below, then compared with the numbers printed in the .tex file.
import re,os,math
S=open(os.path.dirname(os.path.abspath(__file__))+'/../vol3/17-999.tex').read()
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
r=(12**2+8**2)/16;X(1,'r=%d'%r);assert 12**2+(r-8)**2==r**2;assert 3962**2==15697444 and 3960**2==15681600;X(2,'%d'%round(math.sqrt(3962**2-3960**2)));assert 25+16==41<64;X(3,'yes')
Q(1,math.sqrt(13000**2-5000**2));Q(2,math.sqrt(15**2-9**2));x=10/2;Q(3,3*x+2);assert 3*x+2==5*x-8;Q(4,360*5/8);Q(5,4*30);Q(6,math.sqrt(25**2-15**2));r=(20**2+10**2)/20;Q(7,r);assert 20**2+(r-10)**2==r**2
Q(8,96/2);Q(9,60*40/30);assert 49+49==98<100;W(10,'(x+4)^2+(y-6)^2=100');W(10,'98<100')
