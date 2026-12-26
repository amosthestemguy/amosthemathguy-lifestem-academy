# Every answer is recomputed below, then compared with the numbers printed in the .tex file.
import re,os,math
S=open(os.path.dirname(os.path.abspath(__file__))+'/../vol3/16-103.tex').read()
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
ADDED=(6, 9, 11)  # examples added later: E and X below count without them, ADD counts only them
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
# Shapes and letters (examples 6-10, practice 6-14) were checked by eye against the pictures; the cross, rhombus, kite and arrow are also tested here.
def sym(P):   # lines through the center of the box (every half degree) and smallest turn
    s=lambda Z:sorted((round(x,4)+0.,round(y,4)+0.) for x,y in Z);c=(sum(x for x,_ in P)/len(P),sum(y for _,y in P)/len(P));P=[(x-c[0],y-c[1]) for x,y in P]
    li=sum(s([(x*math.cos(2*a)+y*math.sin(2*a),x*math.sin(2*a)-y*math.cos(2*a)) for x,y in P])==s(P) for a in [math.radians(t/2) for t in range(0,360)])
    tu=[t for t in range(1,360) if s([(x*math.cos(math.radians(t))-y*math.sin(math.radians(t)),x*math.sin(math.radians(t))+y*math.cos(math.radians(t))) for x,y in P])==s(P)]
    return li,len(tu)+1
reg=lambda n:[(math.cos(2*math.pi*i/n+math.pi/2),math.sin(2*math.pi*i/n+math.pi/2)) for i in range(n)]
for n in(3,4,5,6,8,10,12):assert sym(reg(n))==(n,n)
E(1,360,4,90);E(2,360,3,120);E(3,360,5,72);E(4,360,6,60);E(5,360,24,15)
assert sym([(-1.6,-.9),(1.6,-.9),(1.6,.9),(-1.6,.9)])==(2,2);assert sym([(-1.7,-.75),(.9,-.75),(1.7,.75),(-.9,.75)])==(0,2);assert sym([(-1.6,-.75),(1.6,-.75),(.8,.75),(-.8,.75)])==(1,1)
Q(1,8,360/8);Q(2,10,360/10);Q(3,12,360/12);Q(4,360/40);Q(5,360/18)
assert sym([(0,.8),(1.3,0),(0,-.8),(-1.3,0)])==(2,2);Q(6,2,2,180);assert sym([(0,.7),(.8,.1),(0,-1.2),(-.8,.1)])==(1,1);Q(7,1)
w,r=.35,1.;assert sym([(w,w),(w,r),(-w,r),(-w,w),(-r,w),(-r,-w),(-w,-w),(-w,-r),(w,-r),(w,-w),(r,-w),(r,w)])==(4,4);Q(8,4,4,90)
assert sym([(-1.4,-.3),(.3,-.3),(.3,-.8),(1.4,0),(.3,.8),(.3,.3),(-1.4,.3)])==(1,1);Q(9,1);assert sym([(0,3),(1,0),(-1,0)])==(1,1);Q(10,1);assert sym([(0,0),(4,0),(1,2)])==(0,1);Q(11,0)
# Added examples (numbers above are from before they were added):
ADD(1,360/16);ADD(3,360/8,90,90/45,45)
