from _c10 import *
# Pictures: every line is drawn from the end points tested here; the marked points are the solutions.
ex,pr=load('10-10'); assert (len(ex),len(pr))==(7,12); x,y=symbols('x y'); src=open(os.path.join(H,'..','topics','10-10.tex')).read()
S=lambda q:solve(system(q),[x,y],dict=True)
for i,s in zip(range(4),[(2,1),(2,3),(3,2),(2,2)]): assert S(ex[i][0])==[{x:s[0],y:s[1]}]
assert [5-v for v in(0,2,4)]==[5,3,1] and [v+1 for v in(0,2,4)]==[1,3,5] and [8-2*v for v in(0,2,4)]==[8,4,0]
assert [v-1 for v in(0,2,4)]==[-1,1,3] and [v/2+1 for v in(0,2,4)]==[1,2,3] and [4-v for v in(0,2,4)]==[4,2,0]
assert solve([y-2*x-1,y-2*x+2],[x,y])==[] and set(solve([y-x**2,y-x-2],[x,y]))=={(-1,1),(2,4)}
def tri(m1,c1,m2,c2):
    X=Rational(c2-c1,m1-m2); Y=m1*X+c1; a,b=Rational(-c1,m1),Rational(-c2,m2); return (X,Y),sorted((a,b)),abs(a-b)*Y/2
assert tri(1,1,-1,7)==((3,4),[-1,7],16) and tri(1,2,-1,6)[2]==16
assert solve(20+10*x-5-15*x)==[3] and (20+30,20+50,5+75)==(50,70,80)
for q,a in pr[:8]: assert S(q)==[{x:L(mth(a)[0].split('=')[1]),y:L(mth(a)[1].split('=')[1])}],q
assert set(solve([y-x**2,y-2*x-3],[x,y]))=={(-1,1),(3,9)} and solve(60*x-50*x-40)==[4] and 60*4==240
n=0
for g in re.findall(r'\\begin\{axis\}.*?\\end\{axis\}',src): # the end points of each line fit the equation in the legend
    for p,l in re.findall(r'very thick\] coordinates\{([^}]*)\};\\addlegendentry\{\$(.*?)\$\}',g):
        e=Eq(*[L(z) for z in l.split('=')])
        for u,v in re.findall(r'\(([^,()]*),([^,()]*)\)',p): assert e.subs({x:Rational(u),y:Rational(v)})==True,(l,u,v); n+=1
assert n==34,n; print('ok')
